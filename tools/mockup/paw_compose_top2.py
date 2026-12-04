import sys
sys.path.insert(0, '/tmp/claude-0/s/797511661257/scratchpad/tools')
import compose
compose.SAT = 0.6
from compose import room, petcam, S
from PIL import Image, ImageFilter
def load(n, w, rot=0, flip=False, blur=0):
    c = Image.open(f'{S}/comp/{n}_cut.png')
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    c = c.resize((w, int(c.size[1] * w / c.size[0])), Image.LANCZOS)
    if rot: c = c.rotate(rot, expand=True, resample=Image.BICUBIC)
    if blur: c = c.filter(ImageFilter.GaussianBlur(blur))
    return c
def out(base, name, seed): petcam(base.convert('RGB'), 0.42, seed).save(f'{S}/comp/{name}.jpg', quality=88)
# 1) 두 앞다리를 나란히(사진 24)
b = room().convert('RGBA'); p = load('w24', 560); b.alpha_composite(p, (110, 1688 - p.size[1] + 260)); out(b, 'u1', 1)
# 2) 양발(사진 33, 왼발은 좌우 뒤집기)
b = room().convert('RGBA')
R = load('w33', 560, rot=-58); L = load('w33', 560, rot=58, flip=True)
b.alpha_composite(L, (-120, 1688 - L.size[1] + 380)); b.alpha_composite(R, (330, 1688 - R.size[1] + 380)); out(b, 'u2', 2)
# 3) 오른발로 툭 치는 순간(위로 들어 찻주전자 쪽)
b = room().convert('RGBA')
b.alpha_composite(L, (-120, 1688 - L.size[1] + 380))
R2 = load('w33', 900, rot=-40, blur=2.5); b.alpha_composite(R2, (40, 640)); out(b, 'u3', 3)
print('ok')
