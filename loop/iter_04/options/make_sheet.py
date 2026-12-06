#!/usr/bin/env python3
"""Round 4 options sheet: four character-look directions, mocked from the current bust kit (own work, no new
sources). Usage: python3 make_sheet.py [bust] [bg]  -> loop/iter_04/options/look_options.jpg"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
R = '/work/vn/'
bust_name = sys.argv[1] if len(sys.argv) > 1 else 'ione'
bg_name = sys.argv[2] if len(sys.argv) > 2 else 'pier_nine'
W, H = 1280, 720
F = R + 'game/fonts/CormorantGaramond-%s.ttf'
rng = np.random.default_rng(7)

def load_bust(name=None):
    b = Image.open(R + 'game/images/bust/%s.png' % (name or bust_name)).convert('RGBA')
    return b.resize((int(b.width * 0.63), int(b.height * 0.63)), Image.LANCZOS)

def arr(im): return np.asarray(im).astype(np.float32) / 255.0
def img(a): return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), 'RGBA')
def lum(a): return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
def blur(ch, r): return np.asarray(Image.fromarray((np.clip(ch, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255.0
def shift(ch, dx, dy): return np.roll(np.roll(ch, dy, 0), dx, 1)

def rim(alpha, dx, dy, width):
    """light on the edge that faces (dx, dy): inside the shape, where the shifted alpha is missing"""
    a = blur(alpha, 0.8)
    return np.clip(a - shift(a, -dx * width, -dy * width), 0, 1) * (alpha > 0.5)

def opt1(b):  # current paper-cut
    return b

def opt2(b):  # shadow play: near-black silhouette, lit eyes, lamp rim
    a = arr(b); al = a[..., 3]; L = lum(a)
    out = np.zeros_like(a)
    base = np.array([0.035, 0.045, 0.07])
    out[..., :3] = base + a[..., :3] * 0.10
    hh = a.shape[0]
    head = np.zeros_like(al); head[: int(hh * 0.42)] = 1
    eyes = ((L > np.quantile(L[al > 0.5], 0.965)) & (al > 0.5)) * head
    eyes = np.clip(blur(eyes, 1.0) * 1.6, 0, 1)
    glow = np.clip(blur(eyes, 6) * 2.2, 0, 1)
    col = np.array([0.80, 0.93, 0.78])
    for c in range(3):
        out[..., c] = out[..., c] * (1 - eyes) + col[c] * eyes + col[c] * glow * 0.35
    r = rim(al, 1, 0, 3)
    warm = np.array([0.95, 0.72, 0.38])
    for c in range(3):
        out[..., c] += warm[c] * r * 0.9
    out[..., 3] = al
    return img(out)

def opt3(b):  # engraving: hatched ink on plate tone, one accent colour kept
    a = arr(b); al = a[..., 3]; L = blur(lum(a), 1.2)
    L = (L - L[al > 0.5].min()) / max(1e-3, (np.quantile(L[al > 0.5], 0.98) - L[al > 0.5].min()))
    L = np.clip(L, 0, 1) ** 0.42
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    def hatch(angle, period, thr_gain=1.0, off=0.0):
        t = (xx * np.cos(angle) + yy * np.sin(angle)) / period * 2 * np.pi
        wave = 0.5 + 0.5 * np.sin(t)
        return (wave > (L * thr_gain + off)).astype(np.float32)
    ink = hatch(np.radians(35), 9.0, 1.05, 0.10)
    ink2 = hatch(np.radians(-40), 9.0, 2.6, 0.10)       # cross hatch only in the darks
    ink3 = hatch(np.radians(90), 7.0, 3.4, 0.10)        # third pass in the deepest darks
    ink = np.clip(ink + ink2 + ink3, 0, 1)
    edge = np.clip(np.abs(L - shift(L, 2, 0)) + np.abs(L - shift(L, 0, 2)), 0, 1) > 0.10
    outline = np.clip(blur(al, 0.6) - blur(al, 2.2), 0, 1) * 3
    ink = np.clip(ink + edge + outline, 0, 1); ink = blur(ink, 0.7)
    paper = np.array([0.78, 0.74, 0.63]); inkc = np.array([0.07, 0.08, 0.11])
    out = np.zeros_like(a)
    mx = a[..., :3].max(-1); mn = a[..., :3].min(-1); sat = (mx - mn) / np.maximum(mx, 1e-3)
    accent = np.clip((sat - 0.45) * 3, 0, 1) * (mx > 0.45)   # warm saturated parts keep their colour
    for c in range(3):
        p = paper[c] * (1 - accent * 0.75) + a[..., c] * accent * 0.75
        out[..., c] = p * (1 - ink) + inkc[c] * ink
    out[..., 3] = al
    return img(out)

def opt4(b):  # painted: soft form shading, lamp key from the right, cool fill, grain
    a = arr(b); al = a[..., 3]
    rgb = np.stack([blur(a[..., c], 1.3) for c in range(3)], -1)
    hh, ww = al.shape
    ys, xs = np.nonzero(al > 0.5); x0, x1 = xs.min(), xs.max()
    ramp = np.clip((np.arange(ww) - x0) / max(1, x1 - x0), 0, 1)[None, :]
    key = 0.50 + 0.95 * ramp ** 1.6
    inner = blur(al, 14)                                  # falls off towards every edge
    form = 0.72 + 0.28 * np.clip((inner - 0.5) * 2, 0, 1)  # edges turn away from the light
    top = np.linspace(1.08, 0.80, hh)[:, None]             # light from above, body sinks into dusk
    sh = key * form * top
    warm = np.array([1.06, 0.98, 0.86]); cool = np.array([0.80, 0.92, 1.12])
    out = np.zeros_like(a)
    for c in range(3):
        tint = cool[c] + (warm[c] - cool[c]) * ramp
        out[..., c] = np.clip(rgb[..., c] * sh * tint, 0, 1) ** 0.72 * 1.12
    r = rim(al, 1, 0, 4); r2 = rim(al, -1, 0, 3)
    for c, (wv, cv) in enumerate(zip((1.0, 0.80, 0.50), (0.35, 0.50, 0.75))):
        out[..., c] += wv * blur(r, 2.0) * 1.1 + cv * blur(r2, 1.6) * 0.45
    strokes = blur(rng.normal(0, 1, (hh, ww)).astype(np.float32) * 0.5 + 0.5, 1.6) - 0.5
    grain = rng.normal(0, 0.018, (hh, ww)).astype(np.float32)
    for c in range(3):
        out[..., c] += strokes * 0.16 + grain
    out[..., 3] = blur(al, 1.0)
    return img(out)

def frame(fn, n, title, sub):
    bg = Image.open(R + 'game/images/bg/%s.jpg' % bg_name).convert('RGBA').resize((W, H))
    f = bg.copy()
    for name, xp in (('tamsin', 0.74), ('ione', 0.30)):
        bust = fn(load_bust(name))
        f.alpha_composite(bust, (int(W * xp) - bust.width // 2, 572 - bust.height))
    box = Image.new('RGBA', (W, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
    for i in range(190):
        d.line([(0, i), (W, i)], fill=(12, 10, 9, int(235 * min(1, i / 40.0))))
    f.alpha_composite(box, (0, H - 190))
    d = ImageDraw.Draw(f)
    d.text((250, 578), 'IONE', font=ImageFont.truetype(F % 'SemiBold', 26), fill='#d9b26a')
    d.text((250, 612), '"Put your cuff down. I said I was hungry. I did not say I was rude."',
           font=ImageFont.truetype(F % 'Regular', 29), fill='#e8dcc0')
    HB = 96
    out = Image.new('RGB', (W, H + HB), '#0c0a09'); out.paste(f.convert('RGB'), (0, HB))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle([14, 8, 14 + 80, 8 + 80], 12, fill='#d9b26a')
    d.text((14 + 40, 8 + 37), str(n), font=ImageFont.truetype(F % 'Bold', 70), fill='#0c0a09', anchor='mm')
    d.text((116, 2), title, font=ImageFont.truetype(F % 'Bold', 46), fill='#f2e6c8')
    d.text((116, 52), sub, font=ImageFont.truetype(F % 'Regular', 32), fill='#cfc3a6')
    return out

b = load_bust()
panels = [
    frame(opt1, 1, 'Paper-cut (as it is now)', 'flat shapes, clean edges, full colour'),
    frame(opt2, 2, 'Shadow play', 'black silhouettes, lit eyes, lamp on the edge'),
    frame(opt3, 3, 'Engraving', 'hatched ink like the background prints, no colour'),
    frame(opt4, 4, 'Painted', 'soft light and shade, warm lamp / cold night, grain'),
]
PW, PH = 960, 612
sheet = Image.new('RGB', (PW * 2 + 12, PH * 2 + 12), '#0c0a09')
for i, p in enumerate(panels):
    sheet.paste(p.resize((PW, PH), Image.LANCZOS), ((i % 2) * (PW + 12), (i // 2) * (PH + 12)))
out = R + 'loop/iter_04/options/look_options.jpg'
sheet.save(out, quality=90); print(out, sheet.size)
