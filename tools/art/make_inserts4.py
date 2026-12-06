"""THE DROWNED HOUR · Night 3 and bite inserts (round 4, SIDE A, spec iter_04 Package 5 item 4).

Own procedural drawing in the "lamplit paper-cut" kit, on the round-3 machinery of tools/art/make_inserts.py
(Bezier cut-outs from make_bust.py, warm rim on the lamp side, painted night background, vignette, grain).
No source images, no AI, nothing traced. ione_kneel re-uses the game's own ione bust (own work).
1280x720 opaque JPG q88, <= 300 KB, subject >= 40 % of the frame height (box -> art_src/inserts_subject.json).

  python3 tools/art/make_inserts4.py                 # all seven -> game/images/inserts/*.jpg + art_src/sheet4_inserts.jpg
  python3 tools/art/make_inserts4.py rsvp_card
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_inserts as MI                                    # noqa: E402  (sets the 1280x720 canvas, no bust fade)

MB = MI.MB
W, H, S = MI.W, MI.H, MI.S
ROOT, OUT, SUBJ = MI.ROOT, MI.OUT, MI.SUBJ
bez, path, mirror = MB.bez, MB.path, MB.mirror
background, finish, overlay, down, capsule, fig = MI.background, MI.finish, MI.overlay, MI.down, MI.capsule, MI.fig
BODY, DETAIL, WARM, BRASS, INK = MB.BODY, MB.DETAIL, MB.WARM, MB.BRASS, MB.INK
SKIN_IONE, SKIN_SORIN = MI.SKIN_IONE, MI.SKIN_SORIN
VIOLET = (138, 92, 186)
FDIR = os.path.join(ROOT, "game", "fonts")


def font(px, style="Italic"):
    return ImageFont.truetype(os.path.join(FDIR, f"CormorantGaramond-{style}.ttf"), int(px))


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def alpha_box(*ims):
    m = np.zeros((H, W), bool)
    for im in ims:
        m |= np.asarray(im.getchannel("A")) > 128
    ys, xs = np.nonzero(m)
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


def finish_box(rgb, subject, over=None, seed=7):
    """like MI.finish, but the subject is already a flat RGBA layer (its own alpha gives the box)."""
    box = alpha_box(subject)
    bg = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    bg.alpha_composite(subject)
    im, _ = finish(np.asarray(bg.convert("RGB")).astype(np.float32), None, over, seed)
    return im, box


def lit(img, cx, cy, reach, lo=0.45, hi=1.08):
    """darken an RGBA layer away from a lamp at (cx, cy)."""
    a = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    k = hi - (hi - lo) * np.clip(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / reach, 0, 1)
    a[..., :3] *= k[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


# ====================================================================== 1. Ione low in the booth
def ione_kneel():
    """Ione crouched below the counter: only her eyes and brow clear it, level with Sorin's wrist lying there."""
    rgb = background(top=(4, 9, 12), bottom=(16, 30, 36), glows=[(980, 120, 560, 0.30)])
    sub = layer()
    bust = Image.open(os.path.join(ROOT, "game", "images", "bust", "ione.png")).convert("RGBA")
    crown, chin, cx = [int(v) for v in bust.info.get("dh_head", "112,448,392").split(",")]
    k = 1.18
    bust = bust.resize((int(800 * k), int(900 * k)), Image.LANCZOS)
    eye_y = crown + 0.50 * (chin - crown)                       # eye line of the bust kit
    TOP = 452                                                   # counter top (front edge)
    ox, oy = int(470 - cx * k), int(TOP - 14 - eye_y * k)       # eyes just over the counter edge
    x0b = int((cx - 250) * k); bust = bust.crop((x0b, 0, int((cx + 190) * k), bust.height)); ox += x0b   # head only, no prop
    sub.alpha_composite(bust.crop((max(0, -ox), max(0, -oy), bust.width, bust.height)), (max(0, ox), max(0, oy)))
    b = fig("L", face="skin")
    # the counter: a thin lit top seen nearly edge-on, a dark planked front to the bottom of the frame
    b.shape("counter", [(-20, TOP - 8), (W + 20, TOP - 20), (W + 20, TOP + 22), (-20, TOP + 30)], (92, 66, 44))
    b.shape("front", [(-20, TOP + 26), (W + 20, TOP + 18), (W + 20, H + 20), (-20, H + 20)], (34, 28, 26))
    for i, x in enumerate(range(-40, W + 60, 170)):
        b.line([(x + 6, TOP + 30), (x - 10, H + 10)], 3, (18, 14, 14, 255), "det")
    b.line([(-20, TOP + 120), (W + 20, TOP + 112)], 4, (22, 18, 16, 255), "det")
    b.line([(-20, TOP - 7), (W + 20, TOP - 19)], 3, (220, 170, 100, 230), "det")          # lamp on the counter's edge
    # Sorin's forearm lying along the counter from the right, wrist turned up, the hand's fingers hanging over the edge
    arm = path((W + 30, TOP - 112), ((1100, TOP - 112), (900, TOP - 90), (760, TOP - 70)),
               ((700, TOP - 62), (650, TOP - 64), (606, TOP - 56)),                      # wrist -> heel of the hand
               ((572, TOP - 50), (548, TOP - 34), (542, TOP - 8)),                       # palm over the edge
               ((538, TOP + 20), (546, TOP + 46), (560, TOP + 54)),                      # fingertips hanging down
               ((574, TOP + 58), (584, TOP + 40), (586, TOP + 14)),
               ((588, TOP), (600, TOP - 8), (640, TOP - 10)),
               ((800, TOP - 14), (1000, TOP - 18), (W + 30, TOP - 20)))
    b.shape("skin", arm, SKIN_SORIN)
    b.shape("sleeve", path((W + 30, TOP - 128), ((1120, TOP - 132), (1050, TOP - 124), (1020, TOP - 112)),
                           ((1004, TOP - 70), (1004, TOP - 40), (1012, TOP - 16)), (W + 30, TOP - 18)), BODY)
    b.line(bez((1020, TOP - 112), (1006, TOP - 76), (1006, TOP - 44), (1012, TOP - 18), 10), 4, (40, 58, 74, 255), "det")
    for j, (y0f, x0f) in enumerate(((TOP - 22, 552), (TOP - 4, 548), (TOP + 16, 552))):                   # finger creases
        b.taper(bez((x0f, y0f), (x0f + 10, y0f + 2), (x0f + 22, y0f + 2), (x0f + 30, y0f), 6), 2.5, 1.2, (52, 40, 34, 200), "det")
    for j, y in enumerate((TOP - 56, TOP - 44, TOP - 32)):                                                  # tendons, veins
        b.taper(bez((640, y), (700, y - 4), (780, y - 8 - j * 2), (880, y - 14 - j * 3), 10), 2.2, 1.2, (70, 100, 120, 170), "det")
    im, _ = b.render({})
    sub.alpha_composite(im)
    return finish_box(rgb, sub, None, seed=41)


