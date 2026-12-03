# claude.ai 비공개 페이지(Artifact)용 사본을 만든다.
# Artifact는 .bin·.hdr 파일을 내주지 않고, 주소의 ?q= 대신 #A 같은 해시만 남는다. 그래서:
#  - 모델: .bin을 base64로 .gltf 안에 넣어 .gltf.json으로
#  - HDRI: base64 글자로 .hdr.txt
#  - 페이지: 문서 뼈대를 빼고(Artifact가 씌움), 조건을 #A~#D로 고르게 바꿈, 기본은 D
# 사용: python3 tools/make_artifact.py <출력폴더>
import base64, glob, json, os, shutil, sys

OUT = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
shutil.copytree('vendor', f'{OUT}/vendor', ignore=shutil.ignore_patterns('THREE-LICENSE'))

for g in glob.glob('assets/*/models/*/*.gltf'):
    d = os.path.dirname(g)
    od = f'{OUT}/{d}'
    os.makedirs(f'{od}/textures', exist_ok=True)
    j = json.load(open(g))
    for b in j['buffers']:
        b['uri'] = 'data:application/octet-stream;base64,' + base64.b64encode(open(f"{d}/{b['uri']}", 'rb').read()).decode()
    for im in j['images']:
        shutil.copy(f"{d}/{im['uri']}", f"{od}/{im['uri']}")
    json.dump(j, open(f'{OUT}/{g}.json', 'w'))
for t in glob.glob('assets/*/tex/*.jpg'):
    os.makedirs(os.path.dirname(f'{OUT}/{t}'), exist_ok=True)
    shutil.copy(t, f'{OUT}/{t}')
os.makedirs(f'{OUT}/assets/hdri', exist_ok=True)
for h in glob.glob('assets/hdri/*.hdr'):
    open(f'{OUT}/{h}.txt', 'w').write(base64.b64encode(open(h, 'rb').read()).decode())

s = open('index.html').read()
def rep(a, b):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b)
head_end = s.index('<title>')
s = s[head_end:]
rep('</head>\n<body>\n', '')
rep('</body>\n</html>\n', '')
s = '<meta name="claude:viewport-fit-sides" content="cover">\n' + s
rep("#hud { position:fixed; left:12px; right:12px; bottom:12px;",
    "#hud { position:fixed; left:max(12px,env(safe-area-inset-left,0px)); right:max(12px,env(safe-area-inset-right,0px)); bottom:calc(12px + env(safe-area-inset-bottom,0px));")
rep("const Q = (P.get('q') || 'D').toUpperCase();",
    "const Q = (location.hash.slice(1) || P.get('q') || 'D').toUpperCase();\naddEventListener('hashchange', () => location.reload());")
for q in 'ABCD':
    rep(f'<a href="?q={q}" data-q="{q}">{q}</a>', f'<a href="#{q}" data-q="{q}">{q}</a>')
rep("const MODEL_EXT = window.MODEL_EXT || '.gltf';", "const MODEL_EXT = '.gltf.json';")
rep("""    return new Promise(res => new THREE.RGBELoader(manager).setDataType(THREE.UnsignedByteType)
      .load('assets/hdri/lythwood_room_1k.hdr', t => {
        const pm = new THREE.PMREMGenerator(renderer);
        scene.environment = pm.fromEquirectangular(t).texture; t.dispose(); pm.dispose(); res();
      }));""", """    return fetch('assets/hdri/lythwood_room_1k.hdr.txt').then(r => r.text()).then(b64 => {
      const bin = atob(b64), u8 = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
      const d = new THREE.RGBELoader().setDataType(THREE.UnsignedByteType).parse(u8.buffer);
      const t = new THREE.DataTexture(d.data, d.width, d.height, d.format, d.type);
      t.encoding = THREE.RGBEEncoding; t.minFilter = t.magFilter = THREE.NearestFilter; t.generateMipmaps = false; t.flipY = true; t.needsUpdate = true;
      const pm = new THREE.PMREMGenerator(renderer);
      scene.environment = pm.fromEquirectangular(t).texture; t.dispose(); pm.dispose();
    });""")
open(f'{OUT}/index.html', 'w').write(s)

files = sorted(os.path.relpath(os.path.join(dp, f), OUT) for dp, _, fs in os.walk(OUT) for f in fs if f != 'index.html')
json.dump([{'path': f} for f in files], open(f'{OUT}.files.json', 'w'))
size = sum(os.path.getsize(os.path.join(OUT, f)) for f in files)
print(f'{len(files)} files, {size / 1e6:.1f} MB, list: {OUT}.files.json')
