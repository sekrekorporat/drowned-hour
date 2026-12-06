"""THE DROWNED HOUR · close-up inserts (round 3, SIDE A, spec iter_03 Package 5 items 2 + 4).

Own procedural drawing in the figures' "lamplit paper-cut" style (no source images, no AI, nothing traced). The
subjects are drawn with the bust machinery of tools/art/make_bust.py (Bezier cut-outs, warm rim on the lamp side,
cool rim on the other, lids/irises for eyes) on a painted night background (blue-green #03080b-#1d3a40 + lamp glow,
vignette, grain). 1280x720 opaque JPG q88, <= 300 KB, subject >= 40 % of the frame height.

The subject's bounding box (from the cut-out's own alpha, before the background goes under it) is written to
art_src/inserts_subject.json; tools/art/insert_check.py checks it and the file sizes.

  python3 tools/art/make_inserts.py              # all inserts -> game/images/inserts/*.jpg + art_src/sheet3_inserts.jpg
  python3 tools/art/make_inserts.py bite loaf
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_bust as MB                                       # noqa: E402

MB.W, MB.H = 1280, 720                                       # the Bust machinery works on any canvas size
MB.FADE = 0                                                  # the round-4 bust bottom fade is for busts only
W, H, S = 1280, 720, MB.S
ROOT = MB.ROOT
OUT = os.path.join(ROOT, "game", "images", "inserts")
SUBJ = os.path.join(ROOT, "art_src", "inserts_subject.json")
bez, path, mirror = MB.bez, MB.path, MB.mirror
BODY, DETAIL, WARM, BRASS, INK, GREY = MB.BODY, MB.DETAIL, MB.WARM, MB.BRASS, MB.INK, MB.GREY
SKIN_IONE = (58, 64, 78)
SKIN_SORIN = (82, 66, 58)
GREY_GLOVE = (92, 98, 104)


def fig(light="L", face="skin"):
    b = MB.Bust(light); b.face_name = face
    b.head = dict(cx=0, y0=0, HH=0, hw=0)
    return b


def background(top=(4, 10, 13), bottom=(22, 44, 50), glows=(), seed=1):
    """vertical night gradient + warm lamp glows [(x, y, r, strength)] (final px)."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = (yy / H)[..., None]
    rgb = np.array(top, np.float32) * (1 - t) + np.array(bottom, np.float32) * t
    for (gx, gy, gr, k) in glows:
        d = np.sqrt((xx - gx) ** 2 + (yy - gy) ** 2) / gr
        rgb += np.array(WARM, np.float32) * (k * np.exp(-d * d * 2.2))[..., None]
    return rgb


def finish(rgb, fig_rgba=None, over=None, seed=7):
    """composite the cut-out and an overlay, then vignette + grain; returns PIL RGB and the subject bbox."""
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    box = None
    if fig_rgba is not None:
        fig_rgba = edge_fix(fig_rgba)
        im.alpha_composite(fig_rgba)
        a = np.array(fig_rgba.getchannel("A")) > 128
        ys, xs = np.nonzero(a)
        box = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    if over is not None:
        im.alpha_composite(over)
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
    v = 1 - 0.42 * np.clip((r - 0.35) / 0.65, 0, 1) ** 1.5
    a = a * v[..., None]
    a += np.random.default_rng(seed).normal(0, 2.6, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), box


def capsule(c, along, half, r, n=10):
    """a rounded bar centred at c, axis direction `along` (unit), half-length `half`, radius r."""
    ux, uy = along; nx, ny = -uy, ux
    a = (c[0] - ux * half, c[1] - uy * half); b = (c[0] + ux * half, c[1] + uy * half)
    pts = []
    th0 = math.atan2(ny, nx)
    for i in range(n + 1):
        t = th0 - math.pi * i / n
        pts.append((b[0] + math.cos(t) * r, b[1] + math.sin(t) * r))
    for i in range(n + 1):
        t = th0 + math.pi - math.pi * i / n
        pts.append((a[0] + math.cos(t) * r, a[1] + math.sin(t) * r))
    return pts


def edge_fix(im, b=10):
    """the bust renderer rims the silhouette where it meets the canvas edge too; at a frame edge the cut-out
    simply continues, so mirror the pixels just inside over those border bands."""
    a = np.array(im)
    a[:, :b] = a[:, b:2 * b][:, ::-1]; a[:, -b:] = a[:, -2 * b:-b][:, ::-1]
    a[:b] = a[b:2 * b][::-1]; a[-b:] = a[-2 * b:-b][::-1]
    return Image.fromarray(a, "RGBA")


def overlay():
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    return o, ImageDraw.Draw(o)


def down(o):
    return o.resize((W, H), Image.LANCZOS)


def rain(d, n, seed, angle=14, alpha=70, length=(40, 110), width=2):
    rnd = random.Random(seed); s = math.sin(math.radians(angle)); c = math.cos(math.radians(angle))
    for _ in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(-60, H)
        L = rnd.uniform(*length)
        d.line([(x * S, y * S), ((x + s * L) * S, (y + c * L) * S)], fill=(170, 205, 220, int(alpha * rnd.uniform(0.5, 1))), width=int(width * S))


