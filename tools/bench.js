// 펫캠 시험 측정: 휴대폰 세로(390×844) 흉내 + CPU 느리게 + 휴대폰 회선(빠른 4G) 흉내.
// 사용: (저장소 맨 위에서) python3 -m http.server 8765 를 띄운 뒤
//       node tools/bench.js [CPU배수=4] [조건들=A,B,C,D] [측정초=30] [포트=8765]
// 자동 모드에서 고양이가 두 방을 오가며 물건을 떨어뜨리는 동안 잰다
const { chromium } = require('playwright');
const fs = require('fs');
const CPU = +(process.argv[2] || 4);
const QS = (process.argv[3] || 'A,B,C,D').split(',');
const SECS = +(process.argv[4] || 30);
const PORT = process.argv[5] || '8765';
const OUT = __dirname + '/../results';
const TAG = process.env.TAG || 'walk'; // 결과 파일 앞 이름(1차 고정 시점 측정은 bench1)
const NET = { offline: false, latency: 150, downloadThroughput: 9e6 / 8, uploadThroughput: 1.5e6 / 8 }; // 빠른 4G 정도

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const all = [];
  for (const q of QS) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const page = await ctx.newPage();
    const cdp = await ctx.newCDPSession(page);
    await cdp.send('Network.enable');
    await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
    await cdp.send('Network.emulateNetworkConditions', NET);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: CPU });
    await cdp.send('Performance.enable');
    let bytes = 0, reqs = 0;
    cdp.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; reqs++; });
    page.on('pageerror', e => console.log(q, 'ERR', e.message));
    const t0 = Date.now();
    await page.goto(`http://localhost:${PORT}/?q=${q}&auto=1`, { waitUntil: 'load', timeout: 300000 });
    await page.waitForFunction(() => window.__stats && window.__stats.firstFrameMs, null, { timeout: 600000, polling: 500 });
    const first = await page.evaluate(() => ({ ff: __stats.firstFrameMs, load: __stats.loadMs, tex: __stats.texBytes }));
    await page.waitForTimeout(2000); // 첫 컴파일 끝난 뒤부터 잰다
    await page.evaluate(() => { __stats.frames.length = 0; __stats.switches = []; __stats.knocked = 0; __stats.rooms = {}; });
    await page.waitForTimeout(SECS * 1000);
    const r = await page.evaluate(() => {
      const f = __stats.frames.slice();
      // 방을 바꾼 순간 앞뒤 30프레임 중 가장 긴 프레임
      const sw = (__stats.switches || []).map(i => Math.max(...f.slice(Math.max(0, i - 30), i + 30)));
      return { frames: f, sw, knocked: __stats.knocked, rooms: __stats.rooms, gaveUp: __stats.gaveUp || 0 };
    });
    const info = await page.evaluate(() => {
      const c = document.querySelector('canvas');
      return { canvas: [c.width, c.height] };
    });
    const m = Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(x => [x.name, x.value]));
    const f = r.frames.filter(x => x > 0), sorted = f.slice().sort((a, b) => b - a);
    const avgFps = 1000 / (f.reduce((a, b) => a + b, 0) / f.length); // = 그린 프레임 수 / 걸린 시간
    const low1 = 1000 / (sorted[Math.floor(sorted.length * 0.01)] || sorted[0]);
    const minFps = 1000 / sorted[0];
    await page.screenshot({ path: `${OUT}/${TAG}_${q}.png` });
    const res = {
      q, cpu: CPU, firstFrameS: +(first.ff / 1000).toFixed(1), downloadMB: +(bytes / 1048576).toFixed(1), requests: reqs,
      avgFps: +avgFps.toFixed(1), low1Fps: +low1.toFixed(1), minFps: +minFps.toFixed(1), frames: f.length,
      jsHeapMB: +(m.JSHeapUsedSize / 1048576).toFixed(0), knocked: r.knocked, roomFrames: r.rooms, roomSwitches: r.sw.length,
      worstAtSwitchMs: r.sw.length ? Math.round(Math.max(...r.sw)) : null, medianFrameMs: Math.round(sorted[Math.floor(sorted.length / 2)]), texGpuMB: +(first.tex / 1048576).toFixed(0), canvas: info.canvas,
    };
    console.log(JSON.stringify(res));
    all.push(res);
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(`${OUT}/${TAG}_cpu${CPU}.json`, JSON.stringify(all, null, 1));
})();
