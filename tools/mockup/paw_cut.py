import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
S = '/tmp/claude-0/s/797511661257/scratchpad'
# 09: 어두운 배경 위 흰 다리 → 밝기로 따기
im = Image.open(f'{S}/photos/09.jpg').convert('RGB'); a = np.asarray(im).astype(np.float32) / 255
lum = a @ np.array([.299, .587, .114])
m = np.clip((a.max(2) - 0.30) / 0.22, 0, 1)
k = 1280 / 1125
keep = Image.new('L', im.size, 0); d = ImageDraw.Draw(keep)
d.polygon([(int(x * k), int(y * k)) for x, y in [(180, 0), (1125, 0), (1125, 300), (1010, 1100), (960, 1180), (990, 1640), (760, 1700), (360, 1460), (330, 1000), (240, 500)]], fill=255)
m *= np.asarray(keep) / 255
Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)).save(f'{S}/comp/09_mask.png')
rgba = im.copy(); rgba.putalpha(Image.open(f'{S}/comp/09_mask.png')); rgba.save(f'{S}/comp/09_cut.png')
# 13: 턱시도 앞다리 두 개 → 손으로 딴 다각형 + 배경색(보라·주황) 빼기
im = Image.open(f'{S}/photos/13.jpg').convert('RGB'); a = np.asarray(im).astype(np.float32) / 255
poly = Image.new('L', im.size, 0); d = ImageDraw.Draw(poly)
d.polygon([(455, 560), (520, 515), (585, 540), (660, 600), (740, 640), (805, 652), (842, 676), (852, 718), (834, 758), (790, 772), (768, 774), (770, 806), (746, 842), (700, 858), (640, 852), (604, 824), (592, 778), (560, 728), (500, 680), (455, 630)], fill=255)
mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4)
bgk = np.clip((sat - 0.28) / 0.15, 0, 1) * np.clip((mx - 0.35) / 0.2, 0, 1)   # 채도 높고 어둡지 않은 것 = 배경
m = (np.asarray(poly) / 255) * (1 - bgk)
mm = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
mm.save(f'{S}/comp/13_mask.png')
rgba = im.copy(); rgba.putalpha(mm); rgba.save(f'{S}/comp/13_cut.png')
for n in ['09', '13']:
    c = Image.open(f'{S}/comp/{n}_cut.png'); bg = Image.new('RGBA', c.size, (40, 160, 60, 255)); bg.alpha_composite(c); bg.convert('RGB').resize((c.size[0] // 2, c.size[1] // 2)).save(f'{S}/comp/{n}_check.jpg')
