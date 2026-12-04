# 치즈 털만 골라 연하게: 채도를 낮추고 밝게, 줄무늬 명암 차이를 줄인다(흰 발·배경은 그대로)
import numpy as np, sys
from PIL import Image, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32) / 255
r, g, b = a[..., 0], a[..., 1], a[..., 2]
mx, mn = a.max(2), a.min(2); sat = (mx - mn) / (mx + 1e-4)
warm = np.clip((r - b - 0.10) / 0.15, 0, 1) * np.clip((sat - 0.25) / 0.2, 0, 1) * np.clip((mx - 0.12) / 0.15, 0, 1)
warm = np.asarray(Image.fromarray((warm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
l = a @ np.array([.299, .587, .114])
lb = np.asarray(Image.fromarray((l * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255
l2 = lb + (l - lb) * 0.55            # 줄무늬 명암 줄이기
l2 = 0.30 + l2 * 0.85                # 전체적으로 밝게
cream = np.array([1.0, 0.86, 0.70])  # 옅은 크림·살구
new = np.clip(l2[..., None] * cream * 1.08, 0, 1)
out = a * (1 - warm[..., None]) + new * warm[..., None]
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(dst, quality=92)
