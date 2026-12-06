#!/usr/bin/env python3
"""Scene art drawn in code for THE DROWNED HOUR (own work, CC0 like the rest of tools/art).

  fg        game/images/fg/fg_*.png      2560x720 foreground props, black, blurred 2 px
  fx        game/images/fx/lamp_glow.png, ferry_lamps.png, spray.png, water_line.png
  sp1       game/images/fx/sp1_punt.png + sp1_reflect.png  (Crane on a punt under his own lamp)
  forecast  game/images/fx/forecast_comp.png             (body by Bollard Nine, lance woman far, one red accent)
  cutins    game/images/cutins/*.png                     1280x240 close-ups, no text

Run:  python3 tools/art/make_fig.py fg fx sp1 forecast cutins
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import make_fig as MF

G = MF.G
INK = (6, 9, 12, 255)
S = 2                                    # supersampling for the scene layers


def canvas(w, h):
    return Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))


def finish(im, w, h, blur=2.0):
    im = im.resize((w, h), Image.LANCZOS)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return im


def save(im, *parts):
    p = os.path.join(G, *parts); os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p, optimize=True); print("wrote", os.path.relpath(p, G), im.size)


# ---------------------------------------------------------------- foreground props
def fg_lamp_rail():
    W, H = 2560, 720; im = canvas(W, H); d = ImageDraw.Draw(im)
    s = S
    # quay railing: two rails and posts every 150 px, along the bottom
    for y in (612, 672):
        d.rectangle([0, y * s, W * s, (y + 9) * s], fill=INK)
    for x in range(30, W, 150):
        d.rectangle([x * s, 600 * s, (x + 16) * s, H * s], fill=INK)
        d.ellipse([(x - 5) * s, 590 * s, (x + 21) * s, 610 * s], fill=INK)
    # two gas lamp posts, close to the lens
    for x in (430, 1880):
        d.rectangle([(x - 14) * s, 120 * s, (x + 14) * s, H * s], fill=INK)
        d.rectangle([(x - 26) * s, 560 * s, (x + 26) * s, H * s], fill=INK)            # base
        d.rectangle([(x - 60) * s, 132 * s, (x + 60) * s, 142 * s], fill=INK)          # cross-arm
        d.polygon([((x - 38) * s, 40 * s), ((x + 38) * s, 40 * s), ((x + 28) * s, 118 * s), ((x - 28) * s, 118 * s)], fill=INK)
        d.polygon([((x - 46) * s, 40 * s), ((x + 46) * s, 40 * s), (x * s, 10 * s)], fill=INK)
        d.polygon([((x - 24) * s, 52 * s), ((x + 24) * s, 52 * s), ((x + 18) * s, 108 * s), ((x - 18) * s, 108 * s)],
                  fill=(255, 196, 110, 255))                                           # the lit glass
    return finish(im, W, H)


def fg_bollards():
    W, H = 2560, 720; im = canvas(W, H); d = ImageDraw.Draw(im); s = S
    d.rectangle([0, 668 * s, W * s, H * s], fill=INK)                                    # quay edge
    for x, sc in ((150, 1.25), (820, 0.95), (1500, 1.15), (2250, 1.0)):
        w, h = 110 * sc, 170 * sc
        top = H - 40 - h
        d.rounded_rectangle([(x - w / 2) * s, (top + 30 * sc) * s, (x + w / 2) * s, (H - 30) * s], radius=int(18 * s), fill=INK)
        d.ellipse([(x - w * 0.78) * s, top * s, (x + w * 0.78) * s, (top + 62 * sc) * s], fill=INK)      # mushroom cap
        d.rectangle([(x - w * 0.62) * s, (H - 70) * s, (x + w * 0.62) * s, (H - 30) * s], fill=INK)
    # a slack mooring rope between the first two bollards
    pts = [(150 + t * 670, 590 + 70 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 40)]
    d.line([(x * s, y * s) for x, y in pts], fill=INK, width=12 * s)
    return finish(im, W, H)


def fg_gantry_iron():
    W, H = 2560, 720; im = canvas(W, H); d = ImageDraw.Draw(im); s = S

    def beam(p0, p1, w):
        d.line([(p0[0] * s, p0[1] * s), (p1[0] * s, p1[1] * s)], fill=INK, width=int(w * s))

    def girder(p0, p1, w=46, n=9):
        ux, uy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L; nx, ny = -uy * w, ux * w
        a0, a1 = p0, p1; b0, b1 = (p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny)
        beam(a0, a1, 14); beam(b0, b1, 14)
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            pa = (a0[0] + (a1[0] - a0[0]) * t0, a0[1] + (a1[1] - a0[1]) * t0)
            pb = (b0[0] + (b1[0] - b0[0]) * t1, b0[1] + (b1[1] - b0[1]) * t1)
            beam(pa, pb, 8)
            beam(pa, (b0[0] + (b1[0] - b0[0]) * t0, b0[1] + (b1[1] - b0[1]) * t0), 7)
        for i in range(n + 1):                                                         # rivets
            t = i / n; x, y = a0[0] + (a1[0] - a0[0]) * t, a0[1] + (a1[1] - a0[1]) * t
            d.ellipse([(x - 9) * s, (y - 9) * s, (x + 9) * s, (y + 9) * s], fill=INK)

    girder((470, 760), (860, -60), 58, 10)          # visible band is x 544-2016 while panning
    girder((1660, -40), (2080, 700), 52, 9)
    girder((-80, 760), (420, -60), 60, 10)
    girder((2200, 760), (2660, 300), 40, 8)
    beam((0, 40), (2560, 40), 26)
    for x in range(120, 2560, 260):                                                    # hanging chain
        for k in range(6):
            d.ellipse([(x - 6) * s, (52 + k * 16) * s, (x + 6) * s, (68 + k * 16) * s], outline=INK, width=4 * s)
    return finish(im, W, H)


def fg_booth_window():
    W, H = 2560, 720; im = canvas(W, H); d = ImageDraw.Draw(im); s = S
    d.rectangle([0, 0, W * s, 70 * s], fill=INK)                                          # lintel
    d.rectangle([0, 640 * s, W * s, H * s], fill=INK)                                     # sill
    for x in (0, 840, 1700, 2490):
        d.rectangle([x * s, 0, (x + 70) * s, H * s], fill=INK)                           # mullions
    for x in (420, 1270, 2100):
        d.rectangle([x * s, 70 * s, (x + 18) * s, 640 * s], fill=INK)
    d.rectangle([0, 340 * s, W * s, 356 * s], fill=INK)                                  # transom bar
    rnd = random.Random(7)
    for _ in range(170):                                                               # rain running down the glass
        x = rnd.uniform(80, 2480); y = rnd.uniform(80, 560); L = rnd.uniform(30, 120)
        pts = [(x + 4 * math.sin(k * 0.7), y + k * L / 8) for k in range(9)]
        d.line([(px * s, py * s) for px, py in pts], fill=(170, 190, 200, 70), width=int(2.5 * s))
        d.ellipse([(x - 3) * s, (y + L - 3) * s, (x + 3) * s, (y + L + 4) * s], fill=(200, 215, 225, 90))
    return finish(im, W, H, blur=1.5)


def do_fg():
    for n, fn in (("fg_lamp_rail", fg_lamp_rail), ("fg_bollards", fg_bollards),
                  ("fg_gantry_iron", fg_gantry_iron), ("fg_booth_window", fg_booth_window)):
        save(fn(), "fg", n + ".png")


# ---------------------------------------------------------------- effect layers
def radial(size, col, power=2.2, alpha=1.0):
    y, x = np.mgrid[0:size, 0:size]; r = np.hypot(x - size / 2, y - size / 2) / (size / 2)
    a = np.clip(1 - r, 0, 1) ** power * 255 * alpha
    arr = np.zeros((size, size, 4), np.uint8); arr[..., 0], arr[..., 1], arr[..., 2] = col; arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def do_fx():
    save(radial(640, (255, 176, 90), 2.0, 0.85), "fx", "lamp_glow.png")
    # distant ferry lamps: a strip of small warm lights on the far water, for parallax
    W, H = 2560, 720; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rnd = random.Random(3)
    g = radial(48, (255, 200, 120), 1.6, 1.0)
    for i in range(26):
        x = int(rnd.uniform(0, W)); y = int(300 + rnd.uniform(-30, 40))
        im.alpha_composite(g, (x - 24, y - 24))
        im.alpha_composite(radial(10, (255, 236, 200), 1.0, 1.0), (x - 5, y - 5))
        for k in range(1, 6):                                                          # broken reflection below
            im.alpha_composite(radial(12, (255, 190, 110), 1.2, 0.5 / k), (x - 6 + rnd.randint(-3, 3), y + 10 + k * 9))
    save(im, "fx", "ferry_lamps.png")
    # water spray particles (used as a SnowBlossom-style burst)
    sp = Image.new("RGBA", (24, 24), (0, 0, 0, 0)); ImageDraw.Draw(sp).ellipse([6, 6, 18, 18], fill=(210, 225, 235, 200))
    save(sp.filter(ImageFilter.GaussianBlur(1.6)), "fx", "spray.png")
    # water line for SP1: dark water with lamp shimmer across 1280
    W, H = 2560, 300; arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (8, 14, 20)
    yy = np.arange(H)[:, None]; arr[..., 3] = np.clip(120 + yy * 0.6, 0, 230).astype(np.uint8)
    im = Image.fromarray(arr, "RGBA"); d = ImageDraw.Draw(im); rnd = random.Random(5)
    for _ in range(260):
        x = rnd.uniform(0, W); y = rnd.uniform(4, H); L = rnd.uniform(10, 60) * (1 + y / H)
        d.line([(x, y), (x + L, y)], fill=(120, 150, 165, int(40 + 60 * (1 - y / H))), width=2)
    d.line([(0, 1), (W, 1)], fill=(150, 175, 185, 120), width=2)
    save(im.filter(ImageFilter.GaussianBlur(0.8)), "fx", "water_line.png")


# ---------------------------------------------------------------- SP1: Crane on a punt
def do_sp1():
    crane = MF.crane("offer")                     # grey coat, hand extended
    cw, ch = crane.size
    W, H = 1500, ch + 260
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx = 760; deck = ch + 60                      # deck line (crane's feet)
    big = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    hull = [(80, deck - 6), (1420, deck - 6), (1480, deck - 40), (1440, deck + 70), (140, deck + 70), (30, deck - 34)]
    d.polygon([(x * 2, y * 2) for x, y in hull], fill=(10, 14, 18, 255))
    d.line([(140 * 2, (deck + 24) * 2), (1430 * 2, (deck + 24) * 2)], fill=(40, 58, 74, 255), width=6)
    d.line([(90 * 2, (deck - 6) * 2), (1420 * 2, (deck - 6) * 2)], fill=MF.WARM + (255,), width=6)   # lit gunwale
    # the punt pole leaning back, and his own lamp on a crook over his head
    d.line([(1290 * 2, (deck + 60) * 2), (1060 * 2, -40 * 2)], fill=(10, 14, 18, 255), width=22)
    px = cx + 250
    d.line([(px * 2, deck * 2), (px * 2, 40 * 2)], fill=(10, 14, 18, 255), width=24)
    lx = cx - 230
    d.arc([(lx * 2), 20 * 2, (px * 2), 200 * 2], 180, 360, fill=(10, 14, 18, 255), width=20)
    d.line([(lx * 2, 110 * 2), (lx * 2, 150 * 2)], fill=(10, 14, 18, 255), width=8)
    d.polygon([((lx - 34) * 2, 150 * 2), ((lx + 34) * 2, 150 * 2), ((lx + 26) * 2, 232 * 2), ((lx - 26) * 2, 232 * 2)], fill=(10, 14, 18, 255))
    d.polygon([((lx - 22) * 2, 160 * 2), ((lx + 22) * 2, 160 * 2), ((lx + 16) * 2, 222 * 2), ((lx - 16) * 2, 222 * 2)], fill=(255, 200, 120, 255))
    im.alpha_composite(big.resize((W, H), Image.LANCZOS))
    glow = radial(520, (255, 176, 90), 2.4, 0.55)
    im.alpha_composite(glow, (lx - 260, 190 - 260))
    im.alpha_composite(crane, (cx - cw // 2, deck - ch))
    im = im.crop(im.getbbox())
    save(im, "fx", "sp1_punt.png")
    # reflection: flipped, darkened, rippled, faded
    r = im.transpose(Image.FLIP_TOP_BOTTOM)
    a = np.array(r).astype(np.float32); h = a.shape[0]
    out = np.zeros_like(a)
    for y in range(h):
        sh = int(9 * math.sin(y * 0.11) + 4 * math.sin(y * 0.37))
        out[y] = np.roll(a[y], sh, axis=0)
    out[..., :3] *= 0.55
    fade = np.clip(1 - np.arange(h) / (h * 0.75), 0, 1)[:, None]
    out[..., 3] *= 0.42 * fade
    for y in range(0, h, 7):                                                           # ripple gaps
        out[y, :, 3] *= 0.35
    save(Image.fromarray(out.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(1.5)), "fx", "sp1_reflect.png")


# ---------------------------------------------------------------- forecast composite
def grey(im, lift=1.0):
    a = np.array(im).astype(np.float32)
    g = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11) * lift
    a[..., 0] = a[..., 1] = a[..., 2] = np.clip(g, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def do_forecast():
    """round 4 (spec iter_04 P5 item 6): the body lies ON the boards (lowest point within 6 px of the board line),
    the lance's shaft and barb inside the frame, Bollard Nine a squat post with a cross-pin and a painted 9."""
    W, H, GY = 1280, 720, 470
    # far plane: the woman with the lance, small, standing beyond the body (separate layer for parallax)
    far = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ione = grey(MF.ione("idle"), 1.6)
    z = 0.27; ione = ione.resize((int(ione.width * z), int(ione.height * z)), Image.LANCZOS)
    top = ione.getbbox()[1]; feet = ione.getbbox()[3]
    fy = max(GY - 70 - feet, 28 - top)                                                  # lance tip >= 28 px from the top
    far.alpha_composite(ione, (900, fy))
    save(far, "fx", "forecast_far.png")
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, y in enumerate(range(GY + 6, GY + 90, 16)):                                  # wet boards (grey)
        d.line([(0, y), (W, y + 2)], fill=(70, 74, 78, 170 - k * 18), width=3)
    d.line([(0, GY), (W, GY + 1)], fill=(96, 100, 104, 200), width=2)                   # the board line
    bx = 300                                                                            # Bollard Nine: squat, domed, a cross-pin
    d.rounded_rectangle([bx - 52, GY - 78, bx + 52, GY + 2], radius=10, fill=(12, 14, 16, 255))
    d.chord([bx - 60, GY - 118, bx + 60, GY - 50], 180, 360, fill=(12, 14, 16, 255))
    d.rectangle([bx - 60, GY - 86, bx + 60, GY - 78], fill=(12, 14, 16, 255))          # the cap's lip
    d.rounded_rectangle([bx - 88, GY - 70, bx + 88, GY - 60], radius=5, fill=(20, 22, 26, 255))    # the cross-pin
    for x in (bx - 88, bx + 82):
        d.line([(x, GY - 69), (x + 6, GY - 69)], fill=(150, 150, 150, 255), width=2)
    d.line([(bx + 52, GY - 56), (bx + 52, GY)], fill=(150, 150, 150, 255), width=2)
    fnt = ImageFont.truetype(os.path.join(MF.ROOT, "game", "fonts", "CormorantGaramond-Bold.ttf"), 52)
    x0, y0, x1, y1 = d.textbbox((0, 0), "9", font=fnt)                                  # centre the glyph on the post face
    d.text((bx - (x0 + x1) / 2, GY - 30 - (y0 + y1) / 2), "9", font=fnt, fill=(196, 188, 164, 255))   # painted 9
    body = grey(MF.sorin_lying(), 1.7)
    z = 0.46; body = body.resize((int(body.width * z), int(body.height * z)), Image.LANCZOS)
    bb = body.getbbox()
    red = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(red)              # the one red accent
    hx = bx + 110
    rd.ellipse([hx - 30, GY - 12, hx + 120, GY + 10], fill=(150, 22, 18, 210))
    rd.polygon([(hx + 110, GY - 6), (hx + 280, GY + 4), (hx + 110, GY + 8)], fill=(150, 22, 18, 170))
    im.alpha_composite(red.filter(ImageFilter.GaussianBlur(2)))
    im.alpha_composite(body, (bx + 70 - bb[0], GY - bb[3] + 2))                         # lowest point on the board line
    save(im, "fx", "forecast_comp.png")


