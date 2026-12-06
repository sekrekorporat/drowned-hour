"""THE DROWNED HOUR · character figures, cut-ins and foreground layers ("lamplit paper-cut"), round 2.
Own procedural art (no source images). Spec: loop/iter_02/spec.md Package 1 + 2.

Every figure is built from a jointed skeleton (pose = limb angles) plus costume shapes, drawn at 3x and downsampled.
Body: near-black blue (#0d141c +- 10) cut-out; warm rim (#eeb25a, 3-6 px) on the lamp side, cool rim (#5a96aa at
45 %, 2-3 px) on the other; interior detail strokes (seams, buttons, cuffs) slightly lighter; <= 3 accents.
Crane is the only grey figure.

  python3 tools/art/make_fig.py            # everything: sprites, cut-ins, foreground layers, forecast image
  python3 tools/art/make_fig.py sprites    # one group: sprites | cutins | fg | forecast
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
G = os.path.join(ROOT, "game", "images")
S = 3                                   # supersampling
BODY = (13, 20, 28)                     # #0d141c
DETAIL = (40, 58, 74)
GREY = (86, 93, 99)                     # Crane's greatcoat: the only grey figure
GREY_DETAIL = (58, 63, 68)
WARM = (238, 178, 90)                   # #eeb25a
COOL = (90, 150, 170)                   # #5a96aa (drawn at 45 %)
BRASS = (201, 160, 84)


def rot(a):
    a = math.radians(a)
    return math.sin(a), math.cos(a)


class Fig:
    """A figure on a 3x canvas. Coordinates given in final px; origin = feet centre, y down (feet at y=0)."""

    def __init__(self, H, head_frac=1 / 7.1, W=900, top_extra=0, build=1.0):
        self.H, self.hh, self.build = H, H * head_frac, build
        self.top = H + 60 + top_extra
        self.W = W
        self.top = int(self.top); self.cw, self.ch = int(W * S), int((self.top + 40) * S)
        self.mask = Image.new("L", (self.cw, self.ch), 0)
        self.det = Image.new("L", (self.cw, self.ch), 0)       # detail strokes
        self.acc = Image.new("RGBA", (self.cw, self.ch), (0, 0, 0, 0))
        self.m = ImageDraw.Draw(self.mask)
        self.d = ImageDraw.Draw(self.det)
        self.a = ImageDraw.Draw(self.acc)

    # coordinate transform: final px (x right of feet centre, y up from feet) -> canvas px
    def P(self, x, y):
        return ((self.W / 2 + x) * S, (self.top - y) * S)

    def poly(self, pts, layer="m", fill=255):
        dr = {"m": self.m, "d": self.d}[layer]
        dr.polygon([self.P(*p) for p in pts], fill=fill)

    def circ(self, c, r, layer="m", fill=255, ry=None):
        x, y = self.P(*c); ry = r if ry is None else ry
        dr = {"m": self.m, "d": self.d}[layer]
        dr.ellipse([x - r * S, y - ry * S, x + r * S, y + ry * S], fill=fill)

    def limb(self, p0, p1, w0, w1, layer="m"):
        (x0, y0), (x1, y1) = p0, p1
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        self.poly([(x0 + nx * w0 / 2, y0 + ny * w0 / 2), (x1 + nx * w1 / 2, y1 + ny * w1 / 2),
                   (x1 - nx * w1 / 2, y1 - ny * w1 / 2), (x0 - nx * w0 / 2, y0 - ny * w0 / 2)], layer)
        self.circ(p0, w0 / 2, layer); self.circ(p1, w1 / 2, layer)

    def line(self, pts, w, layer="d", fill=255):
        dr = {"m": self.m, "d": self.d}[layer]
        dr.line([self.P(*p) for p in pts], fill=fill, width=max(1, int(w * S)), joint="curve")

    def accent(self, kind, c, r, col, ry=None, w=None, pts=None):
        if kind == "dot":
            x, y = self.P(*c); ry = r if ry is None else ry
            self.a.ellipse([x - r * S, y - ry * S, x + r * S, y + ry * S], fill=col)
        elif kind == "line":
            self.a.line([self.P(*p) for p in pts], fill=col, width=max(1, int(w * S)), joint="curve")
        elif kind == "poly":
            self.a.polygon([self.P(*p) for p in pts], fill=col)

    # ---------------------------------------------------------------- skeleton
    def skeleton(self, pose):
        H, hh, b = self.H, self.hh, self.build
        drop = pose.get("drop", 0); lean = pose.get("lean", 0)
        J = {}
        hip_y = H * (0.50 if self.hh < H / 6 else 0.44) - drop
        J["hip"] = (lean * 0.35, hip_y)
        J["neck"] = (lean, H - hh * 1.12 - drop)
        J["head"] = (lean + pose.get("tilt", 0), H - hh * 0.52 - drop)
        sw, hw = hh * 0.76 * b, hh * 0.56 * b
        J["shL"], J["shR"] = (J["neck"][0] - sw, J["neck"][1] - hh * 0.30), (J["neck"][0] + sw, J["neck"][1] - hh * 0.30)
        J["hipL"], J["hipR"] = (J["hip"][0] - hw, hip_y), (J["hip"][0] + hw, hip_y)
        ua, fa, th, sh = H * 0.185, H * 0.165, H * 0.245, H * 0.225
        if self.hh >= H / 6:                # child / small figure: shorter limbs
            ua, fa, th, sh = H * 0.17, H * 0.15, H * 0.215, H * 0.20
        for s, k in (("L", -1), ("R", 1)):
            a1, a2 = pose.get("arm" + s, (8 * k, 4 * k))
            e = (J["sh" + s][0] + ua * rot(a1)[0], J["sh" + s][1] - ua * rot(a1)[1])
            hnd = (e[0] + fa * rot(a2)[0], e[1] - fa * rot(a2)[1])
            J["elb" + s], J["hand" + s] = e, hnd
            t1, t2 = pose.get("leg" + s, (3 * k, 1 * k))
            kn = (J["hip" + s][0] + th * rot(t1)[0], J["hip" + s][1] - th * rot(t1)[1])
            an = (kn[0] + sh * rot(t2)[0], kn[1] - sh * rot(t2)[1])
            J["knee" + s], J["ank" + s] = kn, an
        self.J = J
        return J

    # ---------------------------------------------------------------- generic body
    def body(self, pose, coat_hem=0.30, coat_flare=1.25, sleeve=1.0, skirt=False, arms_front=True):
        J = self.skeleton(pose); H, hh = self.H, self.hh
        lw0, lw1 = H * 0.060 * self.build, H * 0.036
        for s, k in (("L", -1), ("R", 1)):          # legs + boots
            self.limb(J["hip" + s], J["knee" + s], lw0, lw0 * 0.8)
            self.limb(J["knee" + s], J["ank" + s], lw0 * 0.8, lw1)
            ax, ay = J["ank" + s]; fd = pose.get("foot" + s, k)
            self.poly([(ax - lw1 * 0.6, ay + 6), (ax + lw1 * 0.6, ay + 6), (ax + fd * H * 0.07, ay - H * 0.02),
                       (ax - fd * H * 0.02, ay - H * 0.02)])
        # torso
        shL, shR, hL, hR = J["shL"], J["shR"], J["hipL"], J["hipR"]
        nk = J["neck"]; wy = (shL[1] + hL[1]) / 2 + hh * 0.2
        self.poly([(nk[0] - hh * 0.24, nk[1] + hh * 0.05), (nk[0] + hh * 0.24, nk[1] + hh * 0.05), shR,
                   ((shR[0] + hR[0]) / 2 - hh * 0.06, wy), (hR[0] + hh * 0.06, hR[1]), (hL[0] - hh * 0.06, hL[1]),
                   ((shL[0] + hL[0]) / 2 + hh * 0.06, wy), shL])
        self.limb((nk[0], nk[1] + hh * 0.05), (J["head"][0], J["head"][1] - hh * 0.3), hh * 0.30, hh * 0.26)
        # coat: from the shoulders to the hem, flaring
        if coat_hem is not None:
            hem_y = H * coat_hem - pose.get("drop", 0) * 0.6
            cx = J["hip"][0] + pose.get("coat_swing", 0)
            half = (hR[0] - hL[0]) / 2 * coat_flare + hh * 0.25
            self.poly([shL, shR, (hR[0] + hh * 0.15, hR[1] + hh * 0.3), (cx + half + pose.get("hem_kick", 0), hem_y),
                       (cx - half + pose.get("hem_kick", 0) * 0.4, hem_y), (hL[0] - hh * 0.15, hL[1] + hh * 0.3)])
        self.arms(sleeve)
        # head
        self.circ(J["head"], hh * 0.40, ry=hh * 0.5)
        return J

    def arms(self, sleeve=1.0):
        J, H = self.J, self.H
        w0, w1 = H * 0.050 * sleeve * self.build, H * 0.038 * sleeve
        for s in ("L", "R"):
            self.limb(J["sh" + s], J["elb" + s], w0, w0 * 0.9)
            self.limb(J["elb" + s], J["hand" + s], w0 * 0.9, w1)
            self.circ(J["hand" + s], H * 0.021)

    # ---------------------------------------------------------------- detail helpers
    def buttons(self, n, x0, y0, y1, r=4.5):
        for i in range(n):
            self.circ((x0, y0 + (y1 - y0) * i / max(1, n - 1)), r, layer="d")

    def cuff(self, s, w=None):
        J, H = self.J, self.H
        e, h = J["elb" + s], J["hand" + s]
        t = 0.80; c = (e[0] + (h[0] - e[0]) * t, e[1] + (h[1] - e[1]) * t)
        dx, dy = h[0] - e[0], h[1] - e[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L; w = w or H * 0.03
        self.line([(c[0] + nx * w, c[1] + ny * w), (c[0] - nx * w, c[1] - ny * w)], 3)

    def eyes(self, col, sep=None, y=None, r=4.2, ry=None, shut=False):
        J, hh = self.J, self.hh
        hx, hy = J["head"]; sep = sep or hh * 0.15; y = hy + hh * 0.02 if y is None else y
        for k in (-1, 1):
            if shut:
                self.accent("line", None, None, col, w=2.4, pts=[(hx + k * sep - r * 1.4, y), (hx + k * sep + r * 1.4, y)])
            else:
                self.accent("dot", (hx + k * sep, y), r * 1.25, col, ry=ry or r * 0.7)

    # ---------------------------------------------------------------- render
    def render(self, base=BODY, detail=DETAIL, light="L", warm_w=5, cool_w=2.5, glow=None):
        bb = self.mask.getbbox(); pad = 40 * S
        bx0, by0 = max(0, bb[0] - pad), max(0, bb[1] - pad); bx1, by1 = min(self.cw, bb[2] + pad), min(self.ch, bb[3] + pad)
        box = (bx0, by0, bx1, by1)
        M = np.array(self.mask.crop(box)) > 127
        Dm = (np.array(self.det.crop(box)) > 127) & M
        h, w = M.shape
        img = np.zeros((h, w, 4), np.uint8)
        xs = np.nonzero(M.any(0))[0]; x0, x1 = xs.min(), xs.max()
        gx = (np.arange(w) - x0) / max(1, x1 - x0)
        if light == "R": gx = 1 - gx
        grad = ((1 - np.clip(gx, 0, 1)) * 10 - 4).astype(np.int16)
        for c in range(3):
            col = np.clip(base[c] + grad, 0, 255).astype(np.uint8)[None, :]
            img[..., c] = np.where(M, col, 0)
            img[..., c] = np.where(Dm, detail[c], img[..., c])
        img[..., 3] = M * 255
        def shifted(m, dx, dy):
            o = np.zeros_like(m)
            ys0, ys1 = max(0, dy), h + min(0, dy); xs0, xs1 = max(0, dx), w + min(0, dx)
            o[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
            return o
        sgn = 1 if light == "L" else -1
        ww, cw_ = int(warm_w * S), int(cool_w * S)
        warm = M & ~shifted(M, sgn * ww, int(ww * 0.55))
        cool = M & ~shifted(M, -sgn * cw_, 0) & ~warm
        for c in range(3):
            img[..., c] = np.where(warm, WARM[c], img[..., c])
            img[..., c] = np.where(cool, (img[..., c] * 0.55 + COOL[c] * 0.45).astype(np.uint8), img[..., c])
        im = Image.fromarray(img, "RGBA")
        im.alpha_composite(self.acc.crop(box))
        if glow:
            gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
            (gx_, gy_), r, colr = glow
            x, y = self.P(gx_, gy_); x -= bx0; y -= by0
            gd.ellipse([x - r * S, y - r * S, x + r * S, y + r * S], fill=colr + (90,))
            gl = gl.filter(ImageFilter.GaussianBlur(r * S * 0.45))
            im = Image.alpha_composite(gl, im)
        im = im.resize((w // S, h // S), Image.LANCZOS)
        a = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
        # keep the feet line as the bottom edge (sprites are shown bottom-aligned)
        feet = int((self.top * S - by0) / S) + 1
        return im.crop((max(0, a[0] - 10), max(0, a[1] - 10), min(im.width, a[2] + 10), min(im.height, max(a[3], feet))))


# ====================================================================== characters
H_AD = 940


def ione(pose="idle"):
    P = {"idle": dict(armL=(10, 2), armR=(-14, -150), legL=(-3, -1), legR=(5, 2), tilt=-3),
         "guard": dict(armL=(-60, -95), armR=(-25, -88), legL=(-16, -4), legR=(14, 6), drop=24, lean=-18, coat_swing=-10, hem_kick=-20),
         "lunge": dict(armL=(-78, -92), armR=(-48, -96), legL=(-40, 4), legR=(34, 48), drop=120, lean=-70, tilt=-10,
                       coat_swing=35, hem_kick=70, footL=-1)}[pose]
    f = Fig(H_AD, top_extra=560 if pose == "idle" else 120, W=2400 if pose != "idle" else 1100)
    J = f.body(P, coat_hem=0.12 if pose == "idle" else 0.18, coat_flare=1.45)
    hh = f.hh; hx, hy = J["head"]
    # bob: hair cap to the jaw, a straight fringe
    f.poly([(hx - hh * 0.50, hy + hh * 0.05), (hx - hh * 0.44, hy + hh * 0.42), (hx, hy + hh * 0.56),
            (hx + hh * 0.44, hy + hh * 0.42), (hx + hh * 0.50, hy + hh * 0.05), (hx + hh * 0.50, hy - hh * 0.36),
            (hx - hh * 0.50, hy - hh * 0.36)])
    # high collar of the ferry coat
    f.poly([(J["neck"][0] - hh * 0.35, J["neck"][1] - hh * 0.1), (J["neck"][0] - hh * 0.30, J["neck"][1] + hh * 0.35),
            (J["neck"][0] + hh * 0.30, J["neck"][1] + hh * 0.35), (J["neck"][0] + hh * 0.35, J["neck"][1] - hh * 0.1)])
    # the whaler's lance, 8 ft (1.45 x her height), barbed head
    L = H_AD * 1.45
    if pose == "idle":                      # held like a staff: butt by her boot, head high over her own
        g = J["handR"]; d = rot(-6)
        p0 = (g[0] - d[0] * L * 0.48, g[1] - d[1] * L * 0.48); p1 = (g[0] + d[0] * L * 0.52, g[1] + d[1] * L * 0.52)
    else:                                   # levelled at the enemy on her left
        d = rot(-98 if pose == "guard" else -102)
        p0 = (J["handR"][0] - d[0] * L * 0.30, J["handR"][1] - d[1] * L * 0.30)
        p1 = (p0[0] + d[0] * L, p0[1] + d[1] * L)
    f.line([p0, p1], 7 if pose == "idle" else 11, layer="m")
    ux, uy = p1[0] - p0[0], p1[1] - p0[1]; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n; nx, ny = -uy, ux
    tip = (p1[0] + ux * 70, p1[1] + uy * 70)
    f.poly([tip, (p1[0] + nx * 16, p1[1] + ny * 16), (p1[0] - ux * 10, p1[1] - uy * 10), (p1[0] - nx * 16, p1[1] - ny * 16)])
    bb = (p1[0] - ux * 6 + nx * 14, p1[1] - uy * 6 + ny * 14)          # the barb: a hook back toward the shaft
    f.poly([bb, (p1[0] - ux * 52 + nx * 34, p1[1] - uy * 52 + ny * 34), (p1[0] - ux * 30 + nx * 6, p1[1] - uy * 30 + ny * 6)])
    f.accent("poly", None, None, BRASS + (255,), pts=[(p1[0] - ux * 30 + nx * 9, p1[1] - uy * 30 + ny * 9),
             (p1[0] - ux * 30 - nx * 9, p1[1] - uy * 30 - ny * 9), (p1[0] - ux * 44 - nx * 9, p1[1] - uy * 44 - ny * 9),
             (p1[0] - ux * 44 + nx * 9, p1[1] - uy * 44 + ny * 9)])
    # details: coat seam, belt, 5 buttons, cuffs, pocket flaps, collar edge, boot straps
    nk = J["neck"]; hip = J["hip"]
    f.line([(nk[0] + 8, nk[1] - hh * 0.3), (hip[0] + 12, H_AD * 0.15)], 3)
    f.line([(J["hipL"][0] - 6, J["hip"][1] + 26), (J["hipR"][0] + 6, J["hip"][1] + 26)], 4)
    f.buttons(5, nk[0] - 18, nk[1] - hh * 0.45, hip[1] + 60)
    f.cuff("L"); f.cuff("R")
    for k in (-1, 1):
        f.line([(hip[0] + k * hh * 0.25, hip[1] - 50), (hip[0] + k * hh * 0.62, hip[1] - 56)], 3)
        f.line([(J["ank" + ("L" if k < 0 else "R")][0] - 14, J["ank" + ("L" if k < 0 else "R")][1] + 40),
                (J["ank" + ("L" if k < 0 else "R")][0] + 14, J["ank" + ("L" if k < 0 else "R")][1] + 44)], 3)
    f.line([(nk[0] - hh * 0.30, nk[1] + hh * 0.3), (nk[0] + hh * 0.30, nk[1] + hh * 0.3)], 2.5)
    f.accent("dot", (J["hip"][0] + 4, J["hip"][1] + 26), 9, BRASS + (255,), ry=7)   # buckle
    f.eyes((226, 92, 60, 255))                                                        # Unclocked: ember eyes
    return f.render(light="L")


def tamsin(pose="idle"):
    P = {"idle": dict(armL=(12, 4), armR=(-20, -40), legL=(-4, -1), legR=(4, 2)),
         "lean": dict(armL=(25, 60), armR=(-15, -30), lean=46, tilt=14, legL=(-6, -2), legR=(8, 3)),
         "arms": dict(armL=(-25, 80), armR=(25, -80), legL=(-6, -2), legR=(6, 2), tilt=-4)}[pose]
    f = Fig(H_AD * 0.95, W=1000)
    J = f.body(P, coat_hem=0.42, coat_flare=1.10, sleeve=0.95)
    hh = f.hh; hx, hy = J["head"]
    # flat cap with a peak
    f.poly([(hx - hh * 0.46, hy + hh * 0.18), (hx - hh * 0.40, hy + hh * 0.48), (hx + hh * 0.30, hy + hh * 0.52),
            (hx + hh * 0.48, hy + hh * 0.22), (hx + hh * 0.80, hy + hh * 0.12), (hx + hh * 0.46, hy + hh * 0.08)])
    # hair tail at the back
    f.poly([(hx - hh * 0.38, hy + hh * 0.05), (hx - hh * 0.62, hy - hh * 0.45), (hx - hh * 0.30, hy - hh * 0.30)])
    # satchel on a strap across the body, bag at the left hip
    sh = J["shR"]; hp = J["hipL"]
    f.line([sh, (hp[0] - 10, hp[1] + 30)], 9, layer="m")
    f.poly([(hp[0] - 70, hp[1] + 40), (hp[0] + 40, hp[1] + 40), (hp[0] + 34, hp[1] - 60), (hp[0] - 64, hp[1] - 60)])
    f.line([(hp[0] - 66, hp[1] + 10), (hp[0] + 36, hp[1] + 10)], 3)
    f.accent("dot", (hp[0] - 15, hp[1] - 2), 7, BRASS + (255,))                       # satchel buckle
    # scarf: the green accent, wrapped and one long end
    nk = J["neck"]
    f.accent("poly", None, None, (64, 132, 92, 255), pts=[(nk[0] - hh * 0.36, nk[1] + hh * 0.1), (nk[0] + hh * 0.36, nk[1] + hh * 0.1),
             (nk[0] + hh * 0.38, nk[1] - hh * 0.22), (nk[0] + hh * 0.22, nk[1] - hh * 1.45), (nk[0] + hh * 0.02, nk[1] - hh * 1.40),
             (nk[0] + hh * 0.08, nk[1] - hh * 0.28), (nk[0] - hh * 0.38, nk[1] - hh * 0.2)])
    # details
    f.buttons(4, nk[0] - 14, nk[1] - hh * 0.5, J["hip"][1] + 20)
    f.cuff("L"); f.cuff("R")
    f.line([(J["hipL"][0], J["hip"][1] - 90), (J["hipL"][0] + 40, J["hip"][1] - 92)], 3)
    f.line([(J["hipR"][0] - 40, J["hip"][1] - 92), (J["hipR"][0], J["hip"][1] - 90)], 3)
    for s in ("L", "R"):
        k = J["knee" + s]; f.line([(k[0] - 16, k[1]), (k[0] + 16, k[1] + 2)], 3)
    f.line([(hx - hh * 0.40, hy + hh * 0.30), (hx + hh * 0.40, hy + hh * 0.34)], 2.5)  # cap band
    f.eyes((216, 170, 120, 255))
    return f.render(light="L")


def crane(pose="idle"):
    P = {"idle": dict(armL=(6, 0), armR=(-4, -10), legL=(-3, -1), legR=(3, 1)),
         "offer": dict(armL=(6, 0), armR=(-60, -100), legL=(-3, -1), legR=(5, 2), tilt=6, lean=8),
         "tip": dict(armL=(6, 0), armR=(-150, -205), legL=(-3, -1), legR=(4, 2), tilt=8),
         # round 4: standing on the bridge parapet, feet apart in the wind, punch held up in the right hand
         "bridge": dict(armL=(8, 2), armR=(-40, -70), legL=(-9, -3), legR=(9, 3), tilt=-4)}[pose]
    f = Fig(H_AD * 1.03, W=1100, top_extra=300 if pose == "tip" else 120)
    J = f.body(P, coat_hem=0.10, coat_flare=1.55)
    hh = f.hh; hx, hy = J["head"]
    # cape collar of the greatcoat (a short shoulder cape)
    nk = J["neck"]
    f.poly([(J["shL"][0] - hh * 0.35, J["shL"][1] - hh * 0.9), (J["shL"][0] - hh * 0.1, nk[1] + hh * 0.25),
            (J["shR"][0] + hh * 0.1, nk[1] + hh * 0.25), (J["shR"][0] + hh * 0.35, J["shR"][1] - hh * 0.9)])
    # tall hat (tipped in "tip": raised in the right hand)
    # round 4 (spec iter_04 P5 item 2): the bust's top hat on every Crane sprite: a tall charcoal crown (1.2 heads),
    # a lighter band, a brim curled up at both ends; drawn into the silhouette (rims) and again as a dark inset accent
    def top_hat(bx, by, up=1):
        """bx, by = centre of the brim's underside; up=1 crown upward."""
        hat_c, band_c = (34, 37, 40, 255), (58, 62, 66, 255)
        brim = [(bx - hh * 0.82, by + up * hh * 0.13), (bx - hh * 0.70, by + up * hh * 0.04), (bx - hh * 0.40, by),
                (bx + hh * 0.40, by), (bx + hh * 0.70, by + up * hh * 0.04), (bx + hh * 0.82, by + up * hh * 0.13),
                (bx + hh * 0.62, by + up * hh * 0.12), (bx - hh * 0.62, by + up * hh * 0.12)]
        crown = [(bx - hh * 0.45, by + up * hh * 0.08), (bx + hh * 0.45, by + up * hh * 0.08),
                 (bx + hh * 0.41, by + up * hh * 1.30), (bx + hh * 0.36, by + up * hh * 1.34),
                 (bx - hh * 0.36, by + up * hh * 1.34), (bx - hh * 0.41, by + up * hh * 1.30)]
        f.poly(brim); f.poly(crown)
        ins = lambda pts, d: [(x + (d if x < bx else -d), y - up * d * 0.6) for x, y in pts]
        f.accent("poly", None, 0, hat_c, pts=ins(crown, 4)[:4] + [(bx + hh * 0.32, by + up * hh * 1.30), (bx - hh * 0.32, by + up * hh * 1.30)])
        f.accent("poly", None, 0, hat_c, pts=[(bx - hh * 0.76, by + up * hh * 0.11), (bx - hh * 0.40, by + up * hh * 0.03),
                                              (bx + hh * 0.40, by + up * hh * 0.03), (bx + hh * 0.76, by + up * hh * 0.11),
                                              (bx + hh * 0.42, by + up * hh * 0.10), (bx - hh * 0.42, by + up * hh * 0.10)])
        f.accent("poly", None, 0, band_c, pts=[(bx - hh * 0.42, by + up * hh * 0.14), (bx + hh * 0.42, by + up * hh * 0.14),
                                               (bx + hh * 0.415, by + up * hh * 0.30), (bx - hh * 0.415, by + up * hh * 0.30)])
    if pose == "tip":
        c = J["handR"]
        top_hat(c[0], c[1] + 10)
        f.poly([(hx - hh * 0.42, hy + hh * 0.2), (hx + hh * 0.42, hy + hh * 0.2), (hx + hh * 0.3, hy + hh * 0.52), (hx - hh * 0.3, hy + hh * 0.52)])
    else:
        top_hat(hx, hy + hh * 0.26)
        # the brim's shadow over the upper face (as on the bust)
        f.accent("poly", None, 0, (22, 24, 28, 200), pts=[(hx - hh * 0.36, hy + hh * 0.24), (hx + hh * 0.36, hy + hh * 0.24),
                                                         (hx + hh * 0.34, hy - hh * 0.02), (hx - hh * 0.34, hy - hh * 0.02)])
    # cane in the left hand, silver head (accent)
    c = J["handL"]
    f.line([(c[0] - 6, c[1] + 30), (c[0] - 20, 6)], 8, layer="m")
    f.accent("dot", (c[0] - 4, c[1] + 34), 12, (200, 205, 210, 255))
    # gloves: palm-up hand in "offer"
    if pose == "offer":
        h = J["handR"]
        f.poly([(h[0] - 10, h[1] + 6), (h[0] + 52, h[1] + 14), (h[0] + 56, h[1] + 4), (h[0] + 4, h[1] - 12)])
    if pose == "bridge":                                   # the ticket punch (silver) held up, a ticket in it
        h = J["handR"]
        f.poly([(h[0] - 8, h[1] - 4), (h[0] + 34, h[1] + 34), (h[0] + 44, h[1] + 26), (h[0] + 4, h[1] - 14)])
        f.accent("poly", None, 0, (200, 205, 210, 255), pts=[(h[0] + 22, h[1] + 20), (h[0] + 46, h[1] + 44), (h[0] + 52, h[1] + 36), (h[0] + 30, h[1] + 12)])
        f.accent("poly", None, 0, (226, 210, 160, 255), pts=[(h[0] + 44, h[1] + 40), (h[0] + 76, h[1] + 52), (h[0] + 72, h[1] + 64), (h[0] + 40, h[1] + 52)])
    # details: double row of buttons, cape edge, cuffs, back seam, pocket flaps
    f.buttons(5, nk[0] - 22, nk[1] - hh * 0.9, J["hip"][1] - 10, r=5)
    f.buttons(5, nk[0] + 22, nk[1] - hh * 0.9, J["hip"][1] - 10, r=5)
    f.line([(J["shL"][0] - hh * 0.2, J["shL"][1] - hh * 0.75), (J["shR"][0] + hh * 0.2, J["shR"][1] - hh * 0.75)], 3)
    f.cuff("L"); f.cuff("R")
    for k in (-1, 1):
        f.line([(J["hip"][0] + k * hh * 0.35, J["hip"][1] - 40), (J["hip"][0] + k * hh * 0.75, J["hip"][1] - 44)], 3)
    f.line([(J["hip"][0], J["hip"][1] - 120), (J["hip"][0] + 6, f.H * 0.12)], 3)
    f.eyes((228, 232, 236, 255), r=3.6)
    return f.render(base=GREY, detail=GREY_DETAIL, light="L")


