"""THE DROWNED HOUR · Night 4 set (round 5, SIDE A, spec loop/iter_05/spec.md Package 5 item 5).

Own procedural drawing in the current paper-cut kit (flat layered cut-outs, warm lamp rim #eeb25a, cool night
fill, paper grain). No source images, no AI, nothing traced. The museum APIs (Cleveland CC0, Met open access) were
searched first (tools/art/bg_fetch5.py, slots "lamp" and "basin": 13 + n candidates, none a lamp room or a drained
basin at night), so both rooms are own drawing.

  python3 tools/art/make_night4.py                 # all
  python3 tools/art/make_night4.py lighthouse market lanterns sellers thralls glasses eyes
"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
G = os.path.join(ROOT, "game", "images")
FDIR = os.path.join(ROOT, "game", "fonts")
WARM = (238, 178, 90)
COOL = (90, 150, 170)
RECKON = (127, 224, 160)
BODY = (13, 20, 28)
WW, WH = 1440, 810                         # backgrounds are drawn at the _wide size, then scaled to 1280x720
S = 2


def grad(h, w, top, bot):
    t = np.linspace(0, 1, h)[:, None, None]
    return np.array(top, np.float32) * (1 - t) + np.array(bot, np.float32) * t + np.zeros((h, w, 3), np.float32)


def glow(a, x, y, r, col, k):
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    a += np.array(col, np.float32) * (k * np.exp(-d * d * 2.2))[..., None]


def paste(a, layer):
    """composite an RGBA layer (PIL, same size as a) over the float array a."""
    l = np.asarray(layer).astype(np.float32)
    al = l[..., 3:4] / 255
    a[...] = a * (1 - al) + l[..., :3] * al


def L(w=WW, h=WH):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def dn(im, w=WW, h=WH):
    return im.resize((w, h), Image.LANCZOS)


def Q(pts):
    return [(x * S, y * S) for x, y in pts]


def grain_vignette(a, seed, v=0.38):
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
    a *= (1 - v * np.clip((r - 0.35) / 0.65, 0, 1) ** 1.5)[..., None]
    rng = np.random.default_rng(seed)
    paper = Image.fromarray((rng.random((h // 4, w // 4)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    a *= (0.94 + 0.12 * np.asarray(paper)[..., None] / 255)
    a += rng.normal(0, 2.4, (h, w))[..., None]
    return a


def rim(layer, col=WARM, dx=-4, dy=-2, k=0.85):
    """warm rim on the lamp side of every cut-out in an RGBA layer (as the figures)."""
    A = np.asarray(layer.getchannel("A")).astype(np.int16)
    sh = np.zeros_like(A); h, w = A.shape
    ys0, ys1 = max(0, dy), h + min(0, dy); xs0, xs1 = max(0, dx), w + min(0, dx)
    sh[ys0:ys1, xs0:xs1] = A[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    edge = np.clip(A - sh, 0, 255).astype(np.float32) / 255 * k
    a = np.asarray(layer).astype(np.float32).copy()
    for c in range(3):
        a[..., c] = a[..., c] * (1 - edge) + col[c] * edge
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def save_bg(a, name):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im.save(os.path.join(G, "bg", name + "_wide.jpg"), quality=88)
    small = im.resize((1280, 720), Image.LANCZOS); small.save(os.path.join(G, "bg", name + ".jpg"), quality=88)
    m = np.asarray(small.convert("L")).mean()
    print(name, "mean lum %.1f" % m, os.path.getsize(os.path.join(G, "bg", name + ".jpg")) // 1024, "KB", flush=True)
    return m


# ====================================================================== the lamp room of the dead lighthouse
def lighthouse():
    a = grad(WH, WW, (16, 22, 26), (10, 13, 16))
    # the curved stone wall: vertical courses darkening toward the edges (a round room)
    wall, d = L()
    for i in range(26):
        x0 = i * 58 - 20
        t = abs((x0 + 29) - WW / 2) / (WW / 2)
        c = int(40 - 22 * t)
        d.rectangle(Q([(x0, 0), (x0 + 56, 560)])[0] + Q([(x0 + 56, 560)])[0], fill=(c, c + 6, c + 8, 255))
        for j in range(9):
            y = j * 64 + (i % 2) * 32
            d.line(Q([(x0, y), (x0 + 56, y)]), fill=(c - 12, c - 8, c - 6, 255), width=2 * S)
    paste(a, dn(wall))
    # the one window to the sea (image right): an arch, grey afternoon over the water, a cloth half across it
    win, d = L()
    wx0, wx1, wy0, wy1 = 1010, 1250, 120, 470
    d.rectangle(Q([(wx0 - 18, wy0 - 10), (wx1 + 18, wy1 + 22)])[0] + Q([(wx1 + 18, wy1 + 22)])[0], fill=(22, 28, 32, 255))
    d.pieslice(Q([(wx0 - 18, wy0 - 130), (wx1 + 18, wy0 + 110)])[0] + Q([(wx1 + 18, wy0 + 110)])[0], 180, 360, fill=(22, 28, 32, 255))
    paste(a, dn(win))
    sky = grad(wy1 - wy0 + 120, wx1 - wx0, (120, 132, 136), (150, 158, 156))
    sea_y = 300 - (wy0 - 120)
    sea = grad(sky.shape[0] - sea_y, wx1 - wx0, (70, 92, 98), (40, 56, 62))
    sky[sea_y:] = sea
    rng = np.random.default_rng(3)
    for k in range(40):                                        # wave lines on the sea
        y = rng.integers(sea_y + 4, sky.shape[0] - 2); x = rng.integers(0, wx1 - wx0 - 40)
        sky[y:y + 2, x:x + rng.integers(14, 60)] += 26
    m = Image.new("L", (wx1 - wx0, sky.shape[0]), 0); md = ImageDraw.Draw(m)
    md.rectangle([0, 120, wx1 - wx0, sky.shape[0]], fill=255); md.pieslice([0, 0, wx1 - wx0, 240], 180, 360, fill=255)
    sub = a[wy0 - 120:wy1, wx0:wx1]; mm = np.asarray(m)[..., None] / 255
    a[wy0 - 120:wy1, wx0:wx1] = sub * (1 - mm) + sky * mm
    bars, d = L()
    for x in (wx0 + 80, wx0 + 160):
        d.line(Q([(x, wy0 - 110), (x, wy1)]), fill=(14, 18, 22, 255), width=6 * S)
    for y in (wy0 + 60, wy0 + 200, wy0 + 300):
        d.line(Q([(wx0, y), (wx1, y)]), fill=(14, 18, 22, 255), width=6 * S)
    # the heavy cloth pulled across the left two thirds of the window (she sleeps out the day here)
    d.polygon(Q([(wx0 - 30, wy0 - 120), (wx0 + 150, wy0 - 120), (wx0 + 120, wy0 + 120), (wx0 + 160, wy1 + 20), (wx0 - 30, wy1 + 30)]), fill=(30, 22, 24, 255))
    for x in (wx0 + 10, wx0 + 50, wx0 + 96):
        d.line(Q([(x, wy0 - 110), (x + 14, wy1 + 20)]), fill=(20, 14, 16, 255), width=3 * S)
    paste(a, dn(bars))
    # the window's grey light across the floor
    glow(a, 1080, 640, 380, (110, 130, 136), 0.28)
    glow(a, 1150, 320, 200, (140, 150, 150), 0.22)
    # floor: boards converging, an iron hatch to the stair
    fl, d = L()
    d.polygon(Q([(0, 560), (WW, 560), (WW, WH), (0, WH)]), fill=(26, 24, 24, 255))
    for i in range(-12, 26):
        d.line(Q([(WW / 2 + i * 24, 560), (WW / 2 + i * 120, WH)]), fill=(16, 15, 16, 255), width=2 * S)
    d.polygon(Q([(170, 690), (390, 690), (420, 790), (140, 790)]), fill=(18, 22, 26, 255))
    d.line(Q([(170, 690), (390, 690), (420, 790), (140, 790), (170, 690)]), fill=(60, 66, 70, 255), width=3 * S)
    d.ellipse(Q([(270, 728), (290, 748)]), fill=(70, 76, 80, 255))
    paste(a, dn(fl))
    # the great lens, dark: a beehive of prism rings on an iron pedestal, centre-left, catching the window light
    lens, d = L()
    lx, ly0, ly1, lw = 610, 110, 520, 190
    d.polygon(Q([(lx - 120, 520), (lx + 120, 520), (lx + 150, 640), (lx - 150, 640)]), fill=(20, 24, 28, 255))   # pedestal
    for k in range(5):
        d.line(Q([(lx - 130 - k * 4, 540 + k * 20), (lx + 130 + k * 4, 540 + k * 20)]), fill=(34, 40, 44, 255), width=2 * S)
    for i in range(14):                                       # rings from the bottom up, the middle widest
        t0, t1 = i / 14, (i + 1) / 14
        y0, y1 = ly1 - (ly1 - ly0) * t0, ly1 - (ly1 - ly0) * t1
        wd = lambda t: lw * (0.62 + 0.38 * math.sin(math.pi * (0.12 + 0.8 * t)))
        d.polygon(Q([(lx - wd(t0), y0), (lx + wd(t0), y0), (lx + wd(t1), y1), (lx - wd(t1), y1)]), fill=(12 + i % 2 * 5, 17 + i % 2 * 6, 20 + i % 2 * 6, 255))
        d.line(Q([(lx - wd(t0), y0), (lx + wd(t0), y0)]), fill=(46, 58, 60, 255), width=2 * S)
        d.line(Q([(lx + wd(t0) * 0.55, y0 - 3), (lx + wd(t0) * 0.95, y0 - 3)]), fill=(96, 110, 108, 255), width=2 * S)
    d.ellipse(Q([(lx - 120, 84), (lx + 120, 136)]), fill=(24, 30, 34, 255))                                      # cap
    d.polygon(Q([(lx - 30, 30), (lx + 30, 30), (lx + 40, 96), (lx - 40, 96)]), fill=(20, 24, 28, 255))           # vent
    for x in (-150, -50, 50, 150):                            # the brass frame's uprights
        d.line(Q([(lx + x * 1.1, 120), (lx + x * 1.25, 330), (lx + x * 1.1, 520)]), fill=(64, 58, 44, 255), width=4 * S)
    lens = rim(dn(lens), col=(150, 160, 160), dx=5, dy=-2, k=0.7)                                                 # lit from the window
    paste(a, lens)
    # the glint: window light caught in three prism rings (the lens is dark, not lit)
    for (y, w_) in ((240, 120), (300, 150), (370, 140)):
        glow(a, lx + w_ * 0.8, y, 26, (170, 180, 176), 0.35)
    # her corner: a cot with a blanket and the lance leaning on the wall (image left)
    cot, d = L()
    d.polygon(Q([(40, 600), (420, 600), (440, 640), (20, 640)]), fill=(22, 18, 20, 255))
    d.polygon(Q([(60, 560), (400, 566), (420, 604), (40, 604)]), fill=(46, 30, 34, 255))                         # blanket
    d.line(Q([(80, 576), (380, 582)]), fill=(70, 46, 50, 255), width=3 * S)
    for x in (34, 410):
        d.line(Q([(x, 640), (x, 690)]), fill=(18, 16, 18, 255), width=8 * S)
    d.line(Q([(470, 690), (520, 210)]), fill=(14, 18, 24, 255), width=9 * S)                                    # the lance
    d.polygon(Q([(512, 222), (528, 222), (524, 180)]), fill=(70, 74, 78, 255))
    paste(a, rim(dn(cot), dx=5, dy=-2, k=0.5))
    # a wick-trimmer's tin and the old oil can on a shelf (the keeper's things)
    sh_, d = L()
    d.rectangle(Q([(760, 300), (930, 312)])[0] + Q([(930, 312)])[0], fill=(30, 26, 22, 255))
    d.polygon(Q([(790, 300), (830, 300), (826, 250), (794, 250)]), fill=(52, 46, 36, 255))
    d.line(Q([(830, 262), (860, 240)]), fill=(52, 46, 36, 255), width=4 * S)
    d.rectangle(Q([(870, 272), (910, 300)])[0] + Q([(910, 300)])[0], fill=(60, 52, 40, 255))
    paste(a, rim(dn(sh_), col=(150, 160, 160), dx=5, dy=-2, k=0.6))
    a = grain_vignette(a, 11)
    return save_bg(a, "lighthouse_lamp")


# ====================================================================== the drained Tallow basin at the year's lowest water
def market():
    a = grad(WH, WW, (14, 22, 28), (20, 26, 26))
    glow(a, 720, 250, 520, (60, 80, 84), 0.25)                 # fog band over the far sea-wall
    far, d = L()
    # far sea-wall with the dead lighthouse and the bell turret on it
    d.polygon(Q([(0, 300), (WW, 292), (WW, 360), (0, 366)]), fill=(26, 34, 38, 255))
    d.polygon(Q([(1080, 300), (1104, 150), (1136, 150), (1160, 300)]), fill=(24, 30, 34, 255))
    d.polygon(Q([(1094, 150), (1146, 150), (1140, 120), (1100, 120)]), fill=(28, 34, 38, 255))
    d.rectangle(Q([(300, 230), (330, 300)])[0] + Q([(330, 300)])[0], fill=(24, 30, 34, 255))
    d.polygon(Q([(292, 232), (338, 232), (315, 206)]), fill=(24, 30, 34, 255))
    paste(a, dn(far))
    # the basin floor: wet mud, pools that hold the sky
    mud, d = L()
    d.polygon(Q([(0, 366), (WW, 360), (WW, WH), (0, WH)]), fill=(30, 28, 24, 255))
    rnd = random.Random(8)
    for _ in range(26):
        y = rnd.uniform(380, 790); w_ = rnd.uniform(60, 260) * (0.4 + (y - 360) / 450); x = rnd.uniform(-40, WW)
        d.ellipse(Q([(x, y), (x + w_, y + w_ * 0.08 + 3)]), fill=(52, 66, 70, 255))
    for i in range(14):                                       # ruts and channels running toward the gate
        x = rnd.uniform(0, WW)
        d.line(Q([(x, WH), (720 + (x - 720) * 0.25, 370)]), fill=(22, 20, 18, 255), width=3 * S)
    paste(a, dn(mud))
    # quay walls left and right, receding; stair cut in the right wall (the Tallow stair)
    qw, d = L()
    d.polygon(Q([(0, 120), (380, 300), (380, 372), (0, 560)]), fill=(28, 32, 34, 255))
    d.polygon(Q([(WW, 110), (1060, 296), (1060, 366), (WW, 570)]), fill=(28, 32, 34, 255))
    for k in range(9):
        t = k / 9
        d.line(Q([(0, 120 + 440 * t), (380, 300 + 72 * t)]), fill=(18, 22, 24, 255), width=2 * S)
        d.line(Q([(WW, 110 + 460 * t), (1060, 296 + 70 * t)]), fill=(18, 22, 24, 255), width=2 * S)
    for k in range(7):                                        # the stair
        x = 1180 + k * 26; y = 190 + k * 40
        d.polygon(Q([(x, y), (x + 60, y - 20), (x + 60, y + 4), (x, y + 24)]), fill=(40, 44, 46, 255))
    d.polygon(Q([(0, 100), (380, 292), (380, 300), (0, 120)]), fill=(54, 58, 58, 255))            # coping
    d.polygon(Q([(WW, 92), (1060, 288), (1060, 296), (WW, 110)]), fill=(54, 58, 58, 255))
    paste(a, rim(dn(qw), col=(110, 130, 136), dx=-3, dy=-3, k=0.5))
    # stranded hulls, keels on the mud, leaning; ropes still to the walls
    hl, d = L()
    def hull(x, y, wd, ht, lean, col):
        pts = []
        for i in range(25):
            t = i / 24
            pts.append((x + wd * t, y - ht * 0.15 * math.sin(math.pi * t) + lean * t))
        bottom = [(x + wd * (1 - t), y + ht * (0.85 * math.sin(math.pi * (1 - t)) ** 0.6) + lean * (1 - t)) for t in np.linspace(0, 1, 25)]
        d.polygon(Q(pts + bottom), fill=col)
        for k in range(1, 4):
            d.line(Q([(px, py + ht * 0.2 * k) for px, py in pts[2:-2]]), fill=(14, 16, 18, 255), width=2 * S)
        return pts
    p1 = hull(40, 470, 420, 190, -40, (20, 22, 24, 255))
    d.line(Q([(120, 440), (130, 160)]), fill=(18, 20, 22, 255), width=10 * S)                    # a mast
    d.line(Q([(130, 170), (10, 260)]), fill=(30, 32, 34, 255), width=2 * S)
    p2 = hull(1000, 480, 400, 170, 50, (22, 22, 24, 255))
    d.line(Q([(1220, 500), (1200, 200)]), fill=(18, 20, 22, 255), width=9 * S)
    hull(520, 382, 180, 60, 6, (24, 28, 30, 255))
    hull(840, 380, 140, 52, -8, (24, 28, 30, 255))
    for x in (470, 980):                                       # mooring posts in the mud
        d.rectangle(Q([(x, 440), (x + 16, 560)])[0] + Q([(x + 16, 560)])[0], fill=(18, 20, 22, 255))
    paste(a, rim(dn(hl), dx=4, dy=-3, k=0.55))
    # warm pools of lantern light on the mud (the market's lanterns themselves are the fg plane)
    for (x, y, r, k) in ((520, 470, 160, 0.20), (860, 460, 150, 0.18), (300, 640, 240, 0.16), (1140, 650, 220, 0.16), (720, 400, 120, 0.14)):
        glow(a, x, y, r, WARM, k)
    a = grain_vignette(a, 13)
    return save_bg(a, "market_low_water")


# ====================================================================== fg: three rows of lanterns on poles (parallax)
def lanterns():
    w, h = 1920, 720
    im, d = L(w, h)
    gl, g = L(w, h)
    rnd = random.Random(21)
    for row, (base, top, sc, step, alpha) in enumerate(((560, 300, 0.55, 140, 200), (640, 250, 0.8, 210, 230), (760, 180, 1.15, 330, 255))):
        x = rnd.uniform(20, step)
        while x < w - 20:
            pole_top = top + rnd.uniform(-20, 30)
            d.line(Q([(x, h + 10), (x, pole_top)]), fill=(10, 12, 14, alpha), width=max(2, int(6 * sc)) * S)
            arm = rnd.choice((-1, 1)) * 34 * sc
            d.line(Q([(x, pole_top + 10 * sc), (x + arm, pole_top + 6 * sc)]), fill=(10, 12, 14, alpha), width=max(2, int(4 * sc)) * S)
            lx, ly = x + arm, pole_top + 14 * sc
            lw_, lh_ = 18 * sc, 28 * sc
            d.polygon(Q([(lx - lw_ / 2, ly), (lx + lw_ / 2, ly), (lx + lw_ * 0.6, ly + lh_), (lx - lw_ * 0.6, ly + lh_)]), fill=(255, 210, 130, 255))
            d.polygon(Q([(lx - lw_ * 0.7, ly), (lx + lw_ * 0.7, ly), (lx, ly - 12 * sc)]), fill=(10, 12, 14, 255))
            d.rectangle(Q([(lx - lw_ * 0.65, ly + lh_), (lx + lw_ * 0.65, ly + lh_ + 5 * sc)])[0] + Q([(lx + lw_ * 0.65, ly + lh_ + 5 * sc)])[0], fill=(10, 12, 14, 255))
            g.ellipse(Q([(lx - 60 * sc, ly - 50 * sc), (lx + 60 * sc, ly + 80 * sc)]), fill=WARM + (110,))
            x += step * rnd.uniform(0.8, 1.25)
    gl = dn(gl, w, h).filter(ImageFilter.GaussianBlur(18))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.alpha_composite(gl); out.alpha_composite(dn(im, w, h))
    out.save(os.path.join(G, "fg", "market_lanterns.png"), optimize=True)
    print("fg/market_lanterns", out.size, os.path.getsize(os.path.join(G, "fg", "market_lanterns.png")) // 1024, "KB", flush=True)


# ====================================================================== sprites: the Sodden stall-keepers (crowd strips)
KINDS = ["shawl", "apron_cap", "stoop_stick", "tall_hat_coat", "bonnet", "pole_lamp", "child", "hood_basket"]


def seller(d, cx, base, sc, kind, ink):
    """one stall-keeper standing on the mud, feet at y=base (S coords applied by caller via Q)."""
    hh = 22 * sc; sw = 46 * sc; ht = 300 * sc
    if kind == "child": ht *= 0.62; sw *= 0.7; hh *= 0.85
    if kind == "stoop_stick": ht *= 0.86
    top = base - ht; hx = cx + (14 * sc if kind == "stoop_stick" else 0)
    body = [(hx - 10 * sc, top + hh * 2), (hx + 10 * sc, top + hh * 2), (cx + sw, top + hh * 2 + 24 * sc),
            (cx + sw * 1.15, base - ht * 0.45), (cx + sw * (1.5 if kind in ("shawl", "bonnet", "apron_cap") else 1.05), base),
            (cx - sw * (1.5 if kind in ("shawl", "bonnet", "apron_cap") else 1.05), base), (cx - sw * 1.15, base - ht * 0.45), (cx - sw, top + hh * 2 + 24 * sc)]
    d.polygon(Q(body), fill=ink)
    d.ellipse(Q([(hx - hh * 0.8, top), (hx + hh * 0.8, top + hh * 2)]), fill=ink)
    if kind == "shawl":
        d.polygon(Q([(hx - hh * 1.2, top + hh * 0.6), (hx + hh * 1.2, top + hh * 0.6), (cx + sw * 1.4, top + hh * 4), (cx - sw * 1.4, top + hh * 4)]), fill=ink)
    elif kind == "apron_cap":
        d.ellipse(Q([(hx - hh, top - hh * 0.3), (hx + hh * 1.3, top + hh * 0.6)]), fill=ink)
    elif kind == "stoop_stick":
        d.line(Q([(cx + sw * 1.4, base), (cx + sw * 1.1, base - ht * 0.6)]), fill=ink, width=int(6 * sc * S))
    elif kind == "tall_hat_coat":
        d.rectangle(Q([(hx - hh * 0.7, top - hh * 1.6), (hx + hh * 0.7, top + hh * 0.3)])[0] + Q([(hx + hh * 0.7, top + hh * 0.3)])[0], fill=ink)
        d.rectangle(Q([(hx - hh * 1.2, top + hh * 0.2), (hx + hh * 1.2, top + hh * 0.45)])[0] + Q([(hx + hh * 1.2, top + hh * 0.45)])[0], fill=ink)
    elif kind == "bonnet":
        d.pieslice(Q([(hx - hh * 1.3, top - hh * 0.4), (hx + hh * 1.3, top + hh * 2.2)])[0] + Q([(hx + hh * 1.3, top + hh * 2.2)])[0], 180, 360, fill=ink)
    elif kind == "pole_lamp":
        d.line(Q([(cx - sw * 1.3, base), (cx - sw * 1.3, top - 80 * sc)]), fill=ink, width=int(5 * sc * S))
        d.line(Q([(cx - sw * 1.3, top - 76 * sc), (cx - sw * 0.6, top - 70 * sc)]), fill=ink, width=int(4 * sc * S))
    elif kind == "hood_basket":
        d.polygon(Q([(hx - hh * 1.1, top + hh * 1.6), (hx, top - hh * 0.6), (hx + hh * 1.1, top + hh * 1.6)]), fill=ink)
        d.ellipse(Q([(cx + sw * 0.6, base - ht * 0.55), (cx + sw * 2.0, base - ht * 0.35)]), fill=ink)
    # the stall plank in front of every other keeper
    return top


def sellers(name, seed, kinds_order):
    w, h = 2200, 720
    im, d = L(w, h)
    rnd = random.Random(seed)
    x = 140
    for i, kind in enumerate(kinds_order):
        sc = 1.0 if i % 2 == 0 else 0.68                      # two scales: near and a row behind
        base = 700 if sc == 1.0 else 600
        cx = x + rnd.uniform(-20, 20)
        seller(d, cx, base, sc, kind, (16, 22, 26, 235 if sc == 1.0 else 200))
        if i % 2 == 0:                                         # a plank stall with a few glasses on it
            d.rectangle(Q([(cx + 70, base - 120), (cx + 230, base - 108)])[0] + Q([(cx + 230, base - 108)])[0], fill=(12, 16, 18, 240))
            for k in range(4):
                gx = cx + 84 + k * 36
                d.rounded_rectangle(Q([(gx, base - 156), (gx + 16, base - 120)])[0] + Q([(gx + 16, base - 120)])[0], radius=4 * S, fill=(60, 84, 80, 230))
            for lx in (cx + 76, cx + 222):
                d.line(Q([(lx, base - 108), (lx, base)]), fill=(12, 16, 18, 240), width=4 * S)
        x += rnd.uniform(220, 290)
    im = dn(im, w, h)
    im = rim(im, col=RECKON, dx=-3, dy=-2, k=0.45)              # the Sodden: a faint sea-green edge, not the lamp rim
    p = os.path.join(G, "sprites", name + ".png"); im.save(p, optimize=True)
    print("sprite", name, im.size, os.path.getsize(p) // 1024, "KB", flush=True)


# ====================================================================== sprites: Crane's two Tallied dockers (make_fig kit)
def thralls():
    import make_fig as F
    for name, kind in (("thrall_a", "docker_a"), ("thrall_b", "docker_b")):
        im = F.tallied(kind)
        sc = 620 / im.height
        im = im.resize((int(im.width * sc), 620), Image.LANCZOS)
        p = os.path.join(G, "sprites", name + ".png"); im.save(p, optimize=True)
        print("sprite", name, im.size, os.path.getsize(p) // 1024, "KB", flush=True)


# ====================================================================== inserts: lamp-glasses, Ione's eyes paler
def font(px, style="Italic"):
    return ImageFont.truetype(os.path.join(FDIR, f"CormorantGaramond-{style}.ttf"), int(px))


def finish_insert(a, name, seed):
    a = grain_vignette(a, seed, v=0.42)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    p = os.path.join(G, "inserts", name + ".jpg"); im.save(p, quality=88)
    print("insert", name, im.size, os.path.getsize(p) // 1024, "KB", flush=True)


def glasses():
    w, h = 1280, 720
    a = grad(h, w, (8, 12, 14), (18, 22, 24))
    glow(a, 760, 300, 360, WARM, 0.22)
    im, d = L(w, h)
    d.polygon(Q([(-10, 500), (1290, 470), (1290, 560), (-10, 600)]), fill=(52, 40, 30, 255))          # the plank
    d.line(Q([(-10, 500), (1290, 470)]), fill=(96, 76, 56, 255), width=3 * S)
    for k in range(6):
        d.line(Q([(0, 520 + k * 12), (1280, 492 + k * 12)]), fill=(40, 30, 22, 255), width=S)
    tags = ["04:10", "02:58", "23:15", "01:01"]
    xs = [220, 470, 720, 970]
    for i, (x, t) in enumerate(zip(xs, tags)):
        base = 500 - (x + 60) * 30 / 1300
        lit_ = i == 0
        body = (70, 96, 92, 220) if not lit_ else (150, 170, 140, 235)
        d.rounded_rectangle(Q([(x, base - 250), (x + 130, base)])[0] + Q([(x + 130, base)])[0], radius=34 * S, fill=body)
        d.rectangle(Q([(x + 40, base - 300), (x + 90, base - 246)])[0] + Q([(x + 90, base - 246)])[0], fill=body)
        d.rectangle(Q([(x + 34, base - 326), (x + 96, base - 296)])[0] + Q([(x + 96, base - 296)])[0], fill=(60, 44, 30, 255))   # cork
        d.line(Q([(x + 20, base - 220), (x + 26, base - 40)]), fill=(220, 236, 226, 120), width=5 * S)                         # highlight
        # the echo inside: a little smoke of light, one glass faintly lit
        d.ellipse(Q([(x + 30, base - 170), (x + 100, base - 70)]), fill=(RECKON + (90,)) if not lit_ else (255, 226, 160, 200))
        # the paper tag on a string, the time in ink
        tx, ty = x + 70, base - 140
        d.line(Q([(x + 70, base - 300), (tx + 40, ty - 20)]), fill=(170, 160, 140, 255), width=2 * S)
        d.polygon(Q([(tx + 10, ty - 20), (tx + 120, ty - 28), (tx + 126, ty + 26), (tx + 16, ty + 34)]), fill=(206, 194, 166, 255))
        d.ellipse(Q([(tx + 20, ty - 6), (tx + 30, ty + 4)]), fill=(120, 110, 90, 255))
        d.text(((tx + 38) * S, (ty - 16) * S), t, font=font(34 * S, "SemiBold"), fill=(40, 30, 26, 255))
    paste(a, rim(dn(im, w, h), dx=-4, dy=-3, k=0.5))
    glow(a, 285, 330, 120, (255, 220, 150), 0.35)
    finish_insert(a, "lamp_glasses", 71)


def eyes(name, iris_hex, seed):
    import make_inserts as MI
    MB = MI.MB
    w, h = 1280, 720
    b = MI.fig("L", face="face")
    cx = 640
    face = b.skull(cx, -520, 1500, 560, jaw=0.74, chin=0.20)
    b.shape("face", face, (58, 64, 78))
    b.shape("hair", [(-10, -10), (1290, -10), (1290, 110), (980, 150), (640, 170), (300, 150), (-10, 110)], (11, 15, 24))
    iris = tuple(int(iris_hex[i:i + 2], 16) for i in (1, 3, 5))
    for k in (-1, 1):
        b.eye((cx + k * 250, 360), 300, 120, iris, (118, 110, 110), open_=0.95, side=k, iris_r=74)
        b.brow((cx + k * 250, 200), 330, 8, (10, 12, 18), th=40, arch=24, side=k)
    b.nose((cx, 650), 220, (120, 118, 126), (24, 26, 34))
    b.head = dict(cx=cx, y0=0, HH=720, hw=560)
    figim, _ = b.render({})
    figim = MI.edge_fix(figim)
    bg = np.zeros((h, w, 3), np.float32) + 10
    paste(bg, figim)
    finish_insert(bg, name, seed)


JOBS = {"lighthouse": lighthouse, "market": market, "lanterns": lanterns,
        "sellers": lambda: (sellers("echo_sellers_a", 31, KINDS), sellers("echo_sellers_b", 47, [KINDS[i] for i in (5, 2, 7, 0, 3, 6, 1, 4)])),
        "thralls": thralls, "glasses": glasses,
        "eyes": lambda: (eyes("ione_eyes_1", "#cfa06a", 81), eyes("ione_eyes_2", "#c4b49a", 82))}

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(JOBS)):
        JOBS[n]()