# ====================================================================== 2. harbour chart with four pins
def map_pins():
    rgb = background(top=(6, 9, 11), bottom=(14, 22, 24), glows=[(300, 120, 700, 0.30)])
    pg = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
    corners = [(96, 46), (1190, 30), (1206, 690), (80, 704)]
    d.polygon([(x * S, y * S) for x, y in corners], fill=(158, 146, 116, 255))

    def P(u, v):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = corners
        t = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); b_ = (x3 + (x2 - x3) * u, y3 + (y2 - y3) * u)
        return (t[0] + (b_[0] - t[0]) * v) * S, (t[1] + (b_[1] - t[1]) * v) * S
    ink = (40, 34, 30, 235); thin = (60, 52, 44, 170)
    # the shore: land at the top, the basin below; a quay line with nine piers stepping out into the water
    shore = [P(u / 40, 0.30 + 0.05 * math.sin(u / 40 * 7.0) + 0.04 * (u / 40)) for u in range(41)]
    d.polygon(shore + [P(1, 0), P(0, 0)], fill=(176, 162, 128, 255))
    d.polygon(shore + [P(1, 1), P(0, 1)], fill=(132, 142, 136, 255))
    d.line(shore, fill=ink, width=3 * S)
    for i in range(1, 6):                                          # depth contours under the basin
        d.line([(x, y + i * 46 * S) for x, y in shore], fill=(80, 96, 100, 110), width=int(1.5 * S))
    rnd = random.Random(4)
    for _ in range(70):                                            # soundings
        u, v = rnd.uniform(0.04, 0.96), rnd.uniform(0.50, 0.95)
        d.text(P(u, v), str(rnd.randint(2, 19)), font=font(15 * S, "Regular"), fill=(70, 70, 66, 150))
    piers = {}
    for n in range(1, 10):
        u = 0.07 + (n - 1) * 0.105
        v0 = 0.30 + 0.05 * math.sin(u * 7.0) + 0.04 * u
        L = 0.17 + 0.03 * (n % 3)
        q = [P(u - 0.017, v0 - 0.01), P(u + 0.017, v0 - 0.01), P(u + 0.017, v0 + L), P(u - 0.017, v0 + L)]
        d.polygon(q, fill=(132, 118, 92, 255), outline=ink)
        piers[n] = (u, v0 + L)
        lab = font((46 if n == 9 else 24) * S, "SemiBold")
        d.text(P(u - (0.012 if n == 9 else 0.007), v0 + L + 0.015), str(n), font=lab, fill=ink)
    # pier 9 ringed in red ink
    u9, v9 = piers[9]
    cx, cy = P(u9, v9 + 0.05); r = 46 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 40, 34, 230), width=4 * S)
    # title cartouche and a compass rose on the land
    d.text(P(0.05, 0.03), "CHART OF THE INNER HARBOUR", font=font(40 * S, "Bold"), fill=ink)
    d.text(P(0.05, 0.10), "soundings in fathoms at low water", font=font(24 * S), fill=thin)
    rx, ry = P(0.86, 0.13)
    for a in range(16):
        L = (60 if a % 4 == 0 else 34 if a % 2 == 0 else 22) * S; t = a * math.pi / 8
        d.line([(rx, ry), (rx + math.sin(t) * L, ry - math.cos(t) * L)], fill=ink, width=(3 if a % 4 == 0 else 2) * S)
    d.text((rx - 8 * S, ry - 92 * S), "N", font=font(26 * S, "Bold"), fill=ink)
    pg = down(pg)
    pg = lit(pg, 300, 120, 1300)
    # four brass pins in a line across the basin, the fourth driven into pier 9; a thread between them
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d2 = ImageDraw.Draw(o)
    end = (P(u9, v9 - 0.06)[0] / S, P(u9, v9 - 0.06)[1] / S)
    start = (330, 600)
    pins = [(start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t) for t in (0, 1 / 3, 2 / 3, 1)]
    d2.line([(x * S, y * S) for x, y in pins], fill=(150, 40, 34, 220), width=3 * S)
    for (x, y) in pins:
        d2.ellipse([(x + 4) * S, (y + 8) * S, (x + 30) * S, (y + 18) * S], fill=(0, 0, 0, 110))       # shadow
        d2.line([(x * S, y * S), ((x + 10) * S, (y + 14) * S)], fill=(170, 170, 160, 255), width=3 * S)  # needle
        r = 13 * S
        d2.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=BRASS + (255,), outline=(70, 50, 20, 255), width=2 * S)
        d2.ellipse([(x - 6) * S, (y - 7) * S, (x - 1) * S, (y - 2) * S], fill=(255, 236, 190, 230))
    o = down(o)
    return finish_box(rgb, pg, o, seed=42)