def ruth(pose="idle"):
    P = {"idle": dict(armL=(10, 2), armR=(-30, -95), legL=(-5, -2), legR=(5, 2)),
         "write": dict(armL=(-30, 70), armR=(-40, -105), legL=(-5, -2), legR=(5, 2), tilt=6)}[pose]
    f = Fig(H_AD * 0.97, W=1000, build=1.18)
    J = f.body(P, coat_hem=0.22, coat_flare=1.35, sleeve=1.1)
    hh = f.hh; hx, hy = J["head"]
    # sou'wester: wide sloping brim, longer at the back
    f.poly([(hx - hh * 0.95, hy - hh * 0.05), (hx - hh * 0.45, hy + hh * 0.30), (hx - hh * 0.30, hy + hh * 0.56),
            (hx + hh * 0.30, hy + hh * 0.56), (hx + hh * 0.45, hy + hh * 0.30), (hx + hh * 0.80, hy + hh * 0.12)])
    # notebook in the right hand (and pencil in "write")
    h = J["handR"]
    f.poly([(h[0] - 30, h[1] - 6), (h[0] + 40, h[1] - 6), (h[0] + 40, h[1] + 52), (h[0] - 30, h[1] + 52)])
    f.accent("poly", None, None, (226, 214, 180, 255), pts=[(h[0] - 24, h[1] + 2), (h[0] + 34, h[1] + 2), (h[0] + 34, h[1] + 44), (h[0] - 24, h[1] + 44)])
    # brass hand-bell at the belt (accent)
    hp = J["hipR"]
    f.poly([(hp[0] - 6, hp[1] + 10), (hp[0] + 22, hp[1] + 10), (hp[0] + 30, hp[1] - 30), (hp[0] - 14, hp[1] - 30)])
    f.accent("dot", (hp[0] + 8, hp[1] - 22), 12, BRASS + (255,), ry=8)
    # oilskin seams (vertical panels), belt, cuffs, toggles
    nk = J["neck"]
    for k in (-1, 1):
        f.line([(nk[0] + k * hh * 0.45, nk[1] - hh * 0.6), (nk[0] + k * hh * 0.7, f.H * 0.26)], 3)
    f.line([(J["hipL"][0] - 10, J["hip"][1] + 18), (J["hipR"][0] + 10, J["hip"][1] + 18)], 4)
    for i in range(4):
        f.line([(nk[0] - 12, nk[1] - hh * (0.6 + i * 0.55)), (nk[0] + 12, nk[1] - hh * (0.6 + i * 0.55))], 4)
    f.cuff("L"); f.cuff("R")
    f.eyes((182, 196, 204, 255))
    return f.render(light="L")


