"""THE DROWNED HOUR · round 5 art (SIDE A, spec loop/iter_05/spec.md Package 5).

Own procedural drawing in the current "lamplit paper-cut" kit (look 1; Parvez has not picked from the options
sheet, msg 38708), on the machinery of make_bust.py / make_inserts.py / make_inserts4.py / make_scenery4.py.
No source images, no AI, nothing traced, no reference frame used as a base.

  python3 tools/art/make_art5.py                    # everything below
  python3 tools/art/make_art5.py map_pins ledger    # some
  python3 tools/art/make_art5.py check              # the numeric checks of the spec (prints, exit 1 on a fail)

Items: map_pins (canon ledger chart), ledger (fx/ledger_line_1..4 inside x 500-1240, y 90-520),
sp3_crane_low, joss_echo (inserts), constance_bow_ione (fx), plus the Night 4 set (make_night4.py).
"""
import json, math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_inserts4 as M4                                   # noqa: E402  (canvas 1280x720, no bust fade)
import make_scenery4 as SC                                   # noqa: E402

MI, MB = M4.MI, M4.MB
W, H, S = M4.W, M4.H, M4.S
ROOT, OUT, SUBJ = M4.ROOT, M4.OUT, M4.SUBJ
G = os.path.join(ROOT, "game", "images")
bez, path, mirror = MB.bez, MB.path, MB.mirror
background, finish, down, capsule, fig, rain, edge_fix = MI.background, MI.finish, MI.down, MI.capsule, MI.fig, MI.rain, MI.edge_fix
BODY, DETAIL, WARM, BRASS, INK = MB.BODY, MB.DETAIL, MB.WARM, MB.BRASS, MB.INK
font, layer, finish_box, lit = M4.font, M4.layer, M4.finish_box, M4.lit
RECKON = (127, 224, 160)
RED = (150, 40, 34)

# ---------------------------------------------------------------- 1. the chart, to the canon drowning ledger
# pins 1-4 = Lampwick, Stockade, Cooper's, Tallow (200/160/120/80 yd from the Pier Nine booth), 40 yd apart;
# Pier Nine at 2 steps past Tallow on the same line. d = 170 px, line rising 15 degrees to the right.
CH_D = 170
CH_ANG = math.radians(15.0)
CH_P1 = (196.0, 456.0)
CH_STEP = (CH_D * math.cos(CH_ANG), -CH_D * math.sin(CH_ANG))
CH_PINS = [(CH_P1[0] + CH_STEP[0] * i, CH_P1[1] + CH_STEP[1] * i) for i in range(4)]
CH_NINE = (CH_P1[0] + CH_STEP[0] * 5, CH_P1[1] + CH_STEP[1] * 5)
CH_NAMES = ["LAMPWICK", "STOCKADE", "COOPER'S", "TALLOW"]
CH_YARDS = ["200 yd", "160 yd", "120 yd", "80 yd"]


