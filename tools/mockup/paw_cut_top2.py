# 흰 양말 발등 사진 2장(CC BY)을 오려 180도 돌린다(고양이가 내려다본 자기 앞발)
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S = '/tmp/claude-0/s/797511661257/scratchpad'
def cut(src, poly, out, fade_top=80, blur=3, tint=None):
    im = Image.open(src).convert('RGB')
    if tint: # 흑백 사진에 은은한 털색
        a = np.asarray(im).astype(np.float32) / 255; l = a.mean(2, keepdims=True)
        im = Image.fromarray((np.clip(l * np.array(tint), 0, 1) * 255).astype(np.uint8))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255); m = m.filter(ImageFilter.GaussianBlur(blur))
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    c = im.copy(); c.putalpha(m); c = c.crop((max(0, min(xs) - 8), max(0, min(ys) - 8), max(xs) + 8, max(ys) + 8))
    c.rotate(180, expand=True).save(out)
# 24: 두 앞다리(위에서 본 발등), 500px
cut(f'{S}/th2/24.jpg', [(112, 14), (444, 14), (440, 300), (432, 384), (446, 424), (446, 470), (420, 520), (382, 534), (300, 530), (272, 512), (252, 522), (198, 526), (140, 516), (102, 490), (98, 440), (114, 400), (112, 300)], f'{S}/comp/w24_cut.png', blur=2)
# 33: 한 앞다리(발가락 또렷), 흑백 → 갈색 끼 도는 회색
cut(f'{S}/photos/w33.jpg', [(0, 300), (200, 250), (390, 270), (540, 360), (660, 480), (780, 590), (905, 680), (970, 760), (986, 850), (976, 930), (940, 1000), (870, 1042), (760, 1062), (640, 1062), (540, 1042), (460, 1002), (396, 942), (376, 882), (380, 822), (300, 770), (180, 752), (60, 752), (0, 752)], f'{S}/comp/w33_cut.png', blur=3, tint=(1.08, 1.0, 0.9))
for n in ['w24', 'w33']:
    c = Image.open(f'{S}/comp/{n}_cut.png'); bg = Image.new('RGBA', c.size, (40, 160, 60, 255)); bg.alpha_composite(c)
    bg.convert('RGB').save(f'{S}/comp/{n}_check.jpg')
print('ok')