def wren(expr="deadpan"):
    P = dict(armL=(-12, -60), armR=(8, 4), legL=(-3, -1), legR=(3, 1), tilt=-5 if expr == "deadpan" else 6)
    f = Fig(H_AD * 0.70, head_frac=1 / 6.0, W=900, top_extra=80)
    J = f.body(P, coat_hem=0.06, coat_flare=1.45, sleeve=1.3)       # oversized coat: hem near the floor, big sleeves
    hh = f.hh; hx, hy = J["head"]
    # damp hair falling to the shoulders
    f.poly([(hx - hh * 0.46, hy + hh * 0.30), (hx - hh * 0.62, hy - hh * 0.95), (hx - hh * 0.2, hy - hh * 0.7),
            (hx + hh * 0.2, hy - hh * 0.7), (hx + hh * 0.62, hy - hh * 0.95), (hx + hh * 0.46, hy + hh * 0.30)])
    # turned-up collar much too big for her
    nk = J["neck"]
    f.poly([(nk[0] - hh * 0.50, nk[1] + hh * 0.18), (nk[0] - hh * 0.62, nk[1] - hh * 0.35), (nk[0] + hh * 0.62, nk[1] - hh * 0.35),
            (nk[0] + hh * 0.50, nk[1] + hh * 0.18)])
    # lantern held out on the left: frame in the mask, glass as the accent
    h = J["handL"]
    f.line([(h[0], h[1]), (h[0], h[1] - 30)], 3, layer="m")
    lx, ly = h[0], h[1] - 30
    f.poly([(lx - 24, ly), (lx + 24, ly), (lx + 30, ly - 70), (lx - 30, ly - 70)])
    f.accent("poly", None, None, (255, 207, 122, 255), pts=[(lx - 17, ly - 8), (lx + 17, ly - 8), (lx + 21, ly - 62), (lx - 21, ly - 62)])
    # details: coat folds, big buttons, rolled cuffs, hem patch
    f.buttons(3, nk[0] - 10, nk[1] - hh * 0.8, J["hip"][1] - 40, r=6)
    for k in (-1, 1):
        f.line([(J["hip"][0] + k * hh * 0.5, J["hip"][1] - 30), (J["hip"][0] + k * hh * 0.9, f.H * 0.10)], 3)
    f.cuff("L", w=f.H * 0.05); f.cuff("R", w=f.H * 0.05)
    f.line([(J["hip"][0] - 30, f.H * 0.16), (J["hip"][0] + 26, f.H * 0.16)], 3)
    f.line([(J["hip"][0] - 20, f.H * 0.30), (J["hip"][0] + 20, f.H * 0.30)], 3)
    pale = (214, 236, 250, 255)
    if expr == "deadpan":
        f.eyes(pale, r=4.4, ry=1.8)                                  # half-lidded
        f.accent("line", None, None, pale, w=2.2, pts=[(hx - 12, hy - hh * 0.26), (hx + 12, hy - hh * 0.26)])
    else:
        f.eyes(pale, r=4.4, ry=4.4)
        f.accent("line", None, None, pale, w=2.2, pts=[(hx - 16, hy - hh * 0.22), (hx, hy - hh * 0.30), (hx + 16, hy - hh * 0.22)])
        for k in (-1, 1):
            f.accent("line", None, None, pale, w=2, pts=[(hx + k * hh * 0.08, hy + hh * 0.13), (hx + k * hh * 0.24, hy + hh * 0.19)])
    return f.render(light="L", glow=((lx, ly - 35), 90, (255, 190, 100)))