# ====================================================================== 3. RSVP card
def rsvp_card():
    rgb = background(top=(8, 8, 12), bottom=(20, 18, 24), glows=[(1000, 140, 700, 0.30)])
    cw, ch = 720, 430
    card = Image.new("RGBA", (cw * S, ch * S), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, cw * S - 1, ch * S - 1], 10 * S, fill=VIOLET + (255,))
    d.rounded_rectangle([12 * S, 12 * S, (cw - 12) * S, (ch - 12) * S], 6 * S, fill=(214, 204, 186, 255))
    d.rectangle([26 * S, 26 * S, (cw - 26) * S, (ch - 26) * S], outline=VIOLET + (200,), width=2 * S)
    ink = (34, 26, 40, 255)
    def ctext(y, s, f, fill=ink):
        w = d.textlength(s, font=f); d.text(((cw * S - w) / 2, y * S), s, font=f, fill=fill)
    ctext(48, "The Exchange", font(30 * S, "SemiBold"), (90, 60, 120, 255))
    ctext(86, "requests the pleasure at the Gala of the Hour", font(26 * S))
    d.line([(200 * S, 136 * S), ((cw - 200) * S, 136 * S)], fill=VIOLET + (220,), width=2 * S)
    ctext(162, "RSVP, signature in ink, please", font(50 * S, "SemiBold"))
    ctext(236, "midnight  ·  the Hall of the Exchange", font(24 * S))
    for y in (330,):
        d.line([(120 * S, y * S), ((cw - 120) * S, y * S)], fill=(80, 70, 90, 220), width=2 * S)
    d.text((120 * S, 340 * S), "signed", font=font(22 * S), fill=(80, 70, 90, 255))
    card = card.resize((cw, ch), Image.LANCZOS).rotate(4, expand=True, resample=Image.BICUBIC)
    sub = layer()
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.putalpha(card.getchannel("A").point(lambda v: v * 0.55))
    sub.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (196, 150))
    sub.alpha_composite(card, (170, 130))
    # the pen: a black barrel with a brass band, laid across the lower right corner, nib toward the signature line
    b = fig("R", face="none")
    b.shape("pen", capsule((870, 560), (math.cos(-0.42), math.sin(-0.42)), 250, 17), (24, 26, 30))
    b.shape("band", capsule((800, 590), (math.cos(-0.42), math.sin(-0.42)), 14, 18), BRASS)
    nib = (640, 660)
    b.shape("nib", [(nib[0], nib[1]), (668, 628), (690, 650)], (196, 168, 100))
    b.line([(nib[0], nib[1]), (676, 642)], 1.5, (60, 40, 20, 255), "det")
    b.line([(880, 548), (1080, 462)], 3, (120, 120, 130, 200), "det")
    im, _ = b.render({})
    sub.alpha_composite(im)
    sub = lit(sub, 1000, 140, 1400, lo=0.62)
    return finish_box(rgb, sub, None, seed=43)