# ====================================================================== Night 2 inserts
def bite():
    """a wrist turned up, two marks with one bead each (no gore); Ione's mouth comes down from the top edge."""
    rgb = background(glows=[(260, 120, 520, 0.22)])
    b = fig("L", face="skin")
    # Sorin's forearm from the lower left, wrist at the centre, palm up, fingers relaxed to the right
    arm = path((-40, 610), ((180, 560), (420, 500), (640, 470)),
               ((760, 456), (860, 452), (930, 462)),
               ((1010, 440), (1110, 436), (1180, 452)),                 # fingers
               ((1230, 466), (1236, 492), (1196, 500)),
               ((1120, 512), (1040, 520), (980, 548)),
               ((900, 590), (800, 610), (700, 616)),
               ((520, 630), (260, 700), (-40, 760)))
    b.shape("skin", arm, SKIN_SORIN)
    b.shape("sleeve", path((-40, 560), ((120, 540), (260, 520), (330, 520)), ((360, 600), (380, 680), (360, 760)), (-40, 760)), BODY)
    b.line(bez((330, 522), (352, 590), (368, 660), (360, 740), 12), 4, (40, 58, 74, 255), "det")
    for i, (x0, y0, x1, y1) in enumerate([(1000, 468, 1180, 450), (996, 486, 1190, 474), (990, 504, 1170, 494)]):
        b.taper(bez((x0, y0), ((x0 + x1) / 2, y0 - 10), ((x0 + x1) / 2 + 20, y1 - 4), (x1, y1), 10), 3, 1.5, (56, 42, 38, 220), "det")
    # tendons and veins on the inner wrist (cool), the crease of the palm
    for k, y in enumerate((520, 540, 560)):
        b.taper(bez((470, y + 34), (560, y + 10), (650, y - 4), (760, y - 16 - k * 4), 10), 2.5, 1.5, (70, 100, 120, 170), "det")
    b.taper(bez((860, 470), (900, 500), (940, 520), (990, 528), 10), 3, 1.5, (56, 42, 38, 200), "det")
    # the two marks with one dark bead each
    for (x, y) in ((700, 494), (748, 488)):
        b.dot((x, y), 7, (30, 10, 12, 255)); b.dot((x + 1, y + 10), 5, (128, 22, 28, 255), ry=7); b.dot((x - 2, y - 2), 1.8, (230, 190, 180, 255))
    # Ione's mouth from the top edge: chin, parted lips, two long teeth; bob hair at the sides
    face = path((420, -20), ((420, 120), (520, 230), (660, 236)), ((800, 240), (900, 130), (900, -20)))
    b.shape("ione", face, SKIN_IONE)
    for k in (-1, 1):
        cx = 660 + k * 250
        b.shape("hair", path((cx - 60, -20), ((cx - 50, 60), (cx - 30, 150), (cx - k * 20 + 10, 200)), ((cx + 40, 170), (cx + 60, 60), (cx + 70, -20))), (11, 15, 24))
    b.poly([(574, 150), (746, 150), (726, 196), (660, 204), (594, 196)], (22, 10, 14, 255))          # open mouth
    b.taper(bez((566, 146), (620, 132), (700, 132), (754, 146), 14), 6, 6, (110, 72, 80, 255))      # upper lip
    b.taper(bez((590, 204), (630, 216), (690, 216), (730, 204), 14), 5, 5, (110, 72, 80, 255))      # lower lip
    for x in (612, 708):
        b.poly([(x - 9, 152), (x + 9, 152), (x + 1, 226)], (240, 236, 226, 255))                   # the two long teeth
    b.poly([(630, 152), (690, 152), (684, 168), (636, 168)], (214, 210, 200, 255))
    o, d = overlay()
    # a breath of warm light between the teeth and the wrist
    d.ellipse([(640 - 160) * S, (330 - 60) * S, (640 + 160) * S, (330 + 60) * S], fill=(238, 178, 90, 26))
    im, _ = b.render({})
    return finish(rgb, im, down(o.filter(ImageFilter.GaussianBlur(30 * S))))


def loaf():
    """the drowned baker's last loaf on a peel, flour on the boards, water coming over the sill."""
    rgb = background(top=(6, 10, 12), bottom=(18, 30, 34), glows=[(980, 260, 480, 0.30)])
    o, d = overlay()
    # the window sill and the water: a band at the bottom, cool lines, a thin skin of water on the sill
    d.rectangle([0, 560 * S, W * S, 600 * S], fill=(30, 36, 38, 255))
    d.rectangle([0, 600 * S, W * S, H * S], fill=(10, 20, 24, 255))
    for i in range(14):
        y = 612 + i * 8 + (i % 3)
        d.line([(random.Random(i).uniform(0, 300) * S, y * S), (random.Random(i + 9).uniform(700, 1280) * S, y * S)], fill=(90, 140, 156, 60 + (i % 4) * 12), width=2 * S)
    d.polygon([(0, 556 * S), (W * S, 552 * S), (W * S, 566 * S), (0, 570 * S)], fill=(110, 160, 176, 120))   # water over the sill
    b = fig("L", face="crust")
    # the peel: a flat paddle, its long handle to the lower right
    b.shape("peel", path((150, 470), ((150, 380), (260, 330), (460, 330)), ((700, 330), (820, 380), (820, 470)),
                         ((820, 540), (740, 560), (480, 560)), ((260, 560), (150, 540), (150, 470))), (96, 70, 46))
    b.stroke("peel", [(800, 470), (1320, 640)], 44, (96, 70, 46))
    # the loaf: a high dome, scored three times, flour on the crown
    b.shape("crust", path((240, 470), ((236, 320), (360, 196), (486, 194)), ((620, 192), (740, 310), (736, 470)),
                          ((660, 500), (320, 500), (240, 470))), (150, 96, 48))
    for k, (x0, y0, x1, y1) in enumerate([(330, 300, 470, 250), (380, 360, 600, 270), (470, 410, 660, 330)]):
        b.taper(bez((x0, y0), ((x0 + x1) / 2, y0 - 30), ((x0 + x1) / 2 + 10, y1 - 26), (x1, y1), 12), 12, 4, (222, 184, 120, 255))
        b.taper(bez((x0 + 4, y0 + 10), ((x0 + x1) / 2, y0 - 16), ((x0 + x1) / 2 + 10, y1 - 12), (x1, y1 + 10), 12), 4, 2, (60, 34, 18, 230))
    rnd = random.Random(3)
    for _ in range(260):
        x, y = rnd.gauss(470, 120), rnd.gauss(260, 50)
        b.dot((x, y), rnd.uniform(1, 3.2), (232, 224, 206, rnd.randint(90, 200)))
    for _ in range(140):                                     # flour fallen on the peel and the boards
        x, y = rnd.uniform(160, 820), rnd.uniform(500, 560)
        b.dot((x, y), rnd.uniform(1, 2.5), (220, 214, 196, rnd.randint(60, 160)))
    b.line(bez((170, 520), (300, 548), (600, 548), (800, 520), 14), 3, (120, 88, 58, 255), "det")
    for x in (300, 470, 640):
        b.line([(x, 340), (x + 10, 550)], 2, (80, 58, 38, 200), "det")
    im, _ = b.render({})
    bg = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    bg.alpha_composite(down(o))
    return finish(np.asarray(bg.convert("RGB")).astype(np.float32), im, None, seed=11)