def pell(pose="idle"):
    P = {"idle": dict(armL=(-38, 40), armR=(38, -40), legL=(-7, -3), legR=(7, 3)),     # hands on hips
         "point": dict(armL=(-38, 40), armR=(-95, -88), legL=(-4, -1), legR=(6, 2), lean=-8)}[pose]
    f = Fig(H_AD * 1.0, W=1100, build=1.28)
    J = f.body(P, coat_hem=0.30, coat_flare=1.2, sleeve=1.1)
    hh = f.hh; hx, hy = J["head"]
    # peaked harbourmaster's cap
    f.poly([(hx - hh * 0.52, hy + hh * 0.24), (hx + hh * 0.52, hy + hh * 0.24), (hx + hh * 0.62, hy + hh * 0.52),
            (hx - hh * 0.62, hy + hh * 0.52)])
    f.poly([(hx - hh * 0.45, hy + hh * 0.24), (hx + hh * 0.66, hy + hh * 0.20), (hx + hh * 0.70, hy + hh * 0.12), (hx - hh * 0.30, hy + hh * 0.16)])
    # epaulettes, beard
    for s in ("shL", "shR"):
        x, y = J[s]; f.poly([(x - 30, y + 10), (x + 30, y + 10), (x + 26, y - 14), (x - 26, y - 14)])
    f.poly([(hx - hh * 0.36, hy - hh * 0.05), (hx + hh * 0.36, hy - hh * 0.05), (hx + hh * 0.2, hy - hh * 0.62), (hx - hh * 0.2, hy - hh * 0.62)])
    nk = J["neck"]
    f.buttons(4, nk[0] - 26, nk[1] - hh * 0.6, J["hip"][1] + 10, r=5.5)
    f.buttons(4, nk[0] + 26, nk[1] - hh * 0.6, J["hip"][1] + 10, r=5.5)
    f.cuff("L"); f.cuff("R")
    f.line([(J["hipL"][0] - 14, J["hip"][1] + 30), (J["hipR"][0] + 14, J["hip"][1] + 30)], 4)
    # watch chain: brass arc across the waistcoat (accent) + cap badge
    f.accent("line", None, None, BRASS + (255,), w=3.2, pts=[(nk[0] - 30, J["hip"][1] + 80), (nk[0], J["hip"][1] + 55), (nk[0] + 40, J["hip"][1] + 80)])
    f.accent("dot", (nk[0] + 40, J["hip"][1] + 80), 8, BRASS + (255,))
    f.accent("dot", (hx, hy + hh * 0.38), 7, BRASS + (255,))
    f.eyes((196, 206, 214, 255), r=3.8)
    return f.render(light="L")


