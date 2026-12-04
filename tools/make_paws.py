# 앞발 사진(AI 생성)에서 게임용 앞발 그림(투명 PNG)을 오려 낸다.
# 어두운 탁자 위 밝은 털이라 밝기로 따고, 다각형으로 범위를 제한한다.
# 사용: python3 tools/make_paws.py <평소 사진> <툭 치기 사진(색을 연하게 맞춘 것)> <출력 폴더>
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
rest_src, swipe_src, out = sys.argv[1:4]
def key(im, poly, lo=0.24, hi=0.40, blur=1.2):
    a = np.asarray(im).astype(np.float32) / 255
    l = a @ np.array([.299, .587, .114])
    m = np.clip((l - lo) / (hi - lo), 0, 1)
    p = Image.new('L', im.size, 0); ImageDraw.Draw(p).polygon(poly, fill=255); p = p.filter(ImageFilter.GaussianBlur(2))
    m = m * np.asarray(p) / 255
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur)))
    c = im.copy(); c.putalpha(Image.fromarray(m)); return c
rest = Image.open(rest_src).convert('RGB'); W, H = rest.size
y0 = int(H * 0.58)
L = key(rest, [(0, y0), (W // 2 - 10, y0), (W // 2 - 10, H), (0, H)]).crop((0, y0, W // 2, H))
R = key(rest, [(W // 2 + 10, y0), (W, y0), (W, H), (W // 2 + 10, H)]).crop((W // 2, y0, W, H))
L.save(f'{out}/rest_left.png'); R.save(f'{out}/rest_right.png')
sw = Image.open(swipe_src).convert('RGB')
poly = [(x + 300, y + 500) for x, y in [(236, 112), (320, 105), (392, 148), (440, 200), (470, 300), (564, 330), (564, 1036), (380, 1036), (330, 800), (300, 600), (290, 450), (240, 330), (190, 260), (178, 220), (200, 140)]]
S = key(sw, poly, lo=0.13, hi=0.22).crop((470, 580, 864, 1536))
S.save(f'{out}/swipe_right.png')
for n, c in [('rest_left', L), ('rest_right', R), ('swipe_right', S)]:
    print(n, c.size)
