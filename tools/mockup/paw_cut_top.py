# 사진 12(회색 다리 + 흰 양말, 위에서 본 발등)에서 앞다리 두 개를 오려 낸다
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
S = '/tmp/claude-0/s/797511661257/scratchpad'
im = Image.open(f'{S}/photos/12.jpg').convert('RGB')
legs = {
 'L': [(326, 1110), (530, 1110), (544, 1250), (552, 1380), (546, 1468), (524, 1526), (493, 1552), (455, 1560), (418, 1546), (390, 1508), (362, 1450), (346, 1380), (332, 1250)],
 'R': [(596, 1150), (784, 1150), (786, 1300), (784, 1430), (774, 1528), (754, 1596), (716, 1634), (670, 1646), (628, 1630), (605, 1588), (594, 1500), (591, 1350)],
}
for k, poly in legs.items():
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4))
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]; box = (min(xs) - 10, min(ys), max(xs) + 10, max(ys) + 10)
    c = im.copy(); c.putalpha(m); c = c.crop(box)
    # 위쪽(몸 쪽) 끝을 부드럽게 사라지게
    a = np.asarray(c.getchannel('A')).astype(np.float32); h = a.shape[0]
    fade = np.clip(np.arange(h) / 60, 0, 1)[:, None]; a *= fade
    c.putalpha(Image.fromarray(a.astype(np.uint8)))
    c.rotate(180, expand=True).save(f'{S}/comp/12{k}_cut.png')
def recolor(src, dst, tint, dark):
    c = Image.open(src); a = np.asarray(c).astype(np.float32) / 255; rgb = a[..., :3]
    l = rgb @ np.array([.299, .587, .114]); sat = rgb.max(2) - rgb.min(2)
    fur = np.clip((0.72 - l) / 0.15, 0, 1) * np.clip((0.18 - sat) / 0.1, 0, 1)  # 회색 털(흰 양말은 남김)
    new = (l[..., None] * dark) * np.array(tint)
    rgb = rgb * (1 - fur[..., None]) + new * fur[..., None]
    out = np.concatenate([np.clip(rgb, 0, 1), a[..., 3:]], -1)
    Image.fromarray((out * 255).astype(np.uint8)).save(dst)
for k in 'LR':
    recolor(f'{S}/comp/12{k}_cut.png', f'{S}/comp/12{k}_tux.png', (1, 1, 1), 0.28)
    recolor(f'{S}/comp/12{k}_cut.png', f'{S}/comp/12{k}_ging.png', (1.3, 1.0, 0.72), 1.0)
for n in ['12L_cut', '12R_cut', '12L_tux', '12R_ging']:
    c = Image.open(f'{S}/comp/{n}.png'); bg = Image.new('RGBA', c.size, (40, 160, 60, 255)); bg.alpha_composite(c); bg.convert('RGB').save(f'{S}/comp/{n}_check.jpg')
print('ok')