def abena(pose="idle"):
    P = {"idle": dict(armL=(12, 3), armR=(-40, -110), legL=(-3, -1), legR=(3, 1)),
         "ladle": dict(armL=(30, 85), armR=(-70, -135), legL=(-3, -1), legR=(3, 1), tilt=-6)}[pose]
    f = Fig(H_AD * 0.92, W=1000, build=1.2)
    J = f.body(P, coat_hem=0.03, coat_flare=2.15, sleeve=1.0)       # long, wide skirt
    hh = f.hh; hx, hy = J["head"]
    # head wrap, tall at the back
    f.poly([(hx - hh * 0.46, hy + hh * 0.05), (hx - hh * 0.55, hy + hh * 0.55), (hx - hh * 0.05, hy + hh * 0.95),
            (hx + hh * 0.40, hy + hh * 0.70), (hx + hh * 0.46, hy + hh * 0.05)])
    # ladle in the right hand
    h = J["handR"]
    f.line([(h[0], h[1]), (h[0] + 30, h[1] + 120)], 6, layer="m")
    f.circ((h[0] + 36, h[1] + 132), 20)
    # apron (detail outline), pocket, wrap band, cuffs, skirt folds
    nk = J["neck"]
    f.line([(J["hipL"][0] + 10, J["hip"][1] + 120), (J["hipL"][0] + 4, f.H * 0.12), (J["hipR"][0] - 4, f.H * 0.12),
            (J["hipR"][0] - 10, J["hip"][1] + 120), (J["hipL"][0] + 10, J["hip"][1] + 120)], 3)
    f.line([(J["hip"][0] - 40, J["hip"][1] - 60), (J["hip"][0] + 40, J["hip"][1] - 60)], 3)
    f.line([(J["hipL"][0] - 20, J["hip"][1] + 10), (J["hipR"][0] + 20, J["hip"][1] + 10)], 4)
    f.cuff("L"); f.cuff("R")
    for k in (-1, 1):
        f.line([(J["hip"][0] + k * hh * 0.9, f.H * 0.32), (J["hip"][0] + k * hh * 1.2, f.H * 0.06)], 3)
    f.line([(hx - hh * 0.5, hy + hh * 0.35), (hx + hh * 0.45, hy + hh * 0.45)], 3)
    f.accent("poly", None, None, (190, 96, 58, 255), pts=[(hx - hh * 0.5, hy + hh * 0.42), (hx + hh * 0.45, hy + hh * 0.52),
             (hx + hh * 0.44, hy + hh * 0.62), (hx - hh * 0.52, hy + hh * 0.52)])          # wrap stripe
    f.eyes((222, 186, 140, 255))
    return f.render(light="L", glow=((h[0] + 36, h[1] + 132), 50, (255, 180, 110)) if pose == "ladle" else None)


