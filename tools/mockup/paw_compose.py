# 펫캠 앞발 시안 합성: 실제 방 사진(Poly Haven 백플레이트) + 실제 고양이 앞발 사진(CC0·퍼블릭 도메인) + 펫캠 효과
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
S = '/tmp/claude-0/s/797511661257/scratchpad'
W, H = 780, 1688
def room():
    im = Image.open(f'{S}/plates/08766.jpg'); im.draft('RGB', (3680, 2456)); im = im.convert('RGB')
    w, h = im.size; cw = int(h * W / H); x0 = int(w * 0.50 - cw / 2)
    im = im.crop((x0, 0, x0 + cw, h)).resize((W, H), Image.LANCZOS)
    return ImageEnhance.Brightness(im).enhance(1.9)
def paw(name, crop, rot, scale, flip=False):
    c = Image.open(f'{S}/comp/{name}_cut.png')
    if crop: c = c.crop(crop)
    if flip: c = c.transpose(Image.FLIP_LEFT_RIGHT)
    c = c.rotate(rot, expand=True, resample=Image.BICUBIC)
    return c.resize((int(c.size[0] * scale), int(c.size[1] * scale)), Image.LANCZOS)
def put(base, p, cx, cy, blur=0, dark=1.0):
    if blur: p = p.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0:
        a = p.getchannel('A'); p = ImageEnhance.Brightness(p.convert('RGB')).enhance(dark).convert('RGBA'); p.putalpha(a)
    base.alpha_composite(p, (int(cx - p.size[0] / 2), int(cy - p.size[1] / 2)))
SAT = 0.45
def petcam(im, scale=0.4, seed=1):
    w, h = im.size
    im = im.resize((int(w * scale), int(h * scale)), Image.BILINEAR).resize((w, h), Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) / 255
    r = np.roll(a[..., 0], 2, axis=1); b = np.roll(a[..., 2], -2, axis=1); a = np.stack([r, a[..., 1], b], -1)
    l = a @ np.array([.299, .587, .114]); a = l[..., None] + (a - l[..., None]) * SAT
    a = (a - 0.5) * 1.12 + 0.5 + np.array([-0.01, 0.015, 0.005])
    rng = np.random.default_rng(seed); n = rng.random((h // 2, w // 2)).repeat(2, 0).repeat(2, 1)[:h, :w]
    a += (n[..., None] - 0.5) * 0.13
    yy = np.arange(h)[:, None]; a *= (0.96 + 0.04 * np.sin(yy * 1.4 * 0.5))[..., None]
    xx = np.arange(w)[None, :]; d = np.hypot((xx / w - 0.5), (yy / h - 0.5)) * 1.25
    a *= (1 - 0.75 * d ** 2.4)[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

if __name__ == '__main__':
    # 1) 턱시도 흰 양말: 두 앞발을 화면 아래에서 앞으로 뻗은 모습 + 오른발이 찻주전자 쪽으로
    base = room().convert('RGBA')
    both = paw('13', (440, 500, 860, 870), 145, 2.1)
    put(base, both, 420, 1500)
    Image.composite if False else None
    petcam(base.convert('RGB'), 0.42, 1).save(f'{S}/comp/m1.jpg', quality=88)
    petcam(base.convert('RGB'), 1.0, 1).save(f'{S}/comp/m1_clean.jpg', quality=88)

    # 2) 흰 양말 + 치즈 무늬 다리(09): 한 발로 툭 치는 순간
    base = room().convert('RGBA')
    leg = paw('09', None, 175, 0.62)
    put(base, leg, 520, 1330)
    rest = paw('13', (440, 500, 860, 870), 150, 1.6, flip=True)
    put(base, rest, 120, 1640, blur=3, dark=0.85)
    petcam(base.convert('RGB'), 0.42, 2).save(f'{S}/comp/m2.jpg', quality=88)
    print('ok')