# ====================================================================== 4. the bell falls
def bell_falling():
    """the bell seen from below, tipped and mid-fall: mouth and clapper toward the viewer, speed lines behind."""
    rgb = background(top=(20, 34, 44), bottom=(6, 10, 14), glows=[(640, 40, 700, 0.18)])
    o, d = overlay()
    # belfry timbers (dark, cut by the bell's fall), dusk sky between them
    for (x0, y0, x1, y1, w) in ((-40, 120, 1320, 70, 46), (-40, 560, 1320, 620, 56), (200, -40, 120, 760, 40), (1080, -40, 1180, 760, 40)):
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=(10, 14, 16, 255), width=w * S)
    rnd = random.Random(6)
    for _ in range(46):                                            # speed lines: the bell came from above
        x = rnd.uniform(300, 980); y0 = rnd.uniform(-40, 140); L = rnd.uniform(120, 300)
        d.line([(x * S, y0 * S), ((x - 0.18 * L) * S, (y0 + L) * S)], fill=(200, 220, 228, rnd.randint(50, 120)), width=int(rnd.uniform(2, 5) * S))
    back = down(o.filter(ImageFilter.GaussianBlur(1.5 * S)))
    b = fig("L", face="none")
    cx, cy, ang = 650, 330, math.radians(-16)
    def R(x, y):
        return (cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang))
    # profile of the bell: crown (top), waist, flared lip; drawn in bell coords (y down), then tipped
    half = path((0, -250), ((60, -250), (110, -236), (124, -190)), ((140, -110), (150, -20), (176, 60)),
                ((196, 120), (232, 150), (250, 176)), (0, 176))
    body = [R(*p) for p in mirror(half, 0)]
    b.shape("bronze", body, (112, 80, 44))
    b.shape("crown", [R(x, y) for x, y in capsule((0, -262), (1, 0), 40, 22)], (92, 66, 36))
    # the mouth seen from below: a dark ellipse, the lip ring lit, the clapper swinging inside
    mouth = [R(250 * math.cos(t), 176 + 64 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 64)]
    b.shape("mouth", mouth, (14, 10, 8))
    inner = [R(206 * math.cos(t), 182 + 46 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 64)]
    b.shape("throat", inner, (6, 4, 4))
    b.line([R(250 * math.cos(t), 176 + 64 * math.sin(t)) for t in np.linspace(math.pi * 0.95, math.pi * 2.05, 40)], 6, (230, 180, 110, 255), "det")
    b.shape("clapper", [R(x, y) for x, y in capsule((34, 150), (0.25, 0.97), 70, 14)], (40, 34, 30))
    b.ellipse("clapper", R(52, 222), 30, 30, (60, 50, 42))
    for k, y in enumerate((-180, -120, 96, 130)):                  # cast bands round the body
        w = 128 + (y + 250) * 0.31 if y < 0 else 186 + (y - 60) * 0.55
        b.line([R(-w, y), R(0, y + 10), R(w, y)], 4, (60, 42, 24, 255), "det")
    b.line([R(-120, -60), R(-108, 60)], 6, (230, 190, 130, 180), "det")            # one lamp highlight
    fr = layer()
    im, _ = b.render({})
    # motion: two fading ghost copies above the bell, offset back along its fall
    ghost = im.copy(); ga = np.asarray(ghost).copy(); ga[..., 3] = (ga[..., 3] * 0.22).astype(np.uint8)
    ghost = Image.fromarray(ga, "RGBA").filter(ImageFilter.GaussianBlur(4))
    fr.alpha_composite(ghost, (16, -70)); fr.alpha_composite(ghost, (30, -130))
    fr.alpha_composite(im)
    bg = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA"); bg.alpha_composite(back)
    box = alpha_box(im)
    o2, d2 = overlay()
    for i in range(10):                                            # dust and grit falling with it
        x, y = rnd.uniform(380, 920), rnd.uniform(60, 680)
        d2.line([(x * S, y * S), ((x - 6) * S, (y + 30) * S)], fill=(200, 190, 170, 140), width=2 * S)
    bg.alpha_composite(fr); bg.alpha_composite(down(o2))
    imf, _ = finish(np.asarray(bg.convert("RGB")).astype(np.float32), None, None, seed=44)
    return imf, box


