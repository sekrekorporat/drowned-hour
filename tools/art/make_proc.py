"""Procedural art for M1: booth interior, PLACEHOLDER silhouettes, cut-ins, FX, UI. All original (CC0 by us)."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np, random, math, os
G = "/work/vn/game/images"; F = "/work/vn/game/fonts/"
def font(n, s): return ImageFont.truetype(F + n, s)
random.seed(4)

# ---------- booth interior: window onto the canal + counter + fare board ----------
def booth(out, wide=False):
    W, H = (1440, 810) if wide else (1280, 720); sx = W / 1280
    view = Image.open(f"{G}/bg/canal_night_wide.jpg").convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(3.5))
    img = Image.new("RGB", (W, H), (10, 16, 20))
    d = ImageDraw.Draw(img)
    # wall: dark planks
    for x in range(0, W, int(64 * sx)):
        c = 18 + random.randint(-4, 4); d.rectangle([x, 0, x + int(62 * sx), H], fill=(c, c + 8, c + 10))
    wx0, wy0, wx1, wy1 = int(250 * sx), int(70 * sx), int(1030 * sx), int(470 * sx)
    img.paste(view.crop((wx0, wy0, wx1, wy1)), (wx0, wy0))
    # glass reflection + window frame + mullions
    glass = Image.new("RGBA", (wx1 - wx0, wy1 - wy0), (120, 170, 180, 22)); img.paste(glass, (wx0, wy0), glass)
    fr = (26, 20, 16)
    d.rectangle([wx0 - 22, wy0 - 22, wx1 + 22, wy0], fill=fr); d.rectangle([wx0 - 22, wy1, wx1 + 22, wy1 + 26], fill=fr)
    d.rectangle([wx0 - 22, wy0, wx0, wy1], fill=fr); d.rectangle([wx1, wy0, wx1 + 22, wy1], fill=fr)
    mx = (wx0 + wx1) // 2; d.rectangle([mx - 8, wy0, mx + 8, wy1], fill=fr)
    d.rectangle([wx0, (wy0 + wy1) // 2 - 6, wx1, (wy0 + wy1) // 2 + 6], fill=fr)
    # speaking grille in the glass
    for k in range(5): d.ellipse([mx - 60 + k * 26, wy1 - 50, mx - 50 + k * 26, wy1 - 40], fill=(40, 36, 30))
    # counter
    d.polygon([(0, int(560 * sx)), (W, int(560 * sx)), (W, H), (0, H)], fill=(34, 24, 16))
    d.rectangle([0, int(546 * sx), W, int(566 * sx)], fill=(58, 40, 24))
    # lamp glow from the left (sodium)
    glow = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.ellipse([int(-200 * sx), int(300 * sx), int(500 * sx), int(1000 * sx)], fill=(120, 70, 20))
    glow = glow.filter(ImageFilter.GaussianBlur(120 * sx)); img = ImageChops.add(img, glow)
    d = ImageDraw.Draw(img)
    # ticket punch, kettle, tea mug, drawer, fare board
    d.rectangle([int(150 * sx), int(500 * sx), int(230 * sx), int(548 * sx)], fill=(70, 62, 50)); d.rectangle([int(165 * sx), int(470 * sx), int(185 * sx), int(500 * sx)], fill=(90, 80, 64))
    d.ellipse([int(1080 * sx), int(470 * sx), int(1190 * sx), int(552 * sx)], fill=(46, 50, 54)); d.rectangle([int(1120 * sx), int(452 * sx), int(1150 * sx), int(472 * sx)], fill=(30, 30, 30))
    d.rounded_rectangle([int(930 * sx), int(500 * sx), int(980 * sx), int(550 * sx)], 6, fill=(150, 140, 120)); d.ellipse([int(936 * sx), int(494 * sx), int(974 * sx), int(508 * sx)], fill=(60, 34, 14))
    d.rectangle([int(380 * sx), int(600 * sx), int(900 * sx), int(700 * sx)], outline=(70, 50, 30), width=4); d.rectangle([int(610 * sx), int(640 * sx), int(670 * sx), int(656 * sx)], fill=(120, 100, 60))
    bx0, by0 = int(1075 * sx), int(80 * sx)
    d.rectangle([bx0, by0, bx0 + int(180 * sx), by0 + int(300 * sx)], fill=(14, 16, 14), outline=(80, 70, 50), width=3)
    f1 = font("IBMPlexMono-Regular.ttf", int(17 * sx)); f2 = font("IBMPlexSansCondensed-SemiBold.ttf", int(18 * sx))
    d.text((bx0 + int(12 * sx), by0 + int(10 * sx)), "PIER NINE", font=f2, fill=(230, 190, 110))
    rows = ["00:20 LAMPWICK", "01:00 STOCKADE", "01:40 GANNET L.", "02:20 LAMPWICK", "03:00 LAST BOAT"]
    for k, r in enumerate(rows): d.text((bx0 + int(12 * sx), by0 + int((48 + k * 44) * sx)), r, font=f1, fill=(200, 170, 90) if k < 4 else (230, 120, 70))
    img = img.filter(ImageFilter.SMOOTH)
    img.save(out, quality=90)
booth(f"{G}/bg/booth.jpg"); booth(f"{G}/bg/booth_wide.jpg", True)

# ---------- placeholder silhouettes ----------
LBL = font("IBMPlexSansCondensed-SemiBold.ttf", 22)
def silhouette(name, body, accent, eyes=None, h=640, tall=1.0, child=False, extra=None, alpha=255, coat_flare=0):
    W = 520; img = Image.new("RGBA", (W, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    cx = W // 2; top = int(720 - h * tall); head_r = 46 if not child else 40
    hy = top + head_r + 4
    sh_w = 120 if not child else 86; hip_w = 100 + coat_flare if not child else 74
    neck = hy + head_r
    body_pts = [(cx - 22, neck - 6), (cx + 22, neck - 6), (cx + sh_w, neck + 40), (cx + sh_w + 6, neck + 230), (cx + hip_w + 20, 720), (cx - hip_w - 20, 720), (cx - sh_w - 6, neck + 230), (cx - sh_w, neck + 40)]
    d.polygon(body_pts, fill=body + (alpha,))
    d.ellipse([cx - head_r, hy - head_r, cx + head_r, hy + head_r + 8], fill=body + (alpha,))
    if extra: extra(d, cx, hy, neck, head_r)
    if accent: d.polygon([(cx - sh_w + 10, neck + 34), (cx + sh_w - 10, neck + 34), (cx + 40, neck + 90), (cx - 40, neck + 90)], fill=accent + (alpha,))
    if eyes:
        for ex in (-17, 17): d.ellipse([cx + ex - 7, hy - 4, cx + ex + 7, hy + 5], fill=eyes + (255,))
    # soft rim light
    a = img.split()[3]; edge = a.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(2))
    rim = Image.new("RGBA", img.size, (150, 190, 200, 0)); rim.putalpha(edge.point(lambda v: min(150, v)))
    img = Image.alpha_composite(img, rim); d = ImageDraw.Draw(img)
    tag = "PLACEHOLDER · " + name
    tw = d.textlength(tag, font=LBL); d.rounded_rectangle([cx - tw / 2 - 10, 676, cx + tw / 2 + 10, 708], 6, fill=(0, 0, 0, 170))
    d.text((cx - tw / 2, 678), tag, font=LBL, fill=(240, 220, 160, 255))
    img.save(f"{G}/sprites/{name.lower().replace(' ', '_')}.png")
def hair_long(d, cx, hy, neck, r): d.polygon([(cx - r - 6, hy - 10), (cx + r + 6, hy - 10), (cx + r + 30, neck + 120), (cx - r - 30, neck + 120)], fill=(16, 22, 34, 255))
def lance(d, cx, hy, neck, r):
    hair_long(d, cx, hy, neck, r); d.line([(cx + 150, neck - 120), (cx + 70, 720)], fill=(120, 110, 90, 255), width=8); d.polygon([(cx + 150, neck - 150), (cx + 166, neck - 112), (cx + 136, neck - 116)], fill=(190, 190, 180, 255))
def hat(d, cx, hy, neck, r): d.rectangle([cx - r - 30, hy - r - 2, cx + r + 30, hy - r + 10], fill=(18, 16, 14, 255)); d.rectangle([cx - r + 4, hy - r - 50, cx + r - 4, hy - r + 4], fill=(18, 16, 14, 255))
def cap(d, cx, hy, neck, r): d.pieslice([cx - r - 4, hy - r - 6, cx + r + 4, hy + r - 10], 180, 360, fill=(70, 72, 74, 255)); d.rectangle([cx, hy - 14, cx + r + 26, hy - 6], fill=(70, 72, 74, 255))
def scarf(d, cx, hy, neck, r): d.rectangle([cx - 40, neck - 8, cx + 40, neck + 24], fill=(60, 140, 90, 255)); d.polygon([(cx + 20, neck + 20), (cx + 44, neck + 20), (cx + 56, neck + 150), (cx + 30, neck + 150)], fill=(60, 140, 90, 255))
def apron(d, cx, hy, neck, r): d.rectangle([cx - 70, neck + 120, cx + 70, 700], fill=(196, 110, 50, 255)); d.ellipse([cx - r - 10, hy - r - 24, cx + r + 10, hy - 6], fill=(180, 90, 40, 255))
def lantern(d, cx, hy, neck, r): d.rectangle([cx - 160, neck + 160, cx - 120, neck + 220], fill=(250, 220, 140, 255)); d.line([(cx - 140, neck + 160), (cx - 110, neck + 90)], fill=(80, 80, 80, 255), width=4)
def notebook(d, cx, hy, neck, r): d.rectangle([cx + 70, neck + 150, cx + 120, neck + 220], fill=(220, 210, 180, 255))
def watch(d, cx, hy, neck, r): d.ellipse([cx + 40, neck + 130, cx + 70, neck + 160], fill=(200, 170, 90, 255)); d.line([(cx + 55, neck + 130), (cx + 30, neck + 60)], fill=(200, 170, 90, 255), width=3)
silhouette("Ione", (22, 30, 46), None, eyes=(240, 170, 60), extra=lance, tall=0.98)
silhouette("Tamsin", (34, 38, 40), None, eyes=None, extra=scarf, tall=0.9)
silhouette("Pell", (16, 16, 18), (110, 90, 50), extra=lambda d, *a: (hat(d, *a), watch(d, *a)), tall=1.0, coat_flare=40)
silhouette("Crane", (96, 102, 106), None, extra=None, tall=1.04, coat_flare=60)
silhouette("Pim", (74, 76, 78), None, eyes=None, extra=cap, child=True, h=470)
silhouette("Abena", (40, 30, 26), None, extra=apron, tall=0.9, coat_flare=20)
silhouette("Wren", (130, 170, 200), None, eyes=(250, 250, 255), extra=lantern, child=True, h=560, alpha=230)
silhouette("Linus", (52, 40, 30), None, extra=notebook, tall=0.96)
silhouette("Ruth", (170, 140, 40), None, extra=None, tall=0.95, coat_flare=30)
silhouette("Courier", (150, 200, 210), None, extra=None, tall=0.94, alpha=150)

# ---------- cut-ins (1280x220 strips, black with a motif) ----------
def strip(name, draw):
    img = Image.new("RGBA", (1280, 220), (6, 8, 10, 255)); d = ImageDraw.Draw(img); draw(img, d)
    d.rectangle([0, 0, 1279, 219], outline=(200, 170, 110, 255), width=3)
    f = font("IBMPlexSansCondensed-Regular.ttf", 16); d.text((1150, 196), "PLACEHOLDER", font=f, fill=(150, 140, 120, 255))
    img.save(f"{G}/cutins/{name}.png")
def eyes_amber(img, d):
    for ex in (470, 810):
        for r, c in ((70, (60, 30, 10)), (46, (200, 120, 30)), (26, (250, 190, 80)), (9, (20, 8, 0))): d.ellipse([ex - r * 1.6, 110 - r, ex + r * 1.6, 110 + r], fill=c + (255,))
        d.ellipse([ex - 40, 92, ex - 22, 104], fill=(255, 250, 230, 255))
strip("ione_eyes", eyes_amber)
def hand_glass(img, d):
    for k in range(60): x = random.randint(0, 1280); d.line([(x, 0), (x - 20, 220)], fill=(60, 90, 100, 120), width=1)
    d.ellipse([560, 40, 720, 200], fill=(170, 150, 130, 255))
    for k, (fx, fl) in enumerate(((530, 70), (575, 120), (640, 135), (705, 115), (760, 60))): d.rounded_rectangle([fx, 110 - fl, fx + 34, 120], 16, fill=(170, 150, 130, 255))
strip("hand_glass", hand_glass)
def wrist(img, d):
    d.rounded_rectangle([200, 70, 1080, 150], 40, fill=(160, 140, 125, 255))
    for x in (610, 650): d.ellipse([x - 8, 100, x + 8, 116], fill=(120, 10, 10, 255)); d.line([(x, 116), (x - 4, 170)], fill=(120, 10, 10, 255), width=4)
strip("wrist", wrist)
def barb(img, d):
    d.line([(0, 180), (900, 70)], fill=(140, 130, 110, 255), width=10); d.polygon([(900, 40), (1060, 60), (900, 100)], fill=(210, 210, 200, 255)); d.polygon([(930, 60), (960, 30), (970, 64)], fill=(210, 210, 200, 255))
    for k in range(14): y = random.randint(10, 210); d.line([(0, y), (1280, y - 120)], fill=(200, 200, 200, 70), width=2)
strip("lance_barb", barb)
def crane_hands(img, d):
    for hx in (460, 820):
        d.rounded_rectangle([hx - 90, 60, hx + 90, 180], 30, fill=(120, 126, 130, 255))
        for k in range(4): d.rounded_rectangle([hx - 86 + k * 46, 20, hx - 54 + k * 46, 90], 14, fill=(120, 126, 130, 255))
    d.ellipse([620, 90, 660, 130], fill=(230, 180, 90, 255))
strip("crane_hands", crane_hands)
def watch0311(img, d):
    d.ellipse([520, 10, 760, 210], fill=(190, 160, 90, 255)); d.ellipse([534, 22, 746, 198], fill=(236, 228, 206, 255))
    cx, cy = 640, 110
    for k in range(12): a = k / 12 * 2 * math.pi; d.line([(cx + 86 * math.sin(a), cy - 76 * math.cos(a)), (cx + 96 * math.sin(a), cy - 86 * math.cos(a))], fill=(40, 30, 20, 255), width=3)
    # 03:11 -> hour hand near 3, minute hand at 11 minutes
    ah = (3 + 11 / 60) / 12 * 2 * math.pi; am = 11 / 60 * 2 * math.pi
    d.line([(cx, cy), (cx + 50 * math.sin(ah), cy - 44 * math.cos(ah))], fill=(20, 16, 10, 255), width=7)
    d.line([(cx, cy), (cx + 78 * math.sin(am), cy - 70 * math.cos(am))], fill=(20, 16, 10, 255), width=4)
strip("watch_0311", watch0311)
def coin(img, d):
    d.ellipse([560, 30, 720, 190], fill=(200, 160, 80, 255)); d.ellipse([574, 44, 706, 176], outline=(140, 100, 40, 255), width=4)
    f = font("CormorantGaramond-Bold.ttf", 22); d.text((588, 82), "HIGH WATER", font=f, fill=(110, 76, 30, 255)); d.text((604, 110), "MEMORIAL", font=f, fill=(110, 76, 30, 255))
    for k in range(8): y = 40 + k * 18; d.arc([530 - k * 6, y, 750 + k * 6, y + 60], 200, 340, fill=(255, 140, 60, 90), width=2)
strip("warm_coin", coin)

# ---------- FX ----------
def rain(name, n, alpha, length):
    img = Image.new("RGBA", (1280, 1440), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for k in range(n):
        x = random.randint(-40, 1320); y = random.randint(0, 1440); L = random.randint(length // 2, length)
        d.line([(x, y), (x - L * 0.18, y + L)], fill=(190, 215, 225, random.randint(alpha // 3, alpha)), width=1)
    img.save(f"{G}/fx/{name}.png")
rain("rain_far", 900, 90, 40); rain("rain_near", 260, 150, 90)
glass = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(glass)
for k in range(220):
    x, y, r = random.randint(0, 1280), random.randint(0, 720), random.randint(2, 7)
    d.ellipse([x - r, y - r, x + r, y + r * 1.3], fill=(200, 225, 235, 60)); d.ellipse([x - r // 3, y - r // 2, x, y], fill=(255, 255, 255, 110))
    if random.random() < .15: d.line([(x, y), (x + random.randint(-3, 3), y + random.randint(30, 120))], fill=(200, 225, 235, 50), width=2)
glass.save(f"{G}/fx/rain_glass.png")
sp = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(sp)
for k in range(70): y = random.randint(-200, 900); d.line([(0, y), (1280, y - 500)], fill=(230, 230, 220, random.randint(40, 120)), width=random.choice((1, 2, 3)))
sp.save(f"{G}/fx/speedlines.png")
vg = Image.new("L", (1280, 720), 0); d = ImageDraw.Draw(vg); d.ellipse([-260, -200, 1540, 920], fill=255); vg = vg.filter(ImageFilter.GaussianBlur(160))
v = Image.new("RGBA", (1280, 720), (0, 0, 0, 255)); v.putalpha(ImageChops.invert(vg).point(lambda a: int(a * 0.92))); v.save(f"{G}/fx/vignette.png")
# split diagonal mask helper images
for nm, col in (("split_line", (240, 220, 170, 255)),):
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.line([(820, -10), (460, 730)], fill=col, width=6); im.save(f"{G}/fx/{nm}.png")
# corpse silhouette for the forecast (green coat, scorched cuff)
im = Image.new("RGBA", (900, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.ellipse([60, 120, 170, 210], fill=(40, 44, 40, 255)); d.polygon([(160, 130), (720, 110), (760, 200), (170, 220)], fill=(34, 62, 44, 255))
d.polygon([(700, 120), (880, 150), (880, 180), (720, 200)], fill=(28, 30, 32, 255)); d.rectangle([420, 60, 470, 130], fill=(34, 62, 44, 255)); d.rectangle([420, 52, 470, 64], fill=(20, 14, 10, 255))
d.text((330, 250), "PLACEHOLDER · forecast", font=LBL, fill=(240, 220, 160, 255)); im.save(f"{G}/sprites/forecast_body.png")
print("proc ok")