def pim(pose="idle"):
    P = {"idle": dict(armL=(10, 4), armR=(-10, -4), legL=(-4, -1), legR=(4, 1)),
         "point": dict(armL=(10, 4), armR=(-100, -95), legL=(-5, -1), legR=(6, 2), tilt=-8)}[pose]
    f = Fig(H_AD * 0.58, head_frac=1 / 5.0, W=800)
    J = f.body(P, coat_hem=0.40, coat_flare=1.15)
    hh = f.hh; hx, hy = J["head"]
    f.poly([(hx - hh * 0.46, hy + hh * 0.20), (hx - hh * 0.3, hy + hh * 0.56), (hx + hh * 0.36, hy + hh * 0.56),
            (hx + hh * 0.75, hy + hh * 0.22)])                                            # oversized cap
    f.buttons(3, J["neck"][0] - 8, J["neck"][1] - hh * 0.5, J["hip"][1] + 10, r=4)
    f.cuff("L"); f.cuff("R")
    for s in ("L", "R"):
        k = J["knee" + s]; f.line([(k[0] - 12, k[1]), (k[0] + 12, k[1])], 3)
    f.line([(hx - hh * 0.4, hy + hh * 0.32), (hx + hh * 0.4, hy + hh * 0.34)], 2.5)
    f.line([(J["hipL"][0], J["hip"][1] + 20), (J["hipR"][0], J["hip"][1] + 20)], 3)
    f.eyes((226, 214, 190, 255), r=4.6)
    # the warm coin (accent) in the hand
    f.accent("dot", J["handL"], 9, BRASS + (255,))
    return f.render(light="L")


