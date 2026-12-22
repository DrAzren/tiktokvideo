# brain waves in 2D perspective with glow and a floor reflection: stormy lines settle into calm ones (full 1080p, no Blender)
import math, random, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
random.seed(6); os.makedirs('c3', exist_ok=True); W, H = 1080, 1920; S = 2
PH = [[random.uniform(0, 6.28) for _ in range(7)] for _ in range(9)]
bg = Image.new('RGB', (W, H)); px = np.zeros((H, W, 3), np.float32)
yy, xx = np.mgrid[0:H, 0:W]; g = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 960) / 520) ** 2)); g2 = np.exp(-(((xx - 540) / 900) ** 2 + ((yy - 1500) / 260) ** 2))
for f in [int(sys.argv[1])] if len(sys.argv) > 1 else range(1, 151):
    p = f'c3/{f:04d}.png'; u = min(1, max(0, (f - 40) / 60)); u = u * u * (3 - 2 * u); T = f / 30
    base = np.array([20, 5, 16], np.float32) + g[..., None] * (np.array([74, 14, 26]) * (1 - u) + np.array([10, 48, 40]) * u) + g2[..., None] * np.array([16, 5, 12])
    L = Image.new('RGB', (W, H)); D = ImageDraw.Draw(L); z = 1 + .05 * f / 150
    for k in range(8, -1, -1):
        d = 1 + .16 * k; x = np.linspace(-2.6, 2.6, 420) * d
        st = sum(np.sin(x * w + T * v + PH[k][j]) * h for j, (w, v, h) in enumerate(((3.1, 7, .30), (7.3, -10, .26), (13.7, 13, .18), (23, -17, .10)))) * (1 + .5 * np.sin(x * 1.3 + T * 4 + PH[k][5]))
        ca = .3 * np.sin(x * 1.6 - T * 2.1 + k * .38); y = 1.3 * st * (1 - u) + ca * u
        X = 540 + x / d * 235 * z; Y = 1000 - k * 34 - y / d * 300 * z
        a = np.array([255, 60, 40] if k % 2 else [255, 160, 40]); b = np.array([60, 235, 170] if k % 2 else [165, 255, 220]); c = tuple(int(v) for v in (a * (1 - u) + b * u) * (1 if k == 0 else .85 / d))
        D.line(list(zip(X.tolist(), Y.tolist())), fill=c, width=11 if k == 0 else max(3, int(8 / d)), joint='curve')
    sm = L.resize((W // 4, H // 4), Image.BILINEAR)
    glow = np.asarray(sm.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC), np.float32) * .9 + np.asarray(sm.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BICUBIC), np.float32) * 1.3
    refl = np.zeros_like(base); fl = np.asarray(sm.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BICUBIC), np.float32)[::-1]   # mirror about the floor line
    sh = 1330 * 2 - H; refl[max(0, sh):] = fl[:H - max(0, sh)] if sh > 0 else fl; fade = np.clip((yy - 1330) / 40, 0, 1) * np.clip(1 - (yy - 1330) / 640, 0, 1); refl *= (fade * .35)[..., None]
    im = base + np.asarray(L.filter(ImageFilter.GaussianBlur(.7)), np.float32) + glow + refl
    Image.fromarray((255 * (1 - np.exp(-np.clip(im, 0, None) / 190)) ).clip(0, 255).astype(np.uint8)).save(p)