def map_pins():
    rgb = background(top=(6, 9, 11), bottom=(14, 22, 24), glows=[(300, 120, 700, 0.30)])
    pg = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(pg)
    corners = [(96, 46), (1190, 30), (1206, 690), (80, 704)]
    Q = lambda pts: [(x * S, y * S) for x, y in pts]
    d.polygon(Q(corners), fill=(170, 157, 124, 255))
    ink = (40, 34, 30, 235); thin = (60, 52, 44, 170)
    ux, uy = math.cos(CH_ANG), -math.sin(CH_ANG)            # along the Cut (toward the harbour)
    nx, ny = -uy, ux                                         # across it: +n = down-right side (south bank, the stairs)
    nx, ny = uy * -1, ux                                     # (kept explicit: n points to the lower bank)
    nx, ny = math.sin(CH_ANG), math.cos(CH_ANG)
    # the harbour: open water in the right third, its shore curving round from the top edge to the Cut's mouth
    hx0 = CH_PINS[3][0] + CH_STEP[0] * 0.55                  # where the Cut opens into the harbour
    harbour = [(hx0 - 30, 30), (1192, 30), (1206, 690), (hx0 + 140, 704)]
    shore = []
    for i in range(41):                                       # a soft S from the top edge to the bottom edge
        t = i / 40
        shore.append((hx0 - 10 + 70 * math.sin(t * math.pi * 1.1) + 120 * t, 30 + 674 * t))
    d.polygon(Q(shore + [(1206, 690), (1192, 30)]), fill=(132, 144, 140, 255))
    d.line(Q(shore), fill=ink, width=3 * S)
    for k in range(1, 6):                                     # depth contours in the harbour
        d.line(Q([(x + k * 42, y) for x, y in shore]), fill=(80, 96, 100, 110), width=int(1.5 * S))
    # the Cut: a canal 64 px wide whose lower bank runs along the pin line, from the left edge to the harbour
    half = 30
    def off(p, k):
        return (p[0] + nx * k, p[1] + ny * k)
    a0 = (CH_P1[0] - ux * 104, CH_P1[1] - uy * 104)
    a1 = (hx0 + 40, CH_P1[1] + uy * (hx0 + 40 - CH_P1[0]) / ux)
    c0, c1 = off(a0, -half - 8), off(a1, -half - 8)          # canal centre line, above the stairs
    bankU = [off(c0, -half), off(c1, -half)]; bankL = [off(c0, half), off(c1, half)]
    d.polygon(Q(bankU + bankL[::-1]), fill=(132, 144, 140, 255))
    d.line(Q(bankU), fill=ink, width=3 * S); d.line(Q(bankL), fill=ink, width=3 * S)
    d.line(Q([off(c0, 0), off(c1, 0)]), fill=(80, 96, 100, 120), width=int(1.5 * S))
    d.text(Q([off((CH_PINS[1][0] + CH_STEP[0] * 0.5, CH_PINS[1][1] + CH_STEP[1] * 0.5), -half - 22)])[0], "THE  CUT",
           font=font(22 * S, "SemiBoldItalic") if os.path.exists(os.path.join(M4.FDIR, "CormorantGaramond-SemiBoldItalic.ttf")) else font(22 * S), fill=thin)
    # Lampwick Bridge across the Cut just upstream of pin 1
    bp = (CH_P1[0] - ux * 70, CH_P1[1] - uy * 70)
    for k in (-1, 1):
        q0 = off((bp[0] + ux * 14 * k, bp[1] + uy * 14 * k), -2 * half - 22); q1 = off((bp[0] + ux * 14 * k, bp[1] + uy * 14 * k), 14)
        d.line(Q([q0, q1]), fill=ink, width=3 * S)
    d.polygon(Q([off((bp[0] - ux * 14, bp[1] - uy * 14), -2 * half - 22), off((bp[0] + ux * 14, bp[1] + uy * 14), -2 * half - 22),
                 off((bp[0] + ux * 14, bp[1] + uy * 14), 14), off((bp[0] - ux * 14, bp[1] - uy * 14), 14)]), fill=(150, 136, 106, 255))
    # Pier Nine: the lower bank goes on as a pier into the harbour, its head at the 9
    pe = (CH_NINE[0] + ux * 26, CH_NINE[1] + uy * 26)
    pier = [off(a1, -6), off(pe, -6), off(pe, 12), off(a1, 12)]
    d.polygon(Q(pier), fill=(150, 132, 100, 255), outline=ink)
    for t in np.linspace(0.05, 0.95, 9):                      # deck planks
        p = (a1[0] + (pe[0] - a1[0]) * t, a1[1] + (pe[1] - a1[1]) * t)
        d.line(Q([off(p, -6), off(p, 12)]), fill=(96, 82, 62, 200), width=S)
    # two neighbouring piers on the harbour shore, unpinned
    for n, (px, py) in ((7, (1060, 520)), (8, (1090, 420))):
        d.polygon(Q([(px, py), (px + 80, py - 22), (px + 84, py - 8), (px + 4, py + 14)]), fill=(150, 132, 100, 255), outline=ink)
        d.text(((px + 92) * S, (py - 30) * S), str(n), font=font(22 * S, "SemiBold"), fill=ink)
    rnd = random.Random(5)
    for _ in range(46):                                       # soundings in the harbour
        x, y = rnd.uniform(hx0 + 150, 1170), rnd.uniform(200, 660)
        d.text((x * S, y * S), str(rnd.randint(2, 19)), font=font(15 * S, "Regular"), fill=(70, 70, 66, 150))
    for _ in range(26):                                       # streets and blocks on the land (thin)
        x, y = rnd.uniform(120, hx0 - 120), rnd.uniform(160, 660)
        w_, h_ = rnd.uniform(30, 70), rnd.uniform(18, 40)
        if abs((y - CH_P1[1]) - (x - CH_P1[0]) * uy / ux) < 90: continue
        d.rectangle([x * S, y * S, (x + w_) * S, (y + h_) * S], outline=(90, 80, 64, 120), width=S)
    # the four stairs: little stepped landings down the lower bank, with the name in small caps under it
    labf = font(19 * S, "SemiBold"); yf = font(19 * S, "Italic")
    for i, (px, py) in enumerate(CH_PINS):
        for st in range(4):                                   # steps hatched toward the water
            q = [off((px - ux * 16, py - uy * 16), -6 - st * 7), off((px + ux * 16, py + uy * 16), -6 - st * 7)]
            d.line(Q(q), fill=ink, width=2 * S)
        lab = CH_NAMES[i]; tw = d.textlength(lab, font=labf) / S
        lx, ly = off((px, py), 34)
        d.text(((lx - tw / 2) * S, (ly - 8) * S), lab, font=labf, fill=ink)
        yw = d.textlength(CH_YARDS[i], font=yf) / S
        yx, yy = off((px, py), -2 * half - 46)
        d.text(((yx - yw / 2) * S, (yy - 10) * S), CH_YARDS[i], font=yf, fill=(120, 40, 34, 210))
    # title cartouche and compass (moved right, clear of the 9)
    d.text((126 * S, 70 * S), "CHART OF THE INNER HARBOUR", font=font(40 * S, "Bold"), fill=ink)
    d.text((128 * S, 118 * S), "the Cut and the stairs to Pier Nine; soundings in fathoms", font=font(24 * S), fill=thin)
    rx, ry = 1110, 132
    for a in range(16):
        L = (52 if a % 4 == 0 else 30 if a % 2 == 0 else 19) * S; t = a * math.pi / 8
        d.line([(rx * S, ry * S), (rx * S + math.sin(t) * L, ry * S - math.cos(t) * L)], fill=ink, width=(3 if a % 4 == 0 else 2) * S)
    d.text(((rx - 8) * S, (ry - 84) * S), "N", font=font(24 * S, "Bold"), fill=ink)
    pg = down(pg)
    pg = lit(pg, 300, 120, 1300)
    # the pins, the thread through them and the pencilled run-on to the ringed 9
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d2 = ImageDraw.Draw(o)
    d2.line(Q(CH_PINS), fill=RED + (225,), width=3 * S)
    p4 = CH_PINS[3]; n_dash = 12
    for k in range(n_dash):                                   # dashes from pin 4 to the 9
        t0, t1 = k / n_dash, (k + 0.55) / n_dash
        q0 = (p4[0] + (CH_NINE[0] - p4[0]) * t0, p4[1] + (CH_NINE[1] - p4[1]) * t0)
        q1 = (p4[0] + (CH_NINE[0] - p4[0]) * t1, p4[1] + (CH_NINE[1] - p4[1]) * t1)
        if math.dist(q1, CH_NINE) > 44: d2.line(Q([q0, q1]), fill=(60, 52, 44, 200), width=2 * S)
    cx9, cy9 = CH_NINE; r = 44
    d2.ellipse([(cx9 - r) * S, (cy9 - r) * S, (cx9 + r) * S, (cy9 + r) * S], outline=RED + (235,), width=4 * S)
    f9 = font(52 * S, "SemiBold"); tw = d2.textlength("9", font=f9) / S
    d2.text(((cx9 - tw / 2) * S, (cy9 - 34) * S), "9", font=f9, fill=(40, 34, 30, 245))
    d2.text(((cx9 - 54) * S, (cy9 + 50) * S), "PIER NINE", font=font(19 * S, "SemiBold"), fill=(40, 34, 30, 235))
    for (x, y) in CH_PINS:
        d2.ellipse([(x + 4) * S, (y + 8) * S, (x + 30) * S, (y + 18) * S], fill=(0, 0, 0, 110))
        d2.line([(x * S, y * S), ((x + 10) * S, (y + 14) * S)], fill=(170, 170, 160, 255), width=3 * S)
        rr = 13 * S
        d2.ellipse([x * S - rr, y * S - rr, x * S + rr, y * S + rr], fill=BRASS + (255,), outline=(70, 50, 20, 255), width=2 * S)
        d2.ellipse([(x - 6) * S, (y - 7) * S, (x - 1) * S, (y - 2) * S], fill=(255, 236, 190, 230))
    o = down(o)
    return finish_box(rgb, pg, o, seed=52)