def linus(pose="idle"):
    P = {"idle": dict(armL=(-25, -95), armR=(-35, -110), legL=(-4, -1), legR=(4, 1), lean=10),
         "lean": dict(armL=(10, 4), armR=(-45, -120), legL=(-2, 6), legR=(10, 3), lean=60, tilt=10)}[pose]
    f = Fig(H_AD * 1.0, W=1100, build=0.9)
    J = f.body(P, coat_hem=0.25, coat_flare=1.15)
    hh = f.hh; hx, hy = J["head"]
    # wide-brimmed hat ("rain running off the brim")
    f.poly([(hx - hh * 0.95, hy + hh * 0.22), (hx + hh * 0.95, hy + hh * 0.30), (hx + hh * 0.5, hy + hh * 0.40),
            (hx + hh * 0.40, hy + hh * 0.82), (hx - hh * 0.42, hy + hh * 0.78), (hx - hh * 0.52, hy + hh * 0.36)])
    f.line([(hx - hh * 0.45, hy + hh * 0.5), (hx + hh * 0.45, hy + hh * 0.52)], 5)
    # notebook open in both hands
    h = J["handL"]
    f.poly([(h[0] - 10, h[1] - 10), (h[0] + 70, h[1] - 4), (h[0] + 70, h[1] + 44), (h[0] - 10, h[1] + 38)])
    f.accent("poly", None, None, (226, 214, 180, 255), pts=[(h[0] - 4, h[1] - 3), (h[0] + 64, h[1] + 3), (h[0] + 64, h[1] + 37), (h[0] - 4, h[1] + 31)])
    nk = J["neck"]
    f.buttons(3, nk[0] - 12, nk[1] - hh * 0.8, J["hip"][1] + 10)
    f.cuff("L"); f.cuff("R")
    f.line([(nk[0] - hh * 0.3, nk[1] - hh * 0.2), (nk[0] - 6, nk[1] - hh * 1.2)], 3)
    f.line([(nk[0] + hh * 0.3, nk[1] - hh * 0.2), (nk[0] + 6, nk[1] - hh * 1.2)], 3)
    for k in (-1, 1):
        f.line([(J["hip"][0] + k * hh * 0.3, J["hip"][1] - 40), (J["hip"][0] + k * hh * 0.65, J["hip"][1] - 42)], 3)
    f.accent("dot", (nk[0] + 30, nk[1] - hh * 0.5), 6, (230, 230, 230, 255))              # press card in the band
    f.eyes((206, 200, 186, 255), r=3.6)
    return f.render(light="L")