def tiller():
    """two hands on the ferry tiller, rain across the frame."""
    rgb = background(top=(5, 12, 16), bottom=(16, 34, 40), glows=[(200, 160, 420, 0.24)])
    b = fig("L", face="hands")
    # the tiller bar from lower left to upper right, the iron ring at its end
    b.stroke("bar", [(-60, 700), (1340, 210)], 62, (62, 46, 32))
    b.line([(-60, 676), (1340, 186)], 3, (110, 82, 54, 255), "det")
    b.line(bez((-60, 718), (400, 560), (900, 386), (1340, 232), 20), 2.5, (40, 28, 20, 255), "det")
    # two hands (fists round the bar), sleeves from the bottom edge
    L = math.hypot(1400, 490); d = (1400 / L, -490 / L); nrm = (-d[1], d[0])      # along the bar, across it (down-right)
    def fist(cx, cy, sl):
        b.shape("sleeve", path((cx - 120, 760), ((cx - 116, cy + 160), (cx - 80, cy + 110), (cx - 30, cy + 90)),
                               ((cx + 30, cy + 90), (cx + 80, cy + 130), (cx + 100, 760))), BODY)
        b.line(bez((cx - 104, cy + 150), (cx - 50, cy + 128), (cx + 20, cy + 126), (cx + 84, cy + 140), 10), 5, (60, 82, 100, 255), "det")  # cuff
        b.shape("hands", path((cx - 86, cy + 120), ((cx - 110, cy + 40), (cx - 70, cy - 30), (cx, cy - 40)),
                              ((cx + 70, cy - 40), (cx + 100, cy + 30), (cx + 80, cy + 120))), SKIN_SORIN)      # back of the hand
        for i in range(4):                                   # the fingers, wrapped over the near face of the bar
            off = (i - 1.5) * 40
            fc = (cx + d[0] * off - nrm[0] * 6, cy + d[1] * off - nrm[1] * 6)
            b.shape("hands", capsule(fc, nrm, 30, 21), SKIN_SORIN)
            if i:
                q = (cx + d[0] * (off - 20), cy + d[1] * (off - 20))
                b.taper([(q[0] - nrm[0] * 44, q[1] - nrm[1] * 44), (q[0], q[1]), (q[0] + nrm[0] * 40, q[1] + nrm[1] * 40)], 4, 2, (44, 32, 28, 255), "det")
            nail = (fc[0] + nrm[0] * 30, fc[1] + nrm[1] * 30)
            b.dot(nail, 7, (120, 96, 84, 200), ry=6, layer="det")
        b.taper(bez((cx - 90, cy + 40), (cx - 60, cy - 10), (cx - 10, cy - 40), (cx + 50, cy - 50), 10), 7, 3, (44, 32, 28, 255), "det")  # thumb over the top
    fist(430, 540, 0)
    fist(880, 384, 1)
    b.shape("bar_end", [(1200, 210), (1290, 180), (1300, 230), (1210, 262)], (62, 46, 32))
    b.ellipse("ring", (1250, 214), 36, 30, (40, 44, 48))
    b.ellipse("ring_hole", (1250, 214), 18, 14, (10, 14, 18))
    im, _ = b.render({})
    o, d = overlay()
    rain(d, 260, 4, angle=16, alpha=90)
    return finish(rgb, im, down(o), seed=12)


def almanac_page():
    """a ruled page, a column of tide times, an ink blot; lamplight from the upper left."""
    rgb = background(top=(6, 10, 12), bottom=(14, 22, 24), glows=[(300, 140, 700, 0.30)])
    pg = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
    # the page (slightly turned), paper in lamplight
    corners = [(250, 40), (1080, 70), (1050, 700), (220, 680)]
    d.polygon([(x * S, y * S) for x, y in corners], fill=(160, 142, 108, 255))
    def P(u, v):                                             # page coords (0..1) -> canvas px (bilinear on the quad)
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = corners
        top = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); bot = (x3 + (x2 - x3) * u, y3 + (y2 - y3) * u)
        return (top[0] + (bot[0] - top[0]) * v) * S, (top[1] + (bot[1] - top[1]) * v) * S
    for i in range(1, 22):
        v = 0.10 + i * 0.04
        d.line([P(0.04, v), P(0.96, v)], fill=(92, 112, 120, 150), width=2 * S)
    d.line([P(0.16, 0.05), P(0.16, 0.97)], fill=(150, 60, 50, 160), width=2 * S)
    d.line([P(0.50, 0.14), P(0.50, 0.97)], fill=(92, 112, 120, 120), width=2 * S)
    fdir = os.path.join(ROOT, "game", "fonts")
    serif = [f for f in os.listdir(fdir) if f.lower().endswith((".ttf", ".otf")) and "cormorant" in f.lower()]
    font = ImageFont.truetype(os.path.join(fdir, sorted(serif)[0]), 30 * S) if serif else ImageFont.load_default()
    small = ImageFont.truetype(os.path.join(fdir, sorted(serif)[0]), 24 * S) if serif else font
    ink = (28, 24, 26, 235)
    d.text(P(0.20, 0.035), "HIGH WATER  ·  the Lock & the Lower Ward", font=font, fill=ink)
    rows = [("Mon", "02:14", "4.1"), ("", "14:40", "3.8"), ("Tue", "02:58", "4.4"), ("", "15:21", "4.0"),
            ("Wed", "03:41", "4.9"), ("", "16:05", "4.3"), ("Thu", "04:26", "5.2"), ("", "16:48", "4.6"),
            ("Fri", "05:12", "5.6"), ("", "17:33", "4.9")]
    for i, (day, t, h) in enumerate(rows):
        v = 0.125 + i * 0.08
        if day: d.text(P(0.04, v), day, font=small, fill=ink)
        d.text(P(0.20, v), t, font=small, fill=ink)
        d.text(P(0.36, v), h + " ft", font=small, fill=ink)
        d.text(P(0.54, v), "—" if i % 3 else "sluices shut", font=small, fill=(28, 24, 26, 150))
    # one entry struck through and corrected by hand
    d.line([P(0.19, 0.53), P(0.30, 0.525)], fill=(28, 24, 26, 230), width=3 * S)
    d.text(P(0.31, 0.505), "05:02?", font=small, fill=(120, 40, 34, 230))
    # the ink blot, with splashes
    rnd = random.Random(5); bx, by = P(0.70, 0.66)
    d.ellipse([bx - 70 * S, by - 52 * S, bx + 70 * S, by + 52 * S], fill=(16, 14, 20, 245))
    for _ in range(16):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(50, 120) * S; rr = rnd.uniform(4, 16) * S
        d.ellipse([bx + math.cos(a) * r - rr, by + math.sin(a) * r * 0.8 - rr, bx + math.cos(a) * r + rr, by + math.sin(a) * r * 0.8 + rr], fill=(16, 14, 20, 240))
    for _ in range(9):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(30, 70) * S
        d.line([(bx, by), (bx + math.cos(a) * r * 1.4, by + math.sin(a) * r)], fill=(16, 14, 20, 240), width=int(rnd.uniform(6, 14) * S))
    pg = down(pg)
    # lamplight fall-off over the page and a warm edge on the lamp side
    a = np.asarray(pg).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    lit = 1.05 - 0.55 * np.clip(np.sqrt((xx - 300) ** 2 + (yy - 100) ** 2) / 1100, 0, 1)
    a[..., :3] *= lit[..., None]
    pg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    m = np.array(pg.getchannel("A")) > 128
    edge = m & ~np.roll(np.roll(m, 3, 1), 2, 0)
    arr = np.asarray(pg).copy(); arr[edge, :3] = WARM
    pg = Image.fromarray(arr, "RGBA")
    return finish(rgb, pg, None, seed=13)