# ---------------------------------------------------------------- cut-ins (1280x240, no text)
def do_cutins():
    W, H = 1280, 240
    def base(col=(10, 14, 19)):
        a = np.zeros((H, W, 4), np.uint8); a[..., :3] = col; a[..., 3] = 245
        im = Image.fromarray(a, "RGBA"); d = ImageDraw.Draw(im)
        d.line([(0, 2), (W, 2)], fill=MF.WARM + (255,), width=4); d.line([(0, H - 3), (W, H - 3)], fill=MF.WARM + (255,), width=4)
        return im, d
    # ione_eyes: a band across the eyes, amber irises, wet hair strands
    im, d = base((14, 18, 22))
    for k in (-1, 1):
        cx = 640 + k * 230
        d.ellipse([cx - 120, 80, cx + 120, 165], fill=(28, 34, 40, 255))
        d.ellipse([cx - 44, 92, cx + 44, 156], fill=(214, 142, 52, 255))
        d.ellipse([cx - 18, 106, cx + 18, 142], fill=(10, 8, 6, 255))
        d.ellipse([cx + 8, 100, cx + 22, 114], fill=(255, 240, 210, 255))
        d.arc([cx - 130, 50, cx + 130, 150], 200, 340, fill=(6, 8, 10, 255), width=14)
    for x in range(0, W, 46):
        d.line([(x, 0), (x + 30, 70)], fill=(6, 8, 10, 255), width=10)
    save(im, "cutins", "ione_eyes.png")
    # hand_glass: a hand flat against booth glass, rain beads
    im, d = base((22, 30, 38)); cx = 640
    d.rounded_rectangle([cx - 90, 60, cx + 90, 240], radius=40, fill=(8, 10, 12, 255))
    for i, a in enumerate((-30, -12, 6, 24)):
        x = cx - 70 + i * 46; d.rounded_rectangle([x, 10 + abs(a), x + 34, 110], radius=17, fill=(8, 10, 12, 255))
    d.rounded_rectangle([cx + 80, 110, cx + 180, 150], radius=18, fill=(8, 10, 12, 255))
    rnd = random.Random(2)
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(10, 230); d.ellipse([x - 4, y - 4, x + 4, y + 6], fill=(170, 195, 210, 150))
    save(im, "cutins", "hand_glass.png")
    # wrist: a wrist with the tally mark (four strokes and a slash) in dull red
    im, d = base(); d.rounded_rectangle([0, 70, W, 180], radius=50, fill=(30, 34, 38, 255))
    d.rectangle([0, 60, 300, 190], fill=(8, 10, 12, 255))
    for i in range(4):
        x = 560 + i * 34; d.line([(x, 92), (x + 6, 158)], fill=(180, 50, 44, 255), width=9)
    d.line([(540, 150), (700, 98)], fill=(180, 50, 44, 255), width=9)
    save(im, "cutins", "wrist.png")
    # lance_barb: the barbed head on a diagonal, brass collar
    im, d = base(); d.line([(0, 200), (900, 100)], fill=(8, 10, 12, 255), width=22)
    d.polygon([(1180, 64), (900, 70), (880, 130), (920, 124)], fill=(8, 10, 12, 255))
    d.polygon([(960, 116), (840, 160), (900, 108)], fill=(8, 10, 12, 255))
    d.polygon([(820, 102), (860, 98), (866, 128), (826, 132)], fill=MF.BRASS + (255,))
    d.line([(900, 70), (1180, 64)], fill=MF.WARM + (255,), width=4)
    save(im, "cutins", "lance_barb.png")
    # crane_hands: grey gloved hands offering a coin across the frame
    im, d = base((18, 22, 26)); g = (86, 93, 99, 255)
    d.rounded_rectangle([200, 120, 760, 200], radius=36, fill=g)
    d.rounded_rectangle([700, 96, 900, 196], radius=40, fill=g)
    for i in range(4):
        d.rounded_rectangle([880, 100 + i * 24, 990 - i * 10, 120 + i * 24], radius=10, fill=g)
    d.ellipse([930, 70, 990, 104], fill=(232, 196, 120, 255))
    save(im, "cutins", "crane_hands.png")
    # watch_0311: the cheap watch, hands at 03:12
    im, d = base(); cx, cy, r = 640, 120, 96
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=(60, 64, 68, 255))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 206, 186, 255))
    for k in range(12):
        a = math.radians(k * 30); d.line([(cx + math.sin(a) * r * 0.82, cy - math.cos(a) * r * 0.82), (cx + math.sin(a) * r * 0.95, cy - math.cos(a) * r * 0.95)], fill=(20, 20, 20, 255), width=4)
    hm = math.radians((3 + 12 / 60) * 30); mm = math.radians(12 * 6)
    d.line([(cx, cy), (cx + math.sin(hm) * r * 0.5, cy - math.cos(hm) * r * 0.5)], fill=(10, 10, 10, 255), width=8)
    d.line([(cx, cy), (cx + math.sin(mm) * r * 0.8, cy - math.cos(mm) * r * 0.8)], fill=(10, 10, 10, 255), width=5)
    d.line([(cx - 60, cy - 70), (cx + 40, cy + 50)], fill=(150, 150, 150, 160), width=2)          # the scratch
    d.rectangle([0, cy - 30, cx - r - 14, cy + 30], fill=(30, 26, 22, 255)); d.rectangle([cx + r + 14, cy - 30, W, cy + 30], fill=(30, 26, 22, 255))
    save(im, "cutins", "watch_0311.png")
    # warm_coin: a coin in a palm, lamp-warm
    im, d = base((20, 16, 12)); d.ellipse([440, 40, 840, 300], fill=(40, 30, 24, 255))
    d.ellipse([560, 80, 720, 200], fill=(232, 182, 96, 255)); d.ellipse([584, 102, 696, 178], outline=(150, 100, 40, 255), width=5)
    im.alpha_composite(radial(240, (255, 190, 100), 2.0, 0.5), (520, 20))
    save(im, "cutins", "warm_coin.png")