# ---------------------------------------------------------------- 3. ledger lines inside x 500-1240, y 90-520
LEDGER5 = [  # x0, y0 (start of the line), length, angle (deg), label (line 4's text unchanged)
    (548, 186, 650, -2.0, "iii h. xi m.  carried"),
    (606, 286, 570, 1.5, "less one tide"),
    (540, 388, 660, -1.0, "x 12 bells  =  one year"),
    (596, 476, 560, 1.2, "Paid: the next birthday"),
]
LEDGER_BOX = (500, 90, 1240, 520)


def ledger():
    fnt = ImageFont.truetype(SC.FONT, 34 * S)
    for i, (x0, y0, L, ang, label) in enumerate(LEDGER5, 1):
        Wd, Hd = 1280 * S, 720 * S
        line = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(line)
        a = math.radians(ang); rng = np.random.default_rng(40 + i)
        pts = []
        for k in range(61):
            t = k / 60
            pts.append(((x0 + L * t * math.cos(a)) * S, (y0 + L * t * math.sin(a) + math.sin(t * 9 + i) * 1.2 + rng.normal(0, 0.35)) * S))
        g = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.line(pts, fill=RECKON + (170,), width=14 * S, joint="curve")
        line.alpha_composite(g.filter(ImageFilter.GaussianBlur(7 * S)))
        d = ImageDraw.Draw(line)
        d.line(pts, fill=RECKON + (255,), width=3 * S, joint="curve")
        d.line(pts[:8], fill=(220, 255, 230, 255), width=4 * S, joint="curve")
        d.ellipse([pts[0][0] - 5 * S, pts[0][1] - 5 * S, pts[0][0] + 5 * S, pts[0][1] + 5 * S], fill=(230, 255, 236, 255))
        tw = int(d.textlength(label, font=fnt)) + 20 * S; th = 50 * S
        tl = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
        td.text((10 * S, 2 * S), label, font=fnt, fill=RECKON + (235,))
        tl = Image.alpha_composite(tl.filter(ImageFilter.GaussianBlur(3 * S)), tl)
        tl = tl.rotate(-ang, expand=True, resample=Image.BICUBIC)
        along = max(0.0, (L - tw / S) * 0.6)                  # the sum sits over the line and ends before its end
        px = int((x0 + along * math.cos(a)) * S); py = int((y0 + along * math.sin(a)) * S) - tl.height + 6 * S
        line.alpha_composite(tl, (px, py))
        line = line.resize((1280, 720), Image.LANCZOS)
        p = os.path.join(G, "fx", f"ledger_line_{i}.png"); line.save(p, optimize=True)
        print("ledger", i, line.size, os.path.getsize(p) // 1024, "KB", flush=True)


# ---------------------------------------------------------------- 4a. Crane on the coping, from the boat (low angle)
def sp3_crane_low():
    rgb = background(top=(5, 9, 12), bottom=(16, 26, 30), glows=[(330, 150, 300, 0.55), (330, 150, 90, 0.5)])
    # bridge underside: the coping band and the arch ring seen from below, dark stone
    st = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    Q = lambda pts: [(x * S, y * S) for x, y in pts]
    sd.polygon(Q([(-10, 600), (1290, 590), (1290, 730), (-10, 730)]), fill=(22, 30, 34, 255))          # coping front face
    sd.polygon(Q([(-10, 592), (1290, 582), (1290, 600), (-10, 610)]), fill=(70, 78, 80, 255))          # coping top edge (wet, lit)
    for x in range(-10, 1290, 92):                                                                     # joints
        sd.line(Q([(x, 604), (x + 4, 730)]), fill=(10, 14, 18, 255), width=2 * S)
    sd.line(Q([(-10, 601), (1290, 591)]), fill=(150, 140, 110, 200), width=2 * S)
    # the lamp standard on the parapet behind his shoulder (image left), its glow
    sd.rectangle(Q([(322, 182), (336, 592)])[0] + Q([(336, 592)])[0], fill=(12, 16, 20, 255))
    sd.polygon(Q([(306, 120), (352, 120), (346, 182), (312, 182)]), fill=(14, 18, 22, 255))
    sd.polygon(Q([(314, 130), (344, 130), (340, 176), (318, 176)]), fill=(255, 214, 140, 255))
    sd.polygon(Q([(300, 116), (358, 116), (329, 92)]), fill=(12, 16, 20, 255))
    st = down(st)
    # Crane: from below, boots big on the coping, the coat rising and narrowing to the shoulders, the hat whole
    b = fig("R", face="face")
    cx = 700
    for k, bx in ((-1, 652), (1, 760)):                       # boots on the coping (toes toward us)
        b.shape("boots", path((bx - 46, 605), ((bx - 50, 576), (bx - 40, 556), (bx - 30, 548)), (bx + 30, 548),
                              ((bx + 42, 556), (bx + 50, 578), (bx + 46, 605))), (16, 18, 22))
    for bx, tx in ((652, 668), (760, 742)):                   # trousers: wide at the boot, narrower toward the knee
        b.shape("legs", [(bx - 36, 556), (bx + 36, 556), (tx + 26, 330), (tx - 26, 330)], (44, 48, 52))
    coat = path((cx, 190), (cx + 92, 196), ((cx + 130, 230), (cx + 150, 330), (cx + 176, 420)),
                ((cx + 196, 470), (cx + 226, 500), (cx + 262, 512)),            # the skirt blown out to the right
                ((cx + 180, 470), (cx + 120, 440), (cx + 70, 410)), (cx + 40, 330), (cx, 320))
    coatL = path((cx, 190), (cx - 92, 196), ((cx - 128, 230), (cx - 146, 330), (cx - 160, 430)),
                 ((cx - 168, 470), (cx - 176, 500), (cx - 184, 520)), ((cx - 130, 480), (cx - 90, 440), (cx - 52, 410)), (cx - 36, 330), (cx, 320))
    b.shape("coat", coat, MB.GREY); b.shape("coat", coatL, MB.GREY)
    b.shape("coat", [(cx - 92, 196), (cx + 92, 196), (cx + 60, 330), (cx - 60, 330)], MB.GREY)
    cape = path((cx, 186), (cx + 60, 186), ((cx + 120, 196), (cx + 150, 224), (cx + 160, 262)), ((cx + 100, 272), (cx + 40, 276), (cx, 276)))
    b.shape("cape", mirror(cape, cx), (80, 86, 92))
    b.shape("neck", [(cx - 18, 186), (cx + 18, 186), (cx + 20, 204), (cx - 20, 204)], (64, 66, 68))
    b.shape("face", b.skull(cx, 104, 98, 40, jaw=0.80, chin=0.30, cheek=0.96), (118, 120, 120))
    # the hat from below: the crown rising to y 46, the underside of the brim as a flat ellipse
    b.shape("hat", [(cx - 50, 116), (cx + 50, 116), (cx + 54, 45), (cx - 54, 45)], (34, 37, 40))
    b.ellipse("hat", (cx, 46), 54, 4, (40, 44, 48))
    b.ellipse("brim", (cx, 118), 96, 14, (24, 26, 30))
    # arm: the near hand (image right) holding the ticket punch at his side
    b.shape("coat", [(cx + 96, 200), (cx + 132, 214), (cx + 170, 340), (cx + 140, 352)], MB.GREY)
    b.shape("glove", capsule((cx + 160, 360), (0.3, 0.95), 18, 20), (92, 98, 104))
    b.shape("punch", [(cx + 150, 372), (cx + 166, 372), (cx + 176, 432), (cx + 160, 434)], (70, 76, 82))
    for i in range(3):
        b.dot((cx + 6, 236 + i * 40), 5, MB.GREY_DETAIL + (255,), layer="det")
    b.line([(cx, 200), (cx + 18, 330)], 3, MB.GREY_DETAIL + (255,), "det")
    b.line([(cx - 86, 110), (cx + 86, 110)], 3, (60, 64, 68, 255), "det")
    for k in (-1, 1):                                          # pale eyes looking down at us
        b.eye((cx + k * 16, 156), 19, 7, (150, 176, 190), (176, 176, 170), lid=(14, 15, 18), open_=0.6, side=k, look=0.0, iris_r=3)
        b.brow((cx + k * 16, 146), 20, 3, (66, 68, 70), th=3.5, arch=2, side=k)
    b.nose((cx, 176), 18, (176, 178, 176), (56, 58, 60))
    b.mouth((cx + 2, 188), 20, 2, (46, 46, 48), th=2.5, skew=2)
    b.head = dict(cx=cx, y0=46, HH=556, hw=60)
    figim, _ = b.render({})
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    rain(od, 260, 31, angle=10, alpha=80)
    o = down(o)
    base = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    base.alpha_composite(st)
    figim = edge_fix(figim)
    a = np.asarray(figim.getchannel("A")) > 128; ys, xs = np.nonzero(a)
    box = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    base.alpha_composite(figim)
    im, _ = finish(np.asarray(base.convert("RGB")).astype(np.float32), None, o, seed=55)
    return im, box


# ---------------------------------------------------------------- 4b. Joss's echo, close, from the booth
def joss_echo():
    bgp = os.path.join(G, "bg", "pier_nine.jpg")
    base = Image.open(bgp).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(5))
    rgb = np.asarray(base).astype(np.float32) * 0.55
    b = fig("L", face="face")
    cx = 640; y0, HH, hw = 150, 300, 112
    y_nb = y0 + HH * 1.04
    b.shape("coat", b.torso(cx, y_nb, 330, slope=50, neck_w=62, drop=20, swL=350, slopeL=40, shift=-10), (24, 30, 36))
    for k in (-1, 1):                                          # the lighterman's jacket collar, turned up
        b.shape("collar", path((cx + k * 30, y_nb + 50), (cx + k * 64, y0 + HH * 0.82),
                               ((cx + k * 104, y0 + HH * 0.80), (cx + k * 140, y0 + HH * 0.88), (cx + k * 150, y0 + HH * 0.98)),
                               ((cx + k * 160, y_nb + 30), (cx + k * 140, y_nb + 70), (cx + k * 96, y_nb + 100))), (32, 40, 46))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.84, chin=0.34, cheek=1.0), (78, 84, 86))
    # tall soft hat gone shapeless with rain: a crown that slumps to one side, a soft brim
    crown = path((cx - 96, y0 + HH * 0.14), ((cx - 104, y0 - 40), (cx - 70, y0 - 110), (cx + 10, y0 - 120)),
                 ((cx + 80, y0 - 126), (cx + 112, y0 - 70), (cx + 100, y0 + HH * 0.14)))
    b.shape("hat", crown, (30, 34, 38))
    brim = path((cx - 170, y0 + HH * 0.18), ((cx - 80, y0 + HH * 0.08), (cx + 80, y0 + HH * 0.08), (cx + 176, y0 + HH * 0.2)),
                ((cx + 120, y0 + HH * 0.27), (cx - 120, y0 + HH * 0.26), (cx - 170, y0 + HH * 0.18)))
    b.shape("hat", brim, (26, 30, 34))
    b.line(bez((cx - 60, y0 - 100), (cx - 20, y0 - 60), (cx + 30, y0 - 40), (cx + 90, y0 - 50), 12), 3, (48, 54, 58, 255), "det")
    # beard stubble and a tired, kind face; head turned toward us (eyes look out of the frame at Sorin)
    ey = y0 + HH * 0.52
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.40, ey), 50, 19, (110, 140, 150), (150, 150, 144), open_=0.7, side=k, look=-0.3)
        b.brow((cx + k * hw * 0.40, ey - 30), 62, 2, (40, 40, 40), th=12, arch=5, side=k)
    b.nose((cx, y0 + HH * 0.72), 52, (150, 150, 146), (40, 42, 44))
    b.mouth((cx, y0 + HH * 0.85), 52, -1, (38, 32, 30), th=4)
    rnd = random.Random(9)
    for _ in range(120):
        x = cx + rnd.uniform(-hw * 0.8, hw * 0.8); y = y0 + HH * rnd.uniform(0.80, 0.98)
        if abs(x - cx) < hw * (1.05 - (y - y0) / HH * 0.5):
            b.dot((x, y), 1.4, (50, 52, 54, 200))
    # the boathook over his shoulder that "isn't there": drawn faint in the fx layer
    b.line([(cx + 200, 720), (cx + 330, 40)], 9, (127, 224, 160, 60), "fx")
    b.line([(cx + 26, y_nb + 120), (cx + 34, 720)], 3, (44, 52, 58, 255), "det")
    for i in range(3):
        b.dot((cx + 18, y_nb + 170 + i * 66), 7, (60, 66, 70, 255), layer="det")
    b.head = dict(cx=cx, y0=y0, HH=HH, hw=hw)
    figim, _ = b.render({})
    figim = edge_fix(figim)
    # an echo: see-through toward the edges + the sea-green edge light (#7fe0a0, 2 px, alpha 0.5)
    A = np.asarray(figim.getchannel("A")).astype(np.float32) / 255
    inner = np.asarray(figim.getchannel("A").filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255
    alpha = A * (0.45 + 0.5 * np.clip(inner * 1.25 - 0.1, 0, 1))
    fa = np.asarray(figim).astype(np.float32).copy(); fa[..., 3] = alpha * 255
    fimg = Image.fromarray(fa.clip(0, 255).astype(np.uint8), "RGBA")
    m = figim.getchannel("A").point(lambda v: 255 if v > 128 else 0)
    edge = np.asarray(m).astype(np.int16) - np.asarray(m.filter(ImageFilter.MinFilter(5))).astype(np.int16)
    e = Image.new("RGBA", (W, H), RECKON + (0,)); e.putalpha(Image.fromarray((np.clip(edge, 0, 255) * 0.5).astype(np.uint8)))
    glow = Image.new("RGBA", (W, H), RECKON + (0,)); glow.putalpha(Image.fromarray((np.clip(edge, 0, 255) * 0.5).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)))
    bimg = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    bimg.alpha_composite(fimg); bimg.alpha_composite(glow); bimg.alpha_composite(e)
    o = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); rain(ImageDraw.Draw(o), 180, 77, angle=12, alpha=60)
    a = np.asarray(m) > 0; ys, xs = np.nonzero(a)
    box = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
    im, _ = finish(np.asarray(bimg.convert("RGB")).astype(np.float32), None, down(o), seed=61)
    return im, box