def over(*ims):
    """stack several cut-outs (each rendered on its own, so each keeps its own rims) into one."""
    out = ims[0].copy()
    for im in ims[1:]:
        out.alpha_composite(im)
    return out


def sp2_eyes_streak():
    """Ione's eyes (bust style, ember irises) and one lance-light streak across the full width."""
    rgb = background(top=(4, 8, 10), bottom=(10, 18, 22))
    b = fig("L", face="face")
    cx = 640
    b.shape("face", b.skull(cx, -330, 1180, 600, jaw=0.80, chin=0.28, cheek=0.98), SKIN_IONE)
    # the bob: a straight-cut fringe across the top, side locks that curve in along the cheeks
    b.shape("hair", path((-40, -40), (1320, -40), (1320, 178), ((1000, 196), (300, 196), (-40, 178))), (11, 15, 24))
    for k in (-1, 1):
        b.shape("hair", path((cx + k * 720, -40), (cx + k * 430, -40), (cx + k * 430, 186),
                             ((cx + k * 500, 300), (cx + k * 492, 540), (cx + k * 400, 760)), (cx + k * 720, 760)), (11, 15, 24))
    for x in range(-10, 1300, 52):
        b.taper([(x, 0), (x + 4, 90), (x + 2, 180)], 7, 2, (30, 40, 56, 255), "det")
    for k in (-1, 1):
        for j in (40, 110):
            b.taper(bez((cx + k * (430 + j), 200), (cx + k * (500 + j), 320), (cx + k * (490 + j), 520), (cx + k * (400 + j), 740), 14), 5, 2, (30, 40, 56, 255), "det")
    for k in (-1, 1):
        ex = cx + k * 230
        b.eye((ex, 352), 290, 104, (222, 100, 58), (96, 90, 94), open_=0.82, side=k, iris_r=64, glow=(255, 110, 50))
        b.brow((ex, 352 - 136), 270, 10, (10, 12, 18), th=30, arch=14, side=k)
    b.nose((cx, 590), 130, (110, 116, 132), (30, 30, 40))
    im, _ = b.render({})
    o, d = overlay()
    # the streak: a thin white-hot core with a warm bloom, a little off level, edge to edge
    d.line([(-40 * S, 402 * S), ((W + 40) * S, 372 * S)], fill=(255, 246, 222, 255), width=5 * S)
    bloom = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(bloom)
    bd.line([(-40 * S, 402 * S), ((W + 40) * S, 372 * S)], fill=(238, 178, 90, 200), width=40 * S)
    o = Image.alpha_composite(bloom.filter(ImageFilter.GaussianBlur(26 * S)), o)
    return finish(rgb, im, down(o), seed=14)


def sp2_barb_wrist():
    """the barb of Ione's lance hooked over the attacker's wrist; spray off the shaft."""
    rgb = background(top=(4, 9, 12), bottom=(18, 36, 42), glows=[(1100, 120, 500, 0.20), (300, 600, 420, 0.14)])
    a = fig("R", face="hand")
    # the attacker's arm from the upper right, the hand open and splayed
    a.shape("sleeve", path((1340, -40), (1340, 300), ((1180, 360), (980, 400), (830, 420)), ((800, 360), (806, 300), (826, 250)),
                           ((960, 190), (1140, 90), (1260, -40))), (24, 30, 36))
    a.line(bez((826, 250), (806, 300), (800, 360), (830, 420), 10), 5, (60, 82, 100, 255), "det")
    a.shape("hand", path((830, 262), ((760, 250), (700, 252), (650, 262)),
                         ((600, 226), (540, 200), (500, 196)), ((490, 206), (520, 230), (600, 276)),      # index
                         ((560, 266), (480, 262), (446, 270)), ((444, 284), (520, 296), (600, 300)),      # middle
                         ((550, 312), (486, 330), (470, 342)), ((478, 356), (560, 340), (610, 326)),      # ring
                         ((580, 352), (544, 384), (546, 398)), ((560, 404), (620, 366), (650, 352)),      # little
                         ((690, 380), (720, 420), (760, 430)), ((800, 434), (830, 420), (836, 400))), SKIN_SORIN)
    a.taper(bez((660, 300), (700, 320), (740, 330), (790, 330), 8), 3, 1.5, (52, 40, 34, 220), "det")
    arm, _ = a.render({})
    b = fig("L", face="none")
    # the lance from the lower left; its head past the wrist, the barb hooked back over it
    b.stroke("lance", [(-80, 900), (700, 420)], 30, BODY)
    b.shape("lance", [(690, 410), (1010, 214), (1030, 244), (720, 446)], BODY)          # the head
    b.shape("lance", [(1006, 206), (1090, 170), (1036, 252)], BODY)                     # point
    b.shape("lance", path((900, 290), ((860, 240), (820, 200), (760, 186)), (770, 214), ((810, 230), (840, 268), (866, 318))), BODY)   # barb
    b.poly([(640, 440), (684, 412), (706, 446), (662, 474)], BRASS + (255,))
    b.line([(-80, 880), (700, 404)], 3, (60, 82, 100, 255), "det")
    lance, _ = b.render({})
    o, d = overlay()
    rnd = random.Random(8)
    for _ in range(90):                                         # spray off the shaft
        t = rnd.uniform(0.2, 0.9); x, y = -80 + 780 * t, 900 - 480 * t
        x += rnd.gauss(0, 60); y += rnd.gauss(-40, 50); r = rnd.uniform(2, 7)
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=(170, 210, 226, rnd.randint(90, 200)))
    rain(d, 80, 9, angle=-20, alpha=60)
    return finish(rgb, over(edge_fix(arm), edge_fix(lance)), down(o), seed=15)


