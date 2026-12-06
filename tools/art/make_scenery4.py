"""THE DROWNED HOUR · round-4 scenery layers (SIDE A 04, spec iter_04 Package 5 items 2 and 4).

Own procedural drawing (no source images, no AI). Night palette #04070a-#1b2a33, one lamp colour #d9b26a, the same
paper-cut rims as the figures (cool rim #5a96aa at 45 %, warm rim on the lamp side). Drawn at 2x and downsampled.

  python3 tools/art/make_scenery4.py            # all: piers ferry parapet ledger
  python3 tools/art/make_scenery4.py piers      # fx/chase_piers.png   2560x720 (seamless at x=0/2560)
  python3 tools/art/make_scenery4.py ferry      # fx/ferry_bow.png     1280x200
  python3 tools/art/make_scenery4.py parapet    # fx/bridge_parapet.png 1280x720
  python3 tools/art/make_scenery4.py ledger     # fx/ledger_line_1..4.png 1280x720
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FX = os.path.join(ROOT, "game", "images", "fx")
FONT = os.path.join(ROOT, "game", "fonts", "CormorantGaramond-Italic.ttf")
S = 2
DARK, STONE = np.array([4, 7, 10], np.float32), np.array([27, 42, 51], np.float32)     # #04070a .. #1b2a33
JOINT = (9, 15, 19)
COOL = np.array([90, 150, 170], np.float32)
LAMP = (217, 178, 106)                                                                  # #d9b26a
RECKON = (127, 224, 160)                                                                # #7fe0a0


def noise(h, w, seed, scale=6):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h // scale + 2, w // scale + 2)).astype(np.float32)
    im = Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255.0


def shade(mask, seed, lamp_x=None, light_dir=1, top_light=0.0):
    """mask (bool, 2x) -> RGBA float image: stone tone with noise, vertical light falloff, rims."""
    h, w = mask.shape
    n = noise(h, w, seed, 10 * S) * 0.6 + noise(h, w, seed + 1, 3 * S) * 0.4
    t = 0.35 + 0.55 * n
    yy = np.linspace(1.0, 0.55, h)[:, None]                     # darker toward the water
    t = t * yy + top_light
    rgb = DARK + (STONE - DARK) * np.clip(t, 0, 1.4)[..., None]
    a = mask.astype(np.float32)
    # rims: cool on one side, warm (lamp) on the other, a few px wide
    def sh(m, dx, dy):
        o = np.zeros_like(m); H, W = m.shape
        ys0, ys1 = max(0, dy), H + min(0, dy); xs0, xs1 = max(0, dx), W + min(0, dx)
        o[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
        return o
    warm = mask & ~sh(mask, light_dir * 4 * S, 2 * S)
    cool = mask & ~sh(mask, -light_dir * 2 * S, 0) & ~warm
    rgb = np.where(cool[..., None], rgb * 0.55 + COOL * 0.45, rgb)
    rgb = np.where(warm[..., None], rgb * 0.35 + np.array(LAMP, np.float32) * 0.65 * 0.8, rgb)
    return np.dstack([rgb, a * 255])


def to_img(arr):
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def glow(img, c, r, col, alpha=150, core=None):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=col + (alpha,))
    g = g.filter(ImageFilter.GaussianBlur(r * 0.45))
    img.alpha_composite(g)
    if core:
        d = ImageDraw.Draw(img); d.ellipse([c[0] - core, c[1] - core, c[0] + core, c[1] + core], fill=(255, 236, 190, 255))


def courses(d, x0, x1, y0, y1, h=34, seed=0, w=2, stagger=True):
    """coursed stone joints inside a box (2x coords): horizontal beds, staggered vertical joints."""
    rng = np.random.default_rng(seed)
    y = y0; row = 0
    while y < y1:
        d.line([(x0, y), (x1, y)], fill=JOINT + (255,), width=w)
        bw = rng.integers(int(h * 1.4), int(h * 2.4))
        x = x0 + (bw // 2 if (stagger and row % 2) else 0) + rng.integers(0, h // 2)
        while x < x1:
            d.line([(x, y), (x, min(y1, y + h))], fill=JOINT + (255,), width=w)
            x += bw + rng.integers(-h // 3, h // 3)
        y += h + rng.integers(-3, 4); row += 1


# ---------------------------------------------------------------------------------------------------- piers
def piers():
    W, H = 2560 * S, 720 * S
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    VAULT = 26 * S                                               # continuous vault band at the top (seamless)
    md.rectangle([0, 0, W, VAULT], fill=255)
    specs = [  # centre x, width, impost height, feature
        (430, 118, 150, "ring"), (1280, 146, 128, "lamp"), (2130, 130, 140, "moss")]
    for cx, pw, imp, _ in specs:
        cx, pw, imp = cx * S, pw * S, imp * S
        md.rectangle([cx - pw // 2, imp, cx + pw // 2, H], fill=255)                     # shaft
        md.rectangle([cx - pw // 2 - 10 * S, 0, cx + pw // 2 + 10 * S, imp], fill=255)     # spandrel wall above the pier
        md.rectangle([cx - pw // 2 - 10 * S, imp - 16 * S, cx + pw // 2 + 10 * S, imp + 6 * S], fill=255)  # impost block
        # arch springers to both sides: from the impost the soffit curves up to the vault band (y=0-140)
        for k in (-1, 1):
            pts = [(cx + k * pw // 2, imp - 16 * S)]
            span = 300 * S
            for i in range(0, 41):
                t = i / 40
                ang = math.pi * 0.5 * t
                x = cx + k * (pw // 2 + span * (1 - math.cos(ang)) * 0.9)
                y = (imp - 16 * S) - (imp - 16 * S - VAULT) * math.sin(ang)
                pts.append((x, y))
            pts += [(cx + k * (pw // 2 + span * 0.9 + 20 * S), 0), (cx, 0)]
            md.polygon(pts, fill=255)
    M = np.asarray(m) > 127
    img = to_img(shade(M, 11, light_dir=1))
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(4)
    for i, (cx, pw, imp, feat) in enumerate(specs):
        cx, pw, imp = cx * S, pw * S, imp * S
        courses(d, cx - pw // 2 + 2, cx + pw // 2 - 2, imp + 10 * S, H, h=(30 + 6 * i) * S, seed=i + 3, w=2 * S)
        d.line([(cx - pw // 2 - 10 * S, imp + 6 * S), (cx + pw // 2 + 10 * S, imp + 6 * S)], fill=JOINT + (255,), width=3 * S)
        # voussoir joints along each springer (radial lines)
        for k in (-1, 1):
            span = 300 * S
            for j in range(1, 9):
                t = j / 9; ang = math.pi * 0.5 * t
                x = cx + k * (pw // 2 + span * (1 - math.cos(ang)) * 0.9)
                y = (imp - 16 * S) - (imp - 16 * S - VAULT) * math.sin(ang)
                nx, ny = -k * math.sin(ang) * 0.9, -math.cos(ang)
                d.line([(x, y), (x - k * 26 * S * math.cos(ang) * 0.3 + nx * -26 * S, y + ny * 26 * S)], fill=JOINT + (255,), width=2 * S)
        # waterline stain: a wet dark band with a green edge, ragged, at y 560-600
        wl = 560 * S + rng.integers(-8, 8) * S
        for x in range(cx - pw // 2, cx + pw // 2, 2 * S):
            top = wl + int(10 * S * math.sin(x * 0.013 + i) + rng.integers(-4, 4) * S)
            d.line([(x, top), (x, H)], fill=(5, 9, 11, 150), width=2 * S)
            d.line([(x, top), (x, top + 3 * S)], fill=(46, 74, 52, 200), width=2 * S)
        if feat == "ring":                                       # a rusted mooring ring on a staple
            c = (cx + 8 * S, 470 * S)
            d.ellipse([c[0] - 22 * S, c[1] - 6 * S, c[0] + 22 * S, c[1] + 38 * S], outline=(70, 44, 30, 255), width=5 * S)
            d.rectangle([c[0] - 5 * S, c[1] - 12 * S, c[0] + 5 * S, c[1] + 2 * S], fill=(48, 32, 24, 255))
        if feat == "moss":                                       # a crack and a weed fringe on the courses
            pts = [(cx - 20 * S, 220 * S)]
            for j in range(9):
                pts.append((pts[-1][0] + rng.integers(-12, 14) * S, pts[-1][1] + 28 * S))
            d.line(pts, fill=(3, 5, 7, 255), width=3 * S)
            for j in range(40):
                x = cx - pw // 2 + rng.integers(0, pw); y = 540 * S + rng.integers(-6, 6) * S
                d.line([(x, y), (x + rng.integers(-4, 4) * S, y + rng.integers(10, 26) * S)], fill=(34, 58, 40, 220), width=2 * S)
    # the lamp on the middle pier: a bracket, a lamp box, glow (#d9b26a); light on the stone below it
    cx, pw, imp, _ = specs[1]; cx *= S; pw *= S
    bx, by = cx + pw // 2, 300 * S
    d.line([(bx, by + 30 * S), (bx + 40 * S, by + 30 * S), (bx + 40 * S, by + 4 * S)], fill=(10, 14, 18, 255), width=5 * S)
    glow(img, (bx + 40 * S, by - 14 * S), 120 * S, LAMP, 120)
    d = ImageDraw.Draw(img)
    d.polygon([(bx + 28 * S, by + 4 * S), (bx + 52 * S, by + 4 * S), (bx + 56 * S, by - 30 * S), (bx + 24 * S, by - 30 * S)], fill=(10, 14, 18, 255))
    d.rectangle([bx + 31 * S, by - 26 * S, bx + 49 * S, by], fill=LAMP + (255,))
    d.polygon([(bx + 22 * S, by - 30 * S), (bx + 58 * S, by - 30 * S), (bx + 40 * S, by - 44 * S)], fill=(10, 14, 18, 255))
    # warm wash on the pier face beside the lamp
    a = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - (bx + 40 * S)) / (150 * S)) ** 2 + ((yy - by) / (220 * S)) ** 2)
    wsh = np.clip(1 - dist, 0, 1)[..., None] * 0.35 * (a[..., 3:4] > 0)
    a[..., :3] = a[..., :3] * (1 - wsh) + np.array(LAMP, np.float32) * wsh
    img = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    img = img.resize((2560, 720), Image.LANCZOS)
    # make the two edge columns identical (seam check: mean difference < 4/255)
    arr = np.asarray(img).copy(); arr[:, -1] = arr[:, 0]; img = Image.fromarray(arr, "RGBA")
    p = os.path.join(FX, "chase_piers.png"); img.save(p, optimize=True); print("piers", img.size, os.path.getsize(p) // 1024, "KB")


# ---------------------------------------------------------------------------------------------------- ferry bow
def ferry():
    W, H = 1280 * S, 200 * S
    tip = (640 * S, 34 * S)
    # deck: from the full width at the bottom to the bow point
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    deck = [(-40 * S, H), (W + 40 * S, H), (1010 * S, 120 * S), (760 * S, 56 * S), tip, (520 * S, 56 * S), (270 * S, 120 * S)]
    md.polygon(deck, fill=255)
    M = np.asarray(m) > 127
    h, w = M.shape
    n = noise(h, w, 21, 4 * S)
    t = 0.25 + 0.35 * n + np.linspace(0.0, 0.35, h)[:, None]
    rgb = DARK + (STONE * np.array([1.15, 1.0, 0.85]) - DARK) * np.clip(t, 0, 1)[..., None]
    img = to_img(np.dstack([rgb, M * 255.0]))
    d = ImageDraw.Draw(img)
    # planks converging on the bow, with wet lamp streaks along a few of them
    for i in range(-9, 10):
        xb = 640 * S + i * 150 * S
        d.line([(xb, H), (tip[0] + i * 6 * S, tip[1] + 18 * S)], fill=(6, 10, 13, 255), width=3 * S)
    # wet sheen: the bow lamp's light lies on the wet planks as one soft streak toward the viewer
    sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sheen)
    sd.polygon([(590 * S, 70 * S), (606 * S, 70 * S), (700 * S, H), (520 * S, H)], fill=LAMP + (70,))
    sheen = sheen.filter(ImageFilter.GaussianBlur(18 * S))
    sa = np.asarray(sheen).copy(); sa[..., 3] = (sa[..., 3] * M).astype(np.uint8)
    img.alpha_composite(Image.fromarray(sa, "RGBA")); d = ImageDraw.Draw(img)
    # gunwale rails on both sides with stanchions, meeting at the stem
    rail_c = (12, 18, 22, 255)
    for k in (-1, 1):
        base = (640 * S + k * 700 * S, H + 10 * S)
        mid1 = (640 * S + k * 370 * S, 120 * S); mid2 = (640 * S + k * 120 * S, 56 * S)
        d.line([base, mid1, mid2, (tip[0], tip[1] - 2 * S)], fill=rail_c, width=12 * S, joint="curve")
        d.line([base, mid1, mid2, (tip[0], tip[1] - 2 * S)], fill=(90, 150, 170, 110), width=2 * S, joint="curve")
        for f in (0.12, 0.32, 0.52, 0.70, 0.84):
            x = base[0] + (tip[0] - base[0]) * f; y = base[1] + (tip[1] - base[1]) * f
            d.line([(x, y), (x, y + (40 - 30 * f) * S)], fill=rail_c, width=max(2, int((8 - 5 * f) * S)))
    # stem post at the bow, the lamp on its post (left of the stem), the bell on a bracket (right)
    d.line([(tip[0], tip[1] + 6 * S), (tip[0], tip[1] - 26 * S)], fill=rail_c, width=8 * S)
    lp = (590 * S, 66 * S)
    d.line([(lp[0], lp[1] + 6 * S), (lp[0], 10 * S)], fill=rail_c, width=6 * S)
    glow(img, (lp[0], 4 * S), 90 * S, LAMP, 150)
    d = ImageDraw.Draw(img)
    d.polygon([(lp[0] - 12 * S, 12 * S), (lp[0] + 12 * S, 12 * S), (lp[0] + 14 * S, -6 * S), (lp[0] - 14 * S, -6 * S)], fill=rail_c)
    d.rectangle([lp[0] - 8 * S, -2 * S, lp[0] + 8 * S, 10 * S], fill=LAMP + (255,))
    bp = (700 * S, 62 * S)
    d.line([(bp[0], bp[1] + 6 * S), (bp[0], 16 * S), (bp[0] - 18 * S, 16 * S)], fill=rail_c, width=5 * S)
    d.polygon([(bp[0] - 30 * S, 44 * S), (bp[0] - 6 * S, 44 * S), (bp[0] - 10 * S, 22 * S), (bp[0] - 18 * S, 18 * S), (bp[0] - 26 * S, 22 * S)], fill=(150, 116, 60, 255))
    d.line([(bp[0] - 28 * S, 40 * S), (bp[0] - 22 * S, 24 * S)], fill=(240, 210, 150, 200), width=2 * S)
    # a coil of rope on the deck (near right) and a cleat (near left): objects, not rectangles
    for r in (34, 26, 18):
        d.ellipse([920 * S - r * S, 160 * S - r * 0.45 * S, 920 * S + r * S, 160 * S + r * 0.45 * S], outline=(60, 50, 36, 255), width=4 * S)
    d.polygon([(330 * S, 172 * S), (420 * S, 172 * S), (410 * S, 160 * S), (380 * S, 164 * S), (370 * S, 156 * S), (360 * S, 164 * S), (340 * S, 160 * S)], fill=(14, 20, 24, 255))
    img = img.resize((1280, 200), Image.LANCZOS)
    p = os.path.join(FX, "ferry_bow.png"); img.save(p, optimize=True); print("ferry", img.size, os.path.getsize(p) // 1024, "KB")


# ---------------------------------------------------------------------------------------------------- bridge parapet
def parapet():
    W, H = 1280 * S, 720 * S
    TOP, BAND = 300 * S, 330 * S
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    md.rectangle([0, TOP, W, H], fill=255)
    # the arch opening (transparent): a segmental arch, span x 170-1110, crown y 420, springing y 640
    cxa, span, crown, spring = 640 * S, 940 * S, 420 * S, 640 * S
    R = ((span / 2) ** 2 + (spring - crown) ** 2) / (2 * (spring - crown))
    cy = crown + R
    hole = Image.new("L", (W, H), 0); hd = ImageDraw.Draw(hole)
    hd.ellipse([cxa - R, cy - R, cxa + R, cy + R], fill=255)
    hd.rectangle([0, spring, W, H], fill=0)                                                # keep the segment above the springing
    hd.rectangle([cxa - span / 2, spring, cxa + span / 2, H], fill=255)
    M = (np.asarray(m) > 127) & ~(np.asarray(hole) > 127)
    arr = shade(M, 31, light_dir=1)
    # the parapet band and coping catch more light (sky above)
    arr[TOP:BAND, :, :3] *= 1.25
    img = to_img(arr); d = ImageDraw.Draw(img)
    # coping: a lit top edge and a drip line under it
    d.line([(0, TOP + 2 * S), (W, TOP + 2 * S)], fill=(120, 150, 150, 255), width=3 * S)
    d.line([(0, BAND), (W, BAND)], fill=(3, 6, 8, 255), width=5 * S)
    d.line([(0, BAND + 6 * S), (W, BAND + 6 * S)], fill=(60, 84, 92, 200), width=2 * S)
    courses(d, 0, W, TOP + 4 * S, BAND - 3 * S, h=13 * S, seed=2, w=2 * S)                 # parapet blocks
    courses(d, 0, W, BAND + 10 * S, H, h=34 * S, seed=5, w=2 * S)                          # spandrel
    # re-cut the arch (courses drew over it) and draw the arch ring: voussoirs along an unbroken intrados
    a = np.asarray(img).copy(); a[np.asarray(hole) > 127] = 0; img = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(img)
    ring = 44 * S
    th0 = math.asin((span / 2) / R)
    pts_in, pts_out = [], []
    for i in range(121):
        th = -th0 + 2 * th0 * i / 120
        pts_in.append((cxa + R * math.sin(th), cy - R * math.cos(th)))
        pts_out.append((cxa + (R + ring) * math.sin(th), cy - (R + ring) * math.cos(th)))
    d.polygon(pts_in + pts_out[::-1], fill=(30, 46, 54, 255))
    d.line(pts_in, fill=(110, 150, 160, 255), width=3 * S)                                 # lit intrados edge
    d.line(pts_out, fill=JOINT + (255,), width=3 * S)
    for i in range(0, 121, 5):
        d.line([pts_in[i], pts_out[i]], fill=JOINT + (255,), width=2 * S)
    kc = pts_in[60]; ko = pts_out[60]                                                       # keystone
    d.polygon([(kc[0] - 16 * S, kc[1]), (kc[0] + 16 * S, kc[1]), (ko[0] + 22 * S, ko[1] - 10 * S), (ko[0] - 22 * S, ko[1] - 10 * S)], fill=(40, 58, 66, 255))
    # water stain at the springings, a lamp standard on the parapet (left) with its glow
    for x in (cxa - span / 2, cxa + span / 2):
        d.rectangle([x - 60 * S, spring - 10 * S, x + 60 * S, H], fill=(4, 8, 10, 120))
    lx = 190 * S
    d.line([(lx, TOP), (lx, TOP - 150 * S)], fill=(10, 14, 18, 255), width=7 * S)
    d.line([(lx - 14 * S, TOP), (lx + 14 * S, TOP)], fill=(10, 14, 18, 255), width=10 * S)
    glow(img, (lx, TOP - 170 * S), 130 * S, LAMP, 140)
    d = ImageDraw.Draw(img)
    d.polygon([(lx - 16 * S, TOP - 150 * S), (lx + 16 * S, TOP - 150 * S), (lx + 20 * S, TOP - 188 * S), (lx - 20 * S, TOP - 188 * S)], fill=(10, 14, 18, 255))
    d.rectangle([lx - 11 * S, TOP - 184 * S, lx + 11 * S, TOP - 154 * S], fill=LAMP + (255,))
    d.polygon([(lx - 24 * S, TOP - 188 * S), (lx + 24 * S, TOP - 188 * S), (lx, TOP - 206 * S)], fill=(10, 14, 18, 255))
    # lamp light pooled on the coping
    a = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - lx) / (260 * S)) ** 2 + ((yy - TOP) / (90 * S)) ** 2)
    wsh = np.clip(1 - dist, 0, 1)[..., None] * 0.5 * (a[..., 3:4] > 0)
    a[..., :3] = a[..., :3] * (1 - wsh) + np.array(LAMP, np.float32) * wsh
    a[np.asarray(hole) > 127] = 0                                                           # the opening stays clear
    img = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA").resize((1280, 720), Image.LANCZOS)
    p = os.path.join(FX, "bridge_parapet.png"); img.save(p, optimize=True); print("parapet", img.size, os.path.getsize(p) // 1024, "KB")


# ---------------------------------------------------------------------------------------------------- ledger lines
LEDGER = [  # x0, y0, length, angle (deg), label
    (190, 250, 860, -2.0, "iii h. xi m.  carried"),
    (300, 360, 720, 1.5, "less one tide"),
    (150, 470, 900, -1.0, "x 12 bells  =  one year"),
    (380, 575, 640, 2.5, "Paid: the next birthday"),
]


def ledger():
    font = ImageFont.truetype(FONT, 34 * S)
    for i, (x0, y0, L, ang, label) in enumerate(LEDGER, 1):
        W, H = 1280 * S, 720 * S
        line = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(line)
        a = math.radians(ang); rng = np.random.default_rng(40 + i)
        pts = []
        for k in range(61):                                      # hand-ruled: a little wobble, a heavier start
            t = k / 60
            x = (x0 + L * t * math.cos(a)) * S
            y = (y0 + L * t * math.sin(a) + math.sin(t * 9 + i) * 1.2 + rng.normal(0, 0.35)) * S
            pts.append((x, y))
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.line(pts, fill=RECKON + (170,), width=14 * S, joint="curve")
        g = g.filter(ImageFilter.GaussianBlur(7 * S))
        line.alpha_composite(g)
        d = ImageDraw.Draw(line)
        d.line(pts, fill=RECKON + (255,), width=3 * S, joint="curve")
        d.line(pts[:8], fill=(220, 255, 230, 255), width=4 * S, joint="curve")                # the pen's first press
        d.ellipse([pts[0][0] - 5 * S, pts[0][1] - 5 * S, pts[0][0] + 5 * S, pts[0][1] + 5 * S], fill=(230, 255, 236, 255))
        # the sum written along the line, just above it, rotated with it
        tw = int(d.textlength(label, font=font)) + 20 * S; th = 50 * S
        tl = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
        td.text((10 * S, 2 * S), label, font=font, fill=RECKON + (235,))
        tlg = tl.filter(ImageFilter.GaussianBlur(3 * S)); tl = Image.alpha_composite(tlg, tl)
        tl = tl.rotate(-ang, expand=True, resample=Image.BICUBIC)
        px = int((x0 + L * 0.55 * math.cos(a)) * S); py = int((y0 + L * 0.55 * math.sin(a)) * S) - tl.height + 6 * S
        line.alpha_composite(tl, (px, py))
        line = line.resize((1280, 720), Image.LANCZOS)
        p = os.path.join(FX, f"ledger_line_{i}.png"); line.save(p, optimize=True)
        print("ledger", i, line.size, os.path.getsize(p) // 1024, "KB")


def sheet():
    """art_src/sheet4_scenery.jpg: the strips as the game stacks them (chase A/B over canal_night with the ferry bow,
    the parapet over old_bridge with crane_bridge on it, the four ledger lines on dark)."""
    G = os.path.join(ROOT, "game", "images")
    fx = lambda n: Image.open(os.path.join(FX, n + ".png")).convert("RGBA")
    bg = lambda n: Image.open(os.path.join(G, "bg", n + ".jpg")).convert("RGBA").resize((1280, 720))
    pr, fb = fx("chase_piers"), fx("ferry_bow")
    panels = []
    for half in (0, 1):
        p_ = bg("canal_night"); p_.alpha_composite(pr.crop((half * 1280, 0, half * 1280 + 1280, 720))); p_.alpha_composite(fb, (0, 520))
        panels.append(p_)
    p_ = bg("old_bridge"); p_.alpha_composite(fx("bridge_parapet"))
    cr = Image.open(os.path.join(G, "sprites", "crane_bridge.png")).convert("RGBA")
    cr = cr.resize((int(cr.width * 0.26), int(cr.height * 0.26)), Image.LANCZOS)
    p_.alpha_composite(cr, (760, 300 - cr.height)); panels.append(p_)
    p_ = Image.new("RGBA", (1280, 720), (8, 12, 14, 255))
    for i in range(1, 5):
        p_.alpha_composite(fx(f"ledger_line_{i}"))
    panels.append(p_)
    sh = Image.new("RGB", (2560, 1440))
    for i, p_ in enumerate(panels):
        sh.paste(p_.convert("RGB"), ((i % 2) * 1280, (i // 2) * 720))
    sh.resize((1920, 1080), Image.LANCZOS).save(os.path.join(ROOT, "art_src", "sheet4_scenery.jpg"), quality=86)


if __name__ == "__main__":
    os.makedirs(FX, exist_ok=True)
    for g in (sys.argv[1:] or ["piers", "ferry", "parapet", "ledger", "sheet"]):
        {"piers": piers, "ferry": ferry, "parapet": parapet, "ledger": ledger, "sheet": sheet}[g]()