# ---------------------------------------------------------------- 4c. Ione at the bow rail of the Constance (transparent fx)
def constance_bow_ione():
    b = fig("L", face="face")
    # Ione, leaning on the rail with both forearms on it, soot on her face; head well above the text box (face bottom < y 520)
    cx, y0, HH, hw = 1150, 292, 150, 56
    hair = (11, 15, 24)
    bob = path((cx, y0 - 8), ((cx + hw * 0.75, y0 - 10), (cx + hw * 1.22, y0 + HH * 0.12), (cx + hw * 1.22, y0 + HH * 0.45)),
               ((cx + hw * 1.22, y0 + HH * 0.70), (cx + hw * 1.10, y0 + HH * 0.86), (cx + hw * 1.20, y0 + HH * 0.93)), (cx, y0 + HH * 0.9))
    b.shape("hairback", mirror(bob, cx), hair)
    y_nb = y0 + HH * 1.08
    b.shape("coat", b.torso(cx, y_nb, 88, slope=30, neck_w=24, swL=86, slopeL=34, shift=0), BODY)
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.74, chin=0.20), (58, 64, 78))
    fr = path((cx, y0 - 6), ((cx + hw * 0.7, y0 - 7), (cx + hw * 1.05, y0 + HH * 0.10), (cx + hw * 1.04, y0 + HH * 0.36)),
              (cx + hw * 0.4, y0 + HH * 0.36), (cx, y0 + HH * 0.35))
    b.shape("hair", mirror(fr, cx), hair)
    for k in (-1, 1):                                          # forearms forward onto the rail, hands inside x 1050-1250
        b.shape("coat", [(cx + k * 70, y_nb + 30), (cx + k * 90, y_nb + 50), (cx + k * 86, 600), (cx + k * 58, 604)], BODY)
        b.shape("hand", capsule((cx + k * 72, 598), (1, 0), 12, 12), (58, 64, 78))
    ey = y0 + HH * 0.52
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.42, ey), 27, 11, (214, 96, 58), (112, 104, 104), open_=1.0, side=k)
        b.brow((cx + k * hw * 0.42, ey - 17), 29, 3, (10, 12, 18), th=5, arch=3, side=k)
    b.nose((cx, y0 + HH * 0.70), 16, (88, 94, 108), (30, 34, 42))
    b.mouth((cx, y0 + HH * 0.83), 22, 0, (24, 18, 24), th=3)
    rnd = random.Random(12)
    for _ in range(14):                                        # soot: soft smudges on the lamp-side cheek, the brow and the chin
        x = cx + rnd.uniform(-hw * 0.75, hw * 0.1); y = y0 + HH * rnd.uniform(0.38, 0.95)
        b.dot((x, y), rnd.uniform(3, 7), (18, 16, 16, rnd.randint(70, 130)), ry=rnd.uniform(2, 5))
    b.taper(bez((cx - hw * 0.70, y0 + HH * 0.66), (cx - hw * 0.45, y0 + HH * 0.62), (cx - hw * 0.25, y0 + HH * 0.64), (cx - hw * 0.05, y0 + HH * 0.70), 8), 6, 2, (20, 18, 18, 120))
    b.taper(bez((cx + hw * 0.15, y0 + HH * 0.25), (cx + hw * 0.30, y0 + HH * 0.22), (cx + hw * 0.45, y0 + HH * 0.24), (cx + hw * 0.55, y0 + HH * 0.28), 8), 5, 2, (20, 18, 18, 110))
    b.poly([(cx - 8, y_nb + 30), (cx + 8, y_nb + 30), (cx + 6, y_nb + 40), (cx - 6, y_nb + 40)], BRASS + (255,))
    b.head = dict(cx=cx, y0=y0, HH=HH, hw=hw)
    figim, _ = b.render({})
    # the bow: the rail on posts across the frame at y 600-616, the deck and the bow plates below it, all dark wet
    r = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
    Q = lambda pts: [(x * S, y * S) for x, y in pts]
    d.polygon(Q([(-10, 640), (1290, 626), (1290, 730), (-10, 730)]), fill=(14, 20, 26, 255))          # bow plates
    for x in range(-10, 1290, 120):
        d.line(Q([(x, 636), (x + 10, 730)]), fill=(28, 36, 42, 255), width=2 * S)
        d.ellipse(Q([(x + 40, 660), (x + 48, 668)]), fill=(48, 56, 60, 255))
    d.polygon(Q([(-10, 600), (1290, 588), (1290, 600), (-10, 614)]), fill=(30, 38, 44, 255))          # the rail
    d.line(Q([(-10, 600), (1290, 588)]), fill=WARM + (200,), width=2 * S)                              # lamp glint on the wet rail
    for x in range(30, 1290, 150):
        d.rectangle(Q([(x, 600), (x + 12, 640)])[0] + Q([(x + 12, 640)])[0], fill=(22, 28, 34, 255))
    d.ellipse(Q([(160, 530), (188, 560)]), fill=WARM + (255,))                                         # the bow lamp
    d.rectangle(Q([(168, 560), (180, 598)])[0] + Q([(180, 598)])[0], fill=(22, 28, 34, 255))
    r = down(r)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse([114, 484, 234, 604], fill=WARM + (90,))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(gl.filter(ImageFilter.GaussianBlur(24)))
    out.alpha_composite(figim)
    out.alpha_composite(r)
    a = (np.asarray(figim.getchannel("A")) > 128) & (np.asarray(r.getchannel("A")) < 128)   # the part of Ione the rail does not hide
    ys, xs = np.nonzero(a)
    return out, [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


# ---------------------------------------------------------------- checks
def check():
    ok = True
    # chart
    ds = [math.dist(CH_PINS[i], CH_PINS[i + 1]) for i in range(3)]
    d9 = math.dist(CH_PINS[3], CH_NINE); mean = sum(ds) / 3
    pts = CH_PINS + [CH_NINE]
    inside = all(80 <= x <= 1200 and 60 <= y <= 520 for x, y in pts)
    col = max(abs((y - CH_P1[1]) * math.cos(CH_ANG) + (x - CH_P1[0]) * math.sin(CH_ANG)) for x, y in pts)
    r9 = d9 / mean
    c1 = all(150 <= d <= 190 for d in ds) and max(ds) - min(ds) < 0.5 and 1.8 <= r9 <= 2.2 and inside and col < 0.5
    print(f"{'OK  ' if c1 else 'FAIL'} chart: pin steps {', '.join(f'{d:.1f}' for d in ds)} px; pin 4 -> 9 = {d9:.1f} px = {r9:.2f} d; "
          f"off-line {col:.2f} px; pins+9 inside x 80-1200, y 60-520: {inside} "
          f"({', '.join(f'({x:.0f},{y:.0f})' for x, y in pts)})")
    ok &= c1
    # ledger lines
    for i in range(1, 5):
        a = np.asarray(Image.open(os.path.join(G, "fx", f"ledger_line_{i}.png")).getchannel("A"))
        ys, xs = np.nonzero(a > 8)
        bx = (xs.min(), ys.min(), xs.max(), ys.max())
        c = bx[0] >= LEDGER_BOX[0] and bx[1] >= LEDGER_BOX[1] and bx[2] <= LEDGER_BOX[2] and bx[3] <= LEDGER_BOX[3]
        print(f"{'OK  ' if c else 'FAIL'} ledger_line_{i}: ink (alpha > 8) x {bx[0]}-{bx[2]}, y {bx[1]}-{bx[3]} (allowed x 500-1240, y 90-520)")
        ok &= c
    # Crane busts: eye rows vs mouth rows
    for n in ("crane", "crane_smile", "crane_cold"):
        a = np.asarray(Image.open(os.path.join(G, "bust", n + ".png")).convert("RGBA")).astype(np.float32)
        L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
        y0, HH, cx, hw = 236, 330, 400, 118
        band = lambda f0, f1: L[int(y0 + HH * f0):int(y0 + HH * f1), int(cx - hw * 0.75):int(cx + hw * 0.75)].mean()
        e, m = band(0.45, 0.55), band(0.79, 0.87); r = e / m
        c = abs(r - 1) <= 0.08
        print(f"{'OK  ' if c else 'FAIL'} bust {n}: eye rows {e:.1f}, mouth rows {m:.1f}, ratio {r:.3f} (within 0.92-1.08)")
        ok &= c
    subj = json.load(open(SUBJ)) if os.path.exists(SUBJ) else {}
    for n, need, extra in (("sp3_crane_low", 560, "crown y >= 40"), ("joss_echo", 520, "")):
        if n in subj:
            x0, y0_, x1, y1 = subj[n]; h = y1 - y0_ + 1
            c = h >= need and (y0_ >= 40 if n == "sp3_crane_low" else True)
            print(f"{'OK  ' if c else 'FAIL'} {n}: figure box y {y0_}-{y1} = {h} px tall (>= {need}) {extra}")
            ok &= c
    if "constance_bow_ione" in subj:
        x0, y0_, x1, y1 = subj["constance_bow_ione"]
        a = np.asarray(Image.open(os.path.join(G, "fx", "constance_bow_ione.png")).getchannel("A"))
        ys, xs = np.nonzero(a > 8)
        h = y1 - y0_ + 1
        wide = np.nonzero((a > 128).mean(axis=1) > 0.9)[0]            # rows the bow rail / plates fill edge to edge
        transparent = a[:200].max() == 0
        c = h >= 300 and x0 >= 1050 and x1 <= 1272 and transparent and len(wide) and wide.min() >= 470 and wide.max() <= 720
        print(f"{'OK  ' if c else 'FAIL'} constance_bow_ione: Ione visible {h} px tall (>= 300), x {x0}-{x1} (right of the choice buttons at x 230-1050, inside the frame); "
              f"transparent above: {transparent}; bow rail rows y {wide.min() if len(wide) else '-'}-{wide.max() if len(wide) else '-'} (allowed 470-720)")
        ok &= c
    big = [f for f in os.popen(f"find {G} -size +1M -type f").read().split()]
    print(("OK  " if not big else "FAIL") + f" files over 1 MB: {big or 0}")
    ok &= not big
    print("ALL OK" if ok else "SOME FAILED")
    return ok


JOBS = {"map_pins": ("ins", map_pins), "sp3_crane_low": ("ins", sp3_crane_low), "joss_echo": ("ins", joss_echo),
        "constance_bow_ione": ("fx", constance_bow_ione), "ledger": ("run", ledger)}

if __name__ == "__main__":
    names = sys.argv[1:] or list(JOBS)
    if names == ["check"]:
        sys.exit(0 if check() else 1)
    subj = json.load(open(SUBJ)) if os.path.exists(SUBJ) else {}
    for n in names:
        kind, fn = JOBS[n]
        if kind == "run":
            fn(); continue
        im, box = fn()
        if kind == "ins":
            p = os.path.join(OUT, n + ".jpg"); im.save(p, quality=88)
        else:
            p = os.path.join(G, "fx", n + ".png"); im.save(p, optimize=True)
        subj[n] = box
        print(n, im.size, os.path.getsize(p) // 1024, "KB", "subject box", box, flush=True)
    json.dump(subj, open(SUBJ, "w"), indent=1)