def sp1_crane_close():
    """Crane close: the brim across the top, his jaw lit from below left, a gloved hand holding the ticket punch."""
    rgb = background(top=(6, 10, 12), bottom=(20, 30, 34), glows=[(140, 720, 520, 0.30)])
    b = fig("L", face="face")
    cx = 500
    b.shape("coat", path((60, 760), ((100, 650), (240, 610), (360, 596)), (640, 596), ((780, 610), (900, 650), (940, 760))), MB.GREY)
    b.shape("collar", mirror([(cx, 640), (cx - 20, 596), (cx - 120, 600), (cx - 70, 680)], cx), (224, 224, 218))
    face = b.skull(cx, -150, 760, 236, jaw=0.80, chin=0.30, cheek=0.96)
    b.shape("face", face, (118, 120, 120))
    b.shape("hat", [(cx - 270, -40), (cx + 270, -40), (cx + 262, 112), (cx - 262, 112)], (34, 37, 40))
    b.shape("hat", path((cx - 600, 168), ((cx - 330, 92), (cx + 330, 92), (cx + 600, 168)), ((cx + 420, 196), (cx - 420, 196), (cx - 600, 168))), (30, 33, 36))
    b.line([(cx - 262, 88), (cx + 262, 88)], 22, (52, 56, 60, 255), "det")
    for k in (-1, 1):
        b.eye((cx + k * 98, 262), 100, 34, (150, 160, 168), (44, 48, 52), lid=(10, 11, 13), open_=0.62, side=k, iris_r=15)
    # the brim shadow over the eyes, fading by the cheekbones
    sh = Image.new("L", (W * S, H * S), 0); sd = ImageDraw.Draw(sh)
    for i in range(80):
        t = i / 79; y = 170 + 230 * t
        sd.rectangle([0, y * S, W * S, (y + 4) * S], fill=212 if t < 0.55 else int(212 * (1 - (t - 0.55) / 0.45) ** 1.4))
    fm = Image.new("L", (W * S, H * S), 0); ImageDraw.Draw(fm).polygon([b.P(p) for p in face], fill=255)
    shade = Image.new("RGBA", (W * S, H * S), (18, 20, 24, 0)); shade.putalpha(Image.fromarray(np.minimum(np.array(sh), np.array(fm))))
    b.fx.alpha_composite(shade)
    for k in (-1, 1):
        b.dot((cx + k * 98 - 5, 258), 3.2, (230, 236, 240, 255))                       # the only light left in his eyes
    # the lit jaw: warm light from below left on the cheek and the jaw line
    lit = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(lit).ellipse([(cx - 330) * S, (420) * S, (cx + 60) * S, (720) * S], fill=150)
    lit = Image.fromarray(np.minimum(np.array(lit.filter(ImageFilter.GaussianBlur(50 * S))), np.array(fm)))
    warm = Image.new("RGBA", (W * S, H * S), WARM + (0,)); warm.putalpha(lit)
    b.fx.alpha_composite(warm)
    b.nose((cx, 410), 100, (176, 178, 176), (56, 58, 60))
    b.mouth((cx + 8, 492), 120, 6, (46, 46, 48), lip=(170, 168, 162), th=6, skew=6)
    b.taper(bez((cx - 150, 400), (cx - 140, 450), (cx - 120, 500), (cx - 90, 540), 10), 5, 2, (80, 82, 84, 200))
    head, _ = b.render({})
    # the gloved hand in front, right, with the punch: separate cut-out so it keeps its own rims
    g = fig("L", face="glove")
    gx = 1000
    g.shape("sleeve", path((gx - 150, 760), ((gx - 150, 650), (gx - 120, 600), (gx - 90, 590)), (gx + 140, 590), ((gx + 170, 640), (gx + 180, 700), (gx + 190, 760))), MB.GREY)
    g.shape("punch", path((gx - 40, 470), ((gx - 50, 380), (gx - 40, 300), (gx - 20, 230)), (gx, 230), ((gx - 14, 300), (gx - 20, 380), (gx - 10, 470))), (70, 76, 82))
    g.shape("punch", path((gx + 60, 470), ((gx + 80, 380), (gx + 64, 300), (gx + 36, 230)), (gx + 16, 230), ((gx + 40, 300), (gx + 48, 380), (gx + 32, 470))), (70, 76, 82))
    g.shape("punch", [(gx - 44, 170), (gx + 58, 170), (gx + 50, 240), (gx - 36, 240)], (70, 76, 82))      # the jaw
    g.shape("ticket", [(gx - 150, 186), (gx + 4, 176), (gx + 8, 222), (gx - 146, 232)], (214, 206, 186))  # the ticket in the jaw
    g.shape("glove", path((gx - 110, 600), ((gx - 130, 540), (gx - 120, 470), (gx - 80, 440)), (gx + 60, 440), ((gx + 100, 480), (gx + 110, 560), (gx + 100, 600))), GREY_GLOVE)
    for i in range(4):                                          # fingers curled round the handles
        y = 466 + i * 36
        g.shape("glove", capsule((gx + 10 + i * 4, y), (1, 0), 92 - i * 6, 18), GREY_GLOVE)
        if i:
            g.taper(bez((gx - 90, y - 18), (gx - 20, y - 22), (gx + 50, y - 22), (gx + 116 - i * 4, y - 16), 12), 4, 2, (56, 62, 66, 255), "det")
    g.taper(bez((gx - 70, 448), (gx - 40, 420), (gx - 10, 410), (gx + 20, 414), 10), 6, 3, (60, 66, 70, 255), "det")  # thumb
    g.line([(gx - 108, 596), (gx + 142, 596)], 8, (210, 210, 204, 255), "det")                                  # cuff
    g.dot((gx - 70, 204), 9, (20, 22, 26, 255))                                                                     # the hole
    for y in (192, 214):
        g.line([(gx - 136, y + 2), (gx - 92, y)], 3, (120, 110, 96, 255), "fx")
    hand, _ = g.render({})
    return finish(rgb, over(edge_fix(head), edge_fix(hand)), None, seed=16)