# ====================================================================== 5. one white strand
def white_strand():
    rgb = background(top=(4, 8, 10), bottom=(12, 22, 26), glows=[(260, 160, 600, 0.26)])
    b = fig("L", face="skin")
    # side of a head filling the frame: hair mass from the top and the back, the ear and a strip of cheek and neck
    b.shape("skin", path((380, H + 20), ((380, 520), (420, 300), (560, 180)), ((700, 120), (980, 160), (1080, 300)),
                         ((1140, 420), (1120, 600), (1060, H + 20))), SKIN_IONE)
    ear = path((640, 250), ((700, 214), (790, 230), (800, 320)), ((810, 400), (770, 450), (740, 500)),
               ((720, 540), (690, 560), (660, 540)), ((640, 520), (650, 470), (630, 420)), ((600, 360), (590, 290), (640, 250)))
    b.shape("skin_ear", ear, (70, 74, 88))
    b.taper(bez((660, 276), (740, 250), (780, 300), (768, 380), 14), 7, 3, (40, 40, 52, 230), "det")      # helix fold
    b.taper(bez((690, 320), (730, 310), (742, 360), (716, 410), 12), 5, 2, (40, 40, 52, 200), "det")     # antihelix
    b.dot((700, 400), 16, (24, 24, 34, 230), ry=20, layer="det")                                          # concha
    b.taper(bez((664, 470), (690, 500), (700, 520), (690, 540), 8), 3, 1, (40, 40, 52, 180), "det")
    b.dot((690, 548), 8, (210, 200, 180, 255))                                                            # a pearl stud
    hair = path((-40, -40), (W + 40, -40), ((W + 40, 140), (1120, 210), (980, 190)),
                ((860, 170), (760, 190), (700, 214)), ((630, 240), (600, 300), (580, 380)),
                ((560, 480), (500, 620), (470, H + 40)), (-40, H + 40))
    b.shape("hair", hair, (18, 20, 26))
    rnd = random.Random(8)
    for i in range(70):                                            # strands: dark, a few lamp-lit
        if i % 3 == 0:                                             # over the crown, sweeping back
            x0 = rnd.uniform(500, 1300); y0 = rnd.uniform(-30, 110); x1 = rnd.uniform(-40, 300); y1 = rnd.uniform(60, 260)
        else:                                                      # the back hair, down behind the ear
            x0 = rnd.uniform(-40, 560); y0 = rnd.uniform(-40, 160); x1 = min(x0 * 0.55 + rnd.uniform(0, 160), 440); y1 = rnd.uniform(500, 760)
        lit_ = rnd.random() < 0.25
        b.taper(bez((x0, y0), (x0 + 120, y0 + 200), (x1 + 80, y1 - 200), (x1, y1), 16), rnd.uniform(2, 6), 1,
                (70, 64, 60, 160) if lit_ else (6, 8, 12, 200), "det")
    # the one white strand: from the crown, over the hair, past the ear, catching the lamp
    ws = bez((300, -30), (560, 120), (600, 300), (560, 640), 40)
    b.taper(ws, 5, 2, (250, 248, 240, 255), "fx")
    b.taper([(x + 3, y + 2) for x, y in ws], 2, 1, (200, 210, 220, 160), "fx")
    im, _ = b.render({})
    return finish(rgb, im, None, seed=45)


