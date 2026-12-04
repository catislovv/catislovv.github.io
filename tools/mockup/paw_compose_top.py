import sys
sys.path.insert(0, '/tmp/claude-0/s/797511661257/scratchpad/tools')
import compose
compose.SAT = 0.62
from compose import room, petcam, S
from PIL import Image, ImageFilter, ImageEnhance
def leg(name, k, scale, rot=0, blur=0):
    c = Image.open(f'{S}/comp/12{k}_{name}.png')
    c = c.resize((int(c.size[0] * scale), int(c.size[1] * scale)), Image.LANCZOS)
    if rot: c = c.rotate(rot, expand=True, resample=Image.BICUBIC)
    if blur: c = c.filter(ImageFilter.GaussianBlur(blur))
    return c
def bottom(base, p, cx, bottom_y):
    base.alpha_composite(p, (int(cx - p.size[0] / 2), int(bottom_y - p.size[1])))
def make(name, swipe, out, seed):
    base = room().convert('RGBA')
    if swipe:
        L = leg(name, 'L', 1.6, rot=-24, blur=2.5)      # 들어 올려 찻주전자 쪽으로
        base.alpha_composite(L, (10, 560))
    else:
        bottom(base, leg(name, 'L', 1.55), 230, 1900)
    bottom(base, leg(name, 'R', 1.55), 560, 1950)
    petcam(base.convert('RGB'), 0.42, seed).save(f'{S}/comp/{out}.jpg', quality=88)
make('cut', False, 't1', 1); make('cut', True, 't2', 2); make('tux', False, 't3', 3); make('ging', False, 't4', 4)
print('ok')