# ====================================================================== Night 1 inserts (item 4)
def _palm(b, cx, cy, sc=1.0, col=SKIN_SORIN):
    """an open palm seen from above, fingers to the top; returns nothing (draws into region 'skin')."""
    P = lambda x, y: (cx + x * sc, cy + y * sc)
    b.shape("skin", path(P(-200, 420), (P(-210, 250), P(-190, 120), P(-170, 40)), (P(-120, -40), P(120, -40), P(170, 40)),
                         (P(200, 120), P(210, 250), P(190, 420))), col)
    for i, (dx, L) in enumerate(((-128, 190), (-44, 236), (42, 226), (124, 170))):
        top = P(dx, -40 - L); bot = P(dx, -20)
        b.shape("skin", capsule(((top[0] + bot[0]) / 2, (top[1] + bot[1]) / 2), (0, 1), (bot[1] - top[1]) / 2, 40 * sc), col)
        for t in (0.35, 0.65):
            y = top[1] + (bot[1] - top[1]) * t
            b.taper([(top[0] - 26 * sc, y), (top[0], y + 4 * sc), (top[0] + 26 * sc, y)], 3, 2, (52, 40, 34, 200), "det")
    b.shape("skin", capsule(P(-250, 120), (0.6, -0.8), 110 * sc, 44 * sc), col)            # thumb
    for (a, c1, c2, e) in (((-170, 60), (-60, 120), (60, 90), (170, 40)), ((-150, 200), (-40, 160), (40, 200), (120, 150))):
        b.taper(bez(P(*a), P(*c1), P(*c2), P(*e), 12), 4, 2, (52, 40, 34, 200), "det")


def coin_palm():
    rgb = background(glows=[(300, 140, 560, 0.26)])
    b = fig("L", face="skin")
    b.shape("sleeve", path((360, 760), ((380, 700), (420, 660), (460, 650)), (820, 650), ((860, 660), (900, 700), (920, 760))), BODY)
    _palm(b, 640, 250, 1.0)
    b.ellipse("coin", (650, 300), 92, 88, BRASS)
    b.ellipse("coin_in", (650, 300), 74, 70, (176, 136, 66))
    # the mark on the coin: a wave over three lines
    b.taper(bez((598, 300), (620, 270), (650, 330), (702, 292), 14), 7, 7, (120, 88, 40, 255))
    for y in (322, 338):
        b.line([(612, y), (688, y)], 4, (120, 88, 40, 255), "fx")
    b.dot((618, 262), 6, (255, 236, 180, 220))
    im, _ = b.render({})
    return finish(rgb, im, None, seed=21)


def watch_stopped():
    rgb = background(top=(5, 9, 11), bottom=(16, 26, 30), glows=[(420, 180, 600, 0.24)])
    b = fig("L", face="dial")
    cx, cy = 640, 380
    b.stroke("chain", [(640, 60), (700, -40)], 18, BRASS)
    b.ellipse("bow", (640, 90), 46, 40, BRASS); b.ellipse("bow_in", (640, 90), 28, 24, (10, 14, 18))
    b.shape("crown", [(612, 104), (668, 104), (664, 140), (616, 140)], BRASS)
    b.ellipse("case", (cx, cy), 250, 250, BRASS)
    b.ellipse("dial", (cx, cy), 214, 214, (206, 196, 172))
    for i in range(60):
        a = math.radians(i * 6); r0 = 190 if i % 5 else 168
        b.line([(cx + math.sin(a) * r0, cy - math.cos(a) * r0), (cx + math.sin(a) * 200, cy - math.cos(a) * 200)], 4 if i % 5 == 0 else 2, (36, 32, 30, 255), "fx")
    # stopped at eleven past three (Pell's watch, ch1)
    for ang, L, w in ((math.radians((3 + 11 / 60) * 30), 110, 12), (math.radians(11 * 6), 168, 7)):
        tip = (cx + math.sin(ang) * L, cy - math.cos(ang) * L)
        b.taper([(cx - math.sin(ang) * 20, cy + math.cos(ang) * 20), (cx, cy), tip], w, 2, (24, 22, 24, 255))
    b.dot((cx, cy), 12, (24, 22, 24, 255))
    # water inside the glass: a line of beads along the lower edge, a crack
    rnd = random.Random(4)
    for i in range(40):
        a = math.radians(120 + i * 3); r = 196 + rnd.uniform(-6, 6)
        b.dot((cx + math.sin(a) * r * 0.98, cy - math.cos(a) * r), rnd.uniform(4, 9), (120, 160, 170, 150))
    b.taper([(cx - 150, cy - 120), (cx - 60, cy - 40), (cx - 30, cy + 10), (cx + 40, cy + 30)], 3, 1, (250, 250, 240, 200))
    b.taper(bez((cx - 180, cy - 90), (cx - 130, cy - 170), (cx - 60, cy - 200), (cx + 10, cy - 206), 14), 10, 2, (255, 255, 250, 120))
    im, _ = b.render({})
    return finish(rgb, im, None, seed=22)