# ====================================================================== 6. the guest book
def guest_book():
    rgb = background(top=(8, 8, 8), bottom=(24, 20, 16), glows=[(900, 120, 700, 0.34)])
    pg = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
    L = [(120, 70), (640, 86), (640, 690), (90, 664)]; Rr = [(640, 86), (1170, 62), (1200, 660), (640, 690)]
    d.polygon([(x * S, (y + 14) * S) for x, y in L + Rr[1:3]], fill=(60, 30, 26, 255))                     # boards of the binding
    for q, col in ((L, (186, 172, 140, 255)), (Rr, (192, 178, 146, 255))):
        d.polygon([(x * S, y * S) for x, y in q], fill=col)
    d.line([(640 * S, 86 * S), (640 * S, 690 * S)], fill=(90, 74, 54, 255), width=4 * S)
    def P(q, u, v):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = q
        t = (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u); b_ = (x3 + (x2 - x3) * u, y3 + (y2 - y3) * u)
        return (t[0] + (b_[0] - t[0]) * v) * S, (t[1] + (b_[1] - t[1]) * v) * S
    ink = (28, 24, 30, 240)
    for q in (L, Rr):
        for i in range(15):
            v = 0.12 + i * 0.058
            d.line([P(q, 0.06, v), P(q, 0.94, v)], fill=(110, 120, 130, 120), width=int(1.5 * S))
        d.line([P(q, 0.30, 0.08), P(q, 0.30, 0.95)], fill=(150, 60, 50, 140), width=int(1.5 * S))
    d.text(P(L, 0.08, 0.03), "Guests of the Hour", font=font(34 * S, "SemiBold"), fill=ink)
    names = ["Edw. Marrow", "Mrs J. Tollemache", "Capt. U. Dane", "W. Pryce, Esq.", "Lady Abney", "T. Quarrie",
             "Miss Ada Sell", "R. Venn", "H. Lark"]
    times = ["xi.40", "xi.42", "xi.44", "xi.47", "xi.51", "xi.52", "xi.55", "xi.58", "xii.0"]
    rnd = random.Random(12)
    for i, (nm, tm) in enumerate(zip(names + ["P. Ashdown", "", ""], times + ["xii.0", "", ""])):
        q, row = (L, i) if i < 9 else (Rr, i - 9)
        v = 0.12 + row * 0.058 - 0.004 + (0.0 if q is L else 0.0)
        if not nm:
            continue
        d.text(P(q, 0.08, v - 0.045), tm, font=font(20 * S), fill=(60, 56, 60, 200))
        f = font(rnd.uniform(30, 40) * S)
        x, y = P(q, 0.33 + rnd.uniform(0, 0.08), v - 0.052)
        d.text((x, y), nm, font=f, fill=ink)
        w = d.textlength(nm, font=f)
        d.line(bez((x + w, y + 34 * S), (x + w + 40 * S, y + 20 * S), (x + w + 60 * S, y + 46 * S), (x + w + 90 * S, y + 30 * S), 10),
               fill=ink, width=int(2 * S))                       # flourish
    # the last (fresh) signature, still wet: glossy ink and a bead at its end
    x, y = P(Rr, 0.36, 0.12 + 1 * 0.058 - 0.054)
    f = font(42 * S); nm = "S. Hale"
    d.text((x, y), nm, font=f, fill=(16, 14, 34, 255))
    w = d.textlength(nm, font=f)
    d.ellipse([x + w + 4 * S, y + 30 * S, x + w + 18 * S, y + 42 * S], fill=(16, 14, 34, 255))
    pg = down(pg)
    pg = lit(pg, 900, 120, 1300, lo=0.55)
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d2 = ImageDraw.Draw(o)
    wx, wy = x / S, y / S
    for k in range(5):                                             # wet shine along the fresh strokes
        d2.line([((wx + 20 + k * 30) * S, (wy + 18) * S), ((wx + 34 + k * 30) * S, (wy + 12) * S)], fill=(200, 210, 240, 150), width=2 * S)
    o = down(o)
    # the pen across the right page, nib just off the fresh signature, a drop of ink at the nib
    b = fig("L", face="none")
    nib = (wx + w / S + 40, wy + 70)
    ux, uy = math.cos(0.55), math.sin(0.55)
    b.shape("pen", capsule((nib[0] + ux * 290, nib[1] + uy * 290), (ux, uy), 230, 15), (30, 30, 36))
    b.shape("band", capsule((nib[0] + ux * 78, nib[1] + uy * 78), (ux, uy), 12, 16), BRASS)
    b.shape("nib", [nib, (nib[0] + ux * 60 - uy * 14, nib[1] + uy * 60 + ux * 14), (nib[0] + ux * 60 + uy * 14, nib[1] + uy * 60 - ux * 14)], (190, 160, 96))
    b.dot((nib[0] - 2, nib[1] + 4), 7, (16, 14, 34, 255), ry=9)
    b.dot((nib[0] - 4, nib[1] + 1), 2, (220, 220, 240, 230))
    im, _ = b.render({})
    sub = layer(); sub.alpha_composite(pg); sub.alpha_composite(im)
    return finish_box(rgb, sub, o, seed=46)