def tallied(kind="courier", pose="idle"):
    """The 3 Tallied: courier (satchel), cabman (whip), constable (cape + helmet). Wrist mark = the only accent."""
    if pose == "fall":
        P = dict(armL=(-140, -100), armR=(120, 160), legL=(-30, 10), legR=(50, 80), lean=-120, drop=200, tilt=-30)
    else:
        P = {"courier": dict(armL=(-20, -100), armR=(-30, -60), legL=(-6, -2), legR=(8, 3)),
             "cabman": dict(armL=(10, 4), armR=(115, 150), legL=(-5, -1), legR=(5, 2)),
             "constable": dict(armL=(14, 40), armR=(-14, -40), legL=(-4, -1), legR=(4, 1)),
             # round 5 (spec iter_05 P5 item 5): Crane's two dockers in the market, eyes shut, one hand out
             "docker_a": dict(armL=(6, 10), armR=(78, 92), legL=(-7, -2), legR=(7, 3)),
             "docker_b": dict(armL=(-74, -88), armR=(-8, -14), legL=(-9, -3), legR=(6, 2))}[kind]
    big = kind in ("constable", "docker_a", "docker_b")
    f = Fig(H_AD * (0.98 if not big else 1.02), W=1300, build=1.0 if not big else (1.15 if kind == "constable" else 1.22))
    J = f.body(P, coat_hem={"courier": 0.45, "cabman": 0.15, "constable": 0.30, "docker_a": 0.62, "docker_b": 0.58}[kind],
               coat_flare={"courier": 1.0, "cabman": 1.5, "constable": 1.2, "docker_a": 1.0, "docker_b": 1.05}[kind])
    hh = f.hh; hx, hy = J["head"]; nk = J["neck"]
    if kind == "courier":
        f.poly([(hx - hh * 0.45, hy + hh * 0.18), (hx - hh * 0.35, hy + hh * 0.52), (hx + hh * 0.35, hy + hh * 0.52), (hx + hh * 0.70, hy + hh * 0.20)])
        hp = J["hipR"]; f.line([J["shL"], hp], 9, layer="m")
        f.poly([(hp[0] - 30, hp[1] + 50), (hp[0] + 80, hp[1] + 50), (hp[0] + 74, hp[1] - 50), (hp[0] - 26, hp[1] - 50)])
        f.line([(hp[0] - 26, hp[1] + 20), (hp[0] + 76, hp[1] + 20)], 3)
    elif kind == "cabman":
        f.poly([(hx - hh * 0.62, hy + hh * 0.28), (hx + hh * 0.62, hy + hh * 0.28), (hx + hh * 0.42, hy + hh * 0.36),
                (hx + hh * 0.45, hy + hh * 1.10), (hx - hh * 0.45, hy + hh * 1.10), (hx - hh * 0.42, hy + hh * 0.36)])
        f.poly([(J["shL"][0] - hh * 0.5, J["shL"][1] - hh * 1.2), (J["shL"][0], nk[1] + hh * 0.2), (J["shR"][0], nk[1] + hh * 0.2), (J["shR"][0] + hh * 0.5, J["shR"][1] - hh * 1.2)])
        h = J["handR"]; f.line([h, (h[0] + 40, h[1] + 200), (h[0] + 150, h[1] + 260), (h[0] + 280, h[1] + 200)], 4, layer="m")
    elif kind == "docker_a":                                   # flat cap with a peak, a sack hook at the belt
        f.poly([(hx - hh * 0.50, hy + hh * 0.16), (hx - hh * 0.42, hy + hh * 0.50), (hx + hh * 0.42, hy + hh * 0.52), (hx + hh * 0.80, hy + hh * 0.30), (hx + hh * 0.50, hy + hh * 0.16)])
        hp = J["hipL"]; f.line([(hp[0] - 10, hp[1] - 10), (hp[0] - 24, hp[1] + 60), (hp[0] - 4, hp[1] + 80)], 6, layer="m")
    elif kind == "docker_b":                                   # bare head, knotted neckerchief, a coil of rope over the shoulder
        f.poly([(nk[0] - hh * 0.35, nk[1] + hh * 0.05), (nk[0] + hh * 0.35, nk[1] + hh * 0.05), (nk[0] + hh * 0.1, nk[1] - hh * 0.55), (nk[0] - hh * 0.1, nk[1] - hh * 0.55)])
        s_ = J["shR"]; f.line([(s_[0] - 40, s_[1] + 20), (s_[0] + 30, s_[1] - 20), (s_[0] + 60, s_[1] - 140), (s_[0] + 20, s_[1] - 180), (s_[0] - 30, s_[1] - 120), (s_[0] - 40, s_[1] + 20)], 10, layer="m")
    else:
        f.poly([(hx - hh * 0.46, hy + hh * 0.20), (hx - hh * 0.40, hy + hh * 0.75), (hx, hy + hh * 1.05),
                (hx + hh * 0.40, hy + hh * 0.75), (hx + hh * 0.46, hy + hh * 0.20)])            # dome helmet
        f.poly([(J["shL"][0] - hh * 0.7, J["hip"][1] + 40), (J["shL"][0], nk[1] + hh * 0.1), (J["shR"][0], nk[1] + hh * 0.1), (J["shR"][0] + hh * 0.7, J["hip"][1] + 40)])
        f.line([(hx - hh * 0.4, hy + hh * 0.28), (hx + hh * 0.4, hy + hh * 0.28)], 3)
    f.buttons(4, nk[0] - 10, nk[1] - hh * 0.6, J["hip"][1] + 10)
    f.cuff("L"); f.cuff("R")
    for s in ("L", "R"):
        k = J["knee" + s]; f.line([(k[0] - 14, k[1]), (k[0] + 14, k[1])], 3)
    f.line([(J["hipL"][0], J["hip"][1] + 20), (J["hipR"][0], J["hip"][1] + 20)], 3)
    f.line([(nk[0] - hh * 0.25, nk[1] - hh * 0.1), (nk[0] + hh * 0.25, nk[1] - hh * 0.1)], 3)
    # wrist mark: a tally of four strokes and a slash, the dull red of the Tally
    h = J["handL"]
    f.accent("line", None, None, (180, 50, 44, 255), w=3, pts=[(h[0] - 14, h[1] + 30), (h[0] + 14, h[1] + 42)])
    f.eyes((150, 170, 176, 200), r=3.4, shut=(pose == "fall" or kind.startswith("docker")))
    return f.render(light="L")


def sorin_lying():
    """Forecast: Sorin's body by Bollard Nine (the ferry-clerk coat), lying on his side."""
    f = Fig(H_AD, W=1500)
    # round 4: limbs laid along the body so the whole figure rests on the boards (was splayed, read as floating)
    J = f.body(dict(armL=(-2, -4), armR=(3, 6), legL=(-1, -2), legR=(2, 6)), coat_hem=0.35, coat_flare=1.15)
    hh = f.hh; hx, hy = J["head"]
    f.poly([(hx - hh * 0.46, hy + hh * 0.2), (hx - hh * 0.36, hy + hh * 0.5), (hx + hh * 0.42, hy + hh * 0.5), (hx + hh * 0.75, hy + hh * 0.22)])  # clerk's cap
    f.buttons(4, J["neck"][0] - 10, J["neck"][1] - hh * 0.6, J["hip"][1] + 10)
    f.cuff("L"); f.cuff("R")
    f.line([(J["hipL"][0], J["hip"][1] + 20), (J["hipR"][0], J["hip"][1] + 20)], 3)
    for s_ in ("L", "R"):
        k = J["knee" + s_]; f.line([(k[0] - 14, k[1]), (k[0] + 14, k[1])], 3)
    nk = J["neck"]; f.line([(nk[0] - hh * 0.25, nk[1] - hh * 0.1), (nk[0] + hh * 0.25, nk[1] - hh * 0.1)], 3)
    f.eyes((150, 170, 176, 200), r=3.4, shut=True)
    im = f.render(light="L", warm_w=3)
    return im.rotate(90, expand=True, resample=Image.BICUBIC)


# ====================================================================== output
SPRITES = {
    "ione": lambda: ione("idle"), "ione_guard": lambda: ione("guard"), "ione_lunge": lambda: ione("lunge"),
    "tamsin": lambda: tamsin("idle"), "tamsin_lean": lambda: tamsin("lean"), "tamsin_arms": lambda: tamsin("arms"),
    "crane": lambda: crane("idle"), "crane_offer": lambda: crane("offer"), "crane_tip": lambda: crane("tip"),
    "crane_bridge": lambda: crane("bridge"),
    "ruth": lambda: ruth("idle"), "ruth_write": lambda: ruth("write"),
    "wren": lambda: wren("deadpan"), "wren_delight": lambda: wren("delight"),
    "pell": lambda: pell("idle"), "pell_point": lambda: pell("point"),
    "abena": lambda: abena("idle"), "abena_ladle": lambda: abena("ladle"),
    "pim": lambda: pim("idle"), "pim_point": lambda: pim("point"),
    "linus": lambda: linus("idle"), "linus_lean": lambda: linus("lean"),
    "courier": lambda: tallied("courier"), "cabman": lambda: tallied("cabman"), "constable": lambda: tallied("constable"),
    "courier_fall": lambda: tallied("courier", "fall"),
    "sorin_lying": sorin_lying,
}


def do_sprites(names=None):
    out = os.path.join(G, "sprites"); os.makedirs(out, exist_ok=True)
    for n, fn in SPRITES.items():
        if names and n not in names: continue
        im = fn(); im.save(os.path.join(out, n + ".png"), optimize=True)
        print("sprite", n, im.size)


if __name__ == "__main__":
    groups = sys.argv[1:] or ["sprites", "cutins", "fg", "forecast"]
    for g in groups:
        if g == "sprites": do_sprites()
        elif g in SPRITES: do_sprites([g])
        else:
            try:
                import make_fig_scenes as SC
            except ImportError:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import make_fig_scenes as SC
            getattr(SC, "do_" + g)()