def bell_rope():
    rgb = background(top=(5, 9, 12), bottom=(14, 26, 30), glows=[(860, 120, 520, 0.24)])
    b = fig("L", face="hands")
    # the bell at the top edge, the rope down through the frame, a hand pulling it
    b.shape("bell", path((470, -40), ((480, 60), (440, 120), (380, 160)), (900, 160), ((840, 120), (800, 60), (810, -40))), BRASS)
    b.shape("bell", [(360, 150), (920, 150), (930, 184), (350, 184)], BRASS)
    b.ellipse("clapper", (640, 200), 34, 30, (40, 44, 48))
    b.stroke("rope", [(640, 200), (650, 420), (628, 780)], 34, (120, 96, 60))
    for y in range(220, 760, 22):
        x = 640 + (y - 200) * 0.02 if y < 420 else 650 - (y - 420) * 0.06
        b.line([(x - 16, y), (x + 16, y + 12)], 3, (70, 54, 34, 255), "det")
    for i in range(4):
        y = 400 + i * 40
        b.shape("hands", capsule((660, y), (1, 0), 62, 22), SKIN_SORIN)
    b.shape("hands", path((700, 380), ((780, 390), (820, 470), (800, 560)), ((790, 620), (800, 700), (820, 760)), (980, 760), ((940, 660), (900, 520), (860, 440)), ((820, 380), (760, 360), (700, 380))), SKIN_SORIN)
    b.shape("sleeve", path((800, 600), ((860, 580), (940, 580), (980, 600)), (1060, 760), (820, 760)), BODY)
    b.taper(bez((600, 396), (630, 372), (670, 372), (700, 384), 10), 8, 3, (52, 40, 34, 255), "det")
    for i in range(1, 4):
        y = 400 + i * 40 - 20
        b.taper([(604, y), (660, y - 3), (716, y)], 3, 2, (52, 40, 34, 220), "det")
    im, _ = b.render({})
    o, d = overlay(); rain(d, 120, 6, alpha=50)
    return finish(rgb, im, down(o), seed=23)


def cuff_marks():
    rgb = background(glows=[(1000, 160, 520, 0.22)])
    b = fig("R", face="skin")
    arm = path((1340, 640), ((1100, 600), (860, 540), (620, 500)), ((520, 486), (420, 470), (330, 470)),
               ((250, 450), (150, 440), (90, 456)), ((50, 470), (56, 500), (96, 508)), ((170, 520), (250, 530), (320, 556)),
               ((420, 600), (560, 640), (700, 660)), ((900, 690), (1100, 740), (1340, 780)))
    b.shape("skin", arm, (70, 72, 84))
    b.shape("cuff", path((760, 470), ((800, 520), (820, 600), (800, 700)), ((900, 720), (1000, 740), (1060, 740)), ((1090, 640), (1070, 540), (1020, 470))), (30, 38, 48))
    b.shape("sleeve", path((1000, 440), ((1060, 520), (1080, 640), (1050, 760)), (1340, 760), (1340, 400)), BODY)
    for x in (840, 900, 960):
        b.line(bez((x, 486), (x + 20, 560), (x + 24, 640), (x + 10, 720), 10), 2, (60, 82, 100, 255), "det")
    b.dot((1036, 600), 9, BRASS + (255,), layer="det")
    for (x, y) in (((560, 548), (610, 540))):
        pass
    for (x, y) in ((560, 548), (612, 540)):                 # two old marks, healed pale
        b.dot((x, y), 8, (150, 150, 160, 255)); b.dot((x, y), 4, (90, 70, 80, 255))
    b.taper(bez((420, 570), (500, 560), (600, 556), (720, 566), 10), 2, 1.5, (90, 120, 140, 160), "det")
    im, _ = b.render({})
    return finish(rgb, im, None, seed=24)


def punch():
    rgb = background(top=(5, 9, 12), bottom=(18, 28, 32), glows=[(320, 160, 560, 0.26)])
    g = fig("L", face="glove"); gx = 640
    sc = 1.45
    T = lambda x, y: (gx + (x - gx) * sc, 120 + (y - 140) * sc)
    g.shape("punch", [T(gx - 50, 140), T(gx + 64, 140), T(gx + 56, 240), T(gx - 42, 240)], (70, 76, 82))
    g.shape("punch", path(T(gx - 40, 470), (T(gx - 50, 380), T(gx - 40, 300), T(gx - 20, 230)), T(gx, 230), (T(gx - 14, 300), T(gx - 20, 380), T(gx - 10, 470))), (70, 76, 82))
    g.shape("punch", path(T(gx + 60, 470), (T(gx + 80, 380), T(gx + 64, 300), T(gx + 36, 230)), T(gx + 16, 230), (T(gx + 40, 300), T(gx + 48, 380), T(gx + 32, 470))), (70, 76, 82))
    g.shape("ticket", [T(gx - 260, 170), T(gx + 4, 156), T(gx + 8, 214), T(gx - 254, 228)], (214, 206, 186))
    g.shape("glove", path(T(gx - 110, 600), (T(gx - 130, 540), T(gx - 120, 470), T(gx - 80, 440)), T(gx + 60, 440), (T(gx + 100, 480), T(gx + 110, 560), T(gx + 100, 600))), GREY_GLOVE)
    for i in range(3):
        y = 466 + i * 36
        g.shape("glove", capsule(T(gx + 10 + i * 4, y), (1, 0), (92 - i * 6) * sc, 18 * sc), GREY_GLOVE)
    g.dot(T(gx - 60, 190), 12, (20, 22, 26, 255))
    for y in (176, 200):
        g.line([T(gx - 236, y + 4), T(gx - 110, y)], 4, (120, 110, 96, 255), "fx")
    g.line([T(gx - 230, 214), T(gx - 180, 213)], 4, (150, 50, 40, 255), "fx")
    im, _ = g.render({})
    return finish(rgb, im, None, seed=25)


def lance_barb():
    rgb = background(top=(4, 9, 12), bottom=(18, 36, 42), glows=[(900, 200, 520, 0.22)])
    b = fig("L", face="none")
    b.stroke("lance", [(-80, 860), (640, 380)], 40, BODY)
    b.shape("lance", [(630, 360), (1040, 120), (1070, 166), (666, 420)], BODY)
    b.shape("lance", [(1032, 106), (1160, 50), (1080, 180)], BODY)
    b.shape("lance", path((860, 230), ((820, 180), (770, 140), (700, 126)), (712, 160), ((760, 176), (800, 214), (830, 270))), BODY)
    b.shape("collar", [(560, 400), (626, 356), (660, 410), (594, 454)], BRASS)
    for t in (0.3, 0.6):
        x0, y0 = 560 + 66 * t, 400 - 44 * t
        b.line([(x0, y0), (x0 + 34, y0 + 54)], 3, (120, 90, 40, 255), "det")
    b.line([(-80, 836), (640, 356)], 4, (60, 82, 100, 255), "det")
    b.line([(660, 372), (1050, 140)], 3, (60, 82, 100, 255), "det")
    im, _ = b.render({})
    o, d = overlay(); rain(d, 160, 11, alpha=70)
    for i in range(14):                                          # drops running off the barb
        y = 150 + i * 26; d.ellipse([(708 - 4) * S, y * S, (708 + 4) * S, (y + 10) * S], fill=(170, 210, 226, 200 - i * 12))
    return finish(rgb, im, down(o), seed=26)