# ====================================================================== 7. the gloved hand at the gala
def gala_gloves():
    rgb = background(top=(16, 10, 8), bottom=(40, 26, 18), glows=[(640, 120, 900, 0.30)])
    bk = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bk)
    rnd = random.Random(21)
    for _ in range(46):                                            # chandelier bokeh: warm discs, a few large
        x, y = rnd.gauss(640, 300), rnd.uniform(-20, 380); r = rnd.choice((10, 14, 18, 26, 40, 56))
        c = (238, 190, 110, rnd.randint(50, 130)) if rnd.random() < 0.8 else (250, 230, 190, 110)
        d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline=(255, 220, 160, min(255, c[3] + 40)), width=2)
    bk = bk.filter(ImageFilter.GaussianBlur(3))
    base = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA"); base.alpha_composite(bk)
    # the hand: Crane's grey kid glove, palm up, offered from the lower right; tailcoat cuff and white shirt cuff
    MB.W, MB.H = 1000, 1000
    try:
        b = MB.Bust("L"); b.face_name = "glove"; b.head = dict(cx=0, y0=0, HH=0, hw=0)
        b.shape("coat", path((330, 1010), ((340, 860), (360, 800), (380, 780)), (620, 780), ((640, 800), (660, 860), (670, 1010))), (16, 18, 22))
        b.shape("shirt", [(370, 700), (630, 700), (640, 800), (360, 800)], (214, 210, 200))
        b.line([(360, 796), (640, 796)], 4, (150, 146, 140, 255), "det")
        b.dot((500, 750), 9, (190, 194, 200, 255), layer="det")                         # cufflink
        MI._palm(b, 500, 330, 0.95, col=(176, 176, 172))
        b.shape("glove", [(330, 712), (670, 712), (650, 560), (350, 560)], (176, 176, 172))
        for t in (0.3, 0.5, 0.7):                                  # the glove's wrist slit and its pearl button
            pass
        b.line([(500, 712), (500, 640)], 3, (110, 110, 108, 255), "det")
        b.dot((514, 676), 7, (236, 232, 222, 255), layer="det")
        hand, _ = b.render({})
    finally:
        MB.W, MB.H = 1280, 720
    hand = hand.rotate(64, resample=Image.BICUBIC, expand=False)
    hand = hand.resize((720, 720), Image.LANCZOS)
    sub = layer(); sub.alpha_composite(hand, (470, 60))
    # a soft cast shadow so the hand stands off the bokeh
    box = alpha_box(sub)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(sub.getchannel("A").point(lambda v: v * 0.5))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (0, 0))
    base.alpha_composite(sub)
    im, _ = finish(np.asarray(base.convert("RGB")).astype(np.float32), None, None, seed=47)
    return im, box


INSERTS4 = {"ione_kneel": ione_kneel, "map_pins": map_pins, "rsvp_card": rsvp_card, "bell_falling": bell_falling,
            "white_strand": white_strand, "guest_book": guest_book, "gala_gloves": gala_gloves}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = sys.argv[1:] or list(INSERTS4)
    subj = json.load(open(SUBJ)) if os.path.exists(SUBJ) else {}
    for n in names:
        im, box = INSERTS4[n]()
        p = os.path.join(OUT, n + ".jpg"); im.save(p, quality=88)
        subj[n] = box
        print(n, im.size, os.path.getsize(p) // 1024, "KB", "subject box", box, flush=True)
    json.dump(subj, open(SUBJ, "w"), indent=1)
    MI.sheet([n for n in INSERTS4 if os.path.exists(os.path.join(OUT, n + ".jpg"))], out="sheet4_inserts.jpg")