def noodle_bowl():
    rgb = background(top=(8, 10, 12), bottom=(22, 26, 28), glows=[(640, 300, 600, 0.30)])
    b = fig("L", face="none")
    b.shape("table", [(-40, 560), (1320, 540), (1320, 760), (-40, 760)], (48, 36, 26))
    b.shape("bowl", path((300, 330), ((320, 520), (460, 620), (640, 620)), ((820, 620), (960, 520), (980, 330))), (60, 92, 104))
    b.shape("bowl", [(560, 610), (720, 610), (740, 660), (540, 660)], (60, 92, 104))
    b.ellipse("broth", (640, 330), 340, 70, (150, 104, 52))
    b.line(bez((310, 360), (420, 400), (860, 400), (970, 360), 18), 6, (200, 206, 196, 255), "det")
    rnd = random.Random(5)
    for i in range(22):
        x0 = rnd.uniform(380, 860); y0 = rnd.uniform(296, 360)
        b.taper(bez((x0, y0), (x0 + 40, y0 - 20), (x0 + 80, y0 + 20), (x0 + 130, y0 - 6), 12), 7, 6, (236, 214, 150, 255))
    b.dot((520, 318), 26, (240, 236, 220, 255), ry=16); b.dot((520, 318), 12, (230, 170, 40, 255), ry=8)
    for x in (720, 760):
        b.dot((x, 300), 16, (70, 120, 60, 255), ry=6)
    b.stroke("sticks", [(760, 330), (1200, 60)], 14, (150, 110, 60))
    b.stroke("sticks", [(800, 340), (1250, 100)], 14, (150, 110, 60))
    im, _ = b.render({})
    o, d = overlay()
    for k in range(5):
        x = 480 + k * 70
        d.line([((x + math.sin(t / 3) * 20) * S, (260 - t * 12) * S) for t in range(20)], fill=(220, 226, 230, 50), width=10 * S)
    return finish(rgb, im, down(o.filter(ImageFilter.GaussianBlur(6 * S))), seed=27)


def gazette():
    rgb = background(top=(6, 10, 12), bottom=(14, 22, 24), glows=[(980, 140, 700, 0.30)])
    pg = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
    corners = [(180, 34), (1110, 40), (1100, 704), (170, 698)]
    d.polygon([(x * S, y * S) for x, y in corners], fill=(150, 140, 118, 255))
    def P(u, v):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = corners
        top = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); bot = (x3 + (x2 - x3) * u, y3 + (y2 - y3) * u)
        return (top[0] + (bot[0] - top[0]) * v) * S, (top[1] + (bot[1] - top[1]) * v) * S
    fdir = os.path.join(ROOT, "game", "fonts")
    serif = sorted(f for f in os.listdir(fdir) if f.lower().endswith((".ttf", ".otf")) and "cormorant" in f.lower())
    F = lambda px: ImageFont.truetype(os.path.join(fdir, serif[0]), px * S) if serif else ImageFont.load_default()
    ink = (24, 22, 24, 240)
    d.text(P(0.30, 0.03), "THE GAZETTE", font=F(66), fill=ink)
    d.line([P(0.03, 0.145), P(0.97, 0.145)], fill=ink, width=3 * S)
    d.text(P(0.05, 0.158), "ONE PENNY  ·  TIDE TABLES WITHIN  ·  SPRING EDITION", font=F(22), fill=ink)
    d.line([P(0.03, 0.205), P(0.97, 0.205)], fill=ink, width=2 * S)
    d.text(P(0.05, 0.22), "HARBOURMASTER PELL CUTS THE RIBBON", font=F(40), fill=ink)
    d.text(P(0.05, 0.32), "Mr Augustin Pell opens the new works, and is wished many happy returns", font=F(26), fill=(24, 22, 24, 200))
    rnd = random.Random(9)
    for col in range(3):
        u0 = 0.05 + col * 0.31
        for i in range(16):
            v = 0.40 + i * 0.034
            u1 = u0 + 0.27 * (rnd.uniform(0.55, 1.0) if i % 6 == 5 else 1.0)
            d.line([P(u0, v), P(u1, v)], fill=(60, 56, 54, 170), width=5 * S)
        if col < 2:
            d.line([P(u0 + 0.29, 0.39), P(u0 + 0.29, 0.95)], fill=(60, 56, 54, 140), width=2 * S)
    pg = down(pg)
    a = np.asarray(pg).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    lit = 1.05 - 0.5 * np.clip(np.sqrt((xx - 980) ** 2 + (yy - 120) ** 2) / 1200, 0, 1)
    a[..., :3] *= lit[..., None]
    pg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    return finish(rgb, pg, None, seed=28)


INSERTS = {"bite": bite, "loaf": loaf, "tiller": tiller, "almanac_page": almanac_page,
           "sp2_eyes_streak": sp2_eyes_streak, "sp2_barb_wrist": sp2_barb_wrist, "sp1_crane_close": sp1_crane_close,
           "coin_palm": coin_palm, "watch_stopped": watch_stopped, "bell_rope": bell_rope, "cuff_marks": cuff_marks,
           "punch": punch, "lance_barb": lance_barb, "noodle_bowl": noodle_bowl, "gazette": gazette}


def sheet(names, out="sheet3_inserts.jpg"):
    tiles = []
    for n in names:
        im = Image.open(os.path.join(OUT, n + ".jpg")).convert("RGB").resize((640, 360), Image.LANCZOS)
        ImageDraw.Draw(im).text((8, 8), n, fill=(255, 255, 255))
        tiles.append(im)
    cols = 3; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 640, rows * 360))
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * 640, (i // cols) * 360))
    sh.save(os.path.join(ROOT, "art_src", out), quality=86)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = sys.argv[1:] or list(INSERTS)
    subj = json.load(open(SUBJ)) if os.path.exists(SUBJ) else {}
    for n in names:
        im, box = INSERTS[n]()
        p = os.path.join(OUT, n + ".jpg"); im.save(p, quality=88)
        subj[n] = box
        print(n, im.size, os.path.getsize(p) // 1024, "KB", "subject box", box)
    json.dump(subj, open(SUBJ, "w"), indent=1)
    sheet([n for n in INSERTS if os.path.exists(os.path.join(OUT, n + ".jpg"))])
