"""THE DROWNED HOUR · bust figures for the closer camera (round 3, SIDE A, spec iter_03 Package 5 item 1).

Own procedural drawing (no source images, no AI, nothing traced). Same "lamplit paper-cut" palette as the round 2
figures (tools/art/make_fig.py): near-black blue cut-outs, a warm rim (#eeb25a) on the lamp side, a cool rim on the
other, <= 3 accents per figure. Closer and rounder than round 2: every outline is built from Bezier curves
(skull, jaw, shoulders, hair, brims) and every face has drawn eyes (lid, iris, pupil, one light), brows and a mouth.

Canvas 800x900 (transparent PNG), crown to waist, cut flat at the bottom edge; head chin-to-crown >= 300 px.
The head geometry is written into the PNG (text chunk "dh_head" = crown_y,chin_y,cx) for tools/art/bust_check.py,
which re-measures it from the pixels.

  python3 tools/art/make_bust.py            # all 10 busts -> game/images/bust/*.png + art_src/sheet3_bust.jpg
  python3 tools/art/make_bust.py ione tamsin
"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, PngImagePlugin

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "game", "images", "bust")
S = 3                                     # supersampling
W, H = 800, 900
BODY = (13, 20, 28)                       # #0d141c, as make_fig.py
DETAIL = (40, 58, 74)
GREY = (86, 93, 99)                       # Crane: the only grey figure
GREY_DETAIL = (60, 66, 71)
WARM = (238, 178, 90)                     # #eeb25a
COOL = (90, 150, 170)                     # #5a96aa
BRASS = (201, 160, 84)
INK = (8, 10, 13)
FADE = 100                                # bottom fade height (round 4)
RECKON = (127, 224, 160)                  # #7fe0a0, reckoning light
VIOLET = (138, 92, 186)                   # the Exchange's accent (Hester)


# ------------------------------------------------------------------ curves
def bez(p0, c1, c2, p1, n=24):
    out = []
    for i in range(1, n + 1):
        t = i / n; u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p1[0],
                    u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p1[1]))
    return out


def path(start, *segs):
    """segs: (x, y) for a straight line or ((c1), (c2), (p)) for a cubic curve."""
    pts = [start]; cur = start
    for s in segs:
        if isinstance(s[0], (int, float)):
            pts.append(s); cur = s
        else:
            pts += bez(cur, s[0], s[1], s[2]); cur = s[2]
    return pts


def mirror(pts, cx):
    """right half (top centre -> bottom centre) -> closed outline (both halves)."""
    return pts + [(2 * cx - x, y) for x, y in reversed(pts)]


class Bust:
    def __init__(self, light="L"):
        self.light = light
        self.sgn = 1 if light == "L" else -1
        self.order = []                           # region names, bottom -> top
        self.reg = {}                             # name -> (L image, colour)
        self.det = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.fx = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        self.dd = ImageDraw.Draw(self.det)
        self.fd = ImageDraw.Draw(self.fx)
        self.face_name = "face"
        self.head = None

    @staticmethod
    def P(p):
        return (p[0] * S, p[1] * S)

    def region(self, name, colour):
        if name not in self.reg:
            self.reg[name] = (Image.new("L", (W * S, H * S), 0), colour)
            self.order.append(name)
        return self.reg[name][0]

    def shape(self, name, pts, colour=None, fill=255):
        im = self.region(name, colour)
        ImageDraw.Draw(im).polygon([self.P(p) for p in pts], fill=fill)

    def ellipse(self, name, c, rx, ry, colour=None, fill=255):
        im = self.region(name, colour)
        ImageDraw.Draw(im).ellipse([(c[0] - rx) * S, (c[1] - ry) * S, (c[0] + rx) * S, (c[1] + ry) * S], fill=fill)

    def stroke(self, name, pts, w, colour=None):
        im = self.region(name, colour)
        ImageDraw.Draw(im).line([self.P(p) for p in pts], fill=255, width=int(w * S), joint="curve")
        for p in (pts[0], pts[-1]):
            x, y = self.P(p); r = w * S / 2
            ImageDraw.Draw(im).ellipse([x - r, y - r, x + r, y + r], fill=255)

    def line(self, pts, w, col, layer="det"):
        d = self.dd if layer == "det" else self.fd
        d.line([self.P(p) for p in pts], fill=col, width=max(1, int(w * S)), joint="curve")

    def poly(self, pts, col, layer="fx"):
        d = self.dd if layer == "det" else self.fd
        d.polygon([self.P(p) for p in pts], fill=col)

    def dot(self, c, r, col, ry=None, layer="fx"):
        d = self.dd if layer == "det" else self.fd
        ry = r if ry is None else ry
        d.ellipse([(c[0] - r) * S, (c[1] - ry) * S, (c[0] + r) * S, (c[1] + ry) * S], fill=col)

    def taper(self, pts, w0, w1, col, layer="fx"):
        """a stroke that thins from w0 to w1 (brows, hair strands, folds)."""
        n = len(pts); L = []; R = []
        for i, (x, y) in enumerate(pts):
            a = pts[min(i + 1, n - 1)]; b = pts[max(i - 1, 0)]
            dx, dy = a[0] - b[0], a[1] - b[1]; d = math.hypot(dx, dy) or 1
            w = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
            L.append((x - dy / d * w, y + dx / d * w)); R.append((x + dy / d * w, y - dx / d * w))
        self.poly(L + R[::-1], col, layer)

    # -------------------------------------------------------------- anatomy
    def skull(self, cx, y0, HH, hw, jaw=0.78, chin=0.25, cheek=1.0):
        """outline of the head (crown at y0, chin at y0+HH); returns the point list and stores geometry."""
        right = path((cx, y0),
                     ((cx + hw * 0.62, y0), (cx + hw, y0 + HH * 0.17), (cx + hw, y0 + HH * 0.40)),
                     ((cx + hw * cheek, y0 + HH * 0.58), (cx + hw * (jaw + 0.14), y0 + HH * 0.71), (cx + hw * jaw, y0 + HH * 0.81)),
                     ((cx + hw * (jaw - 0.18), y0 + HH * 0.92), (cx + hw * chin, y0 + HH), (cx, y0 + HH)))
        self.head = dict(cx=cx, y0=y0, HH=HH, hw=hw)
        return mirror(right, cx)

    def torso(self, cx, y_nb, sw, slope=60, neck_w=48, drop=0, swL=None, slopeL=None, shift=0):
        """shoulders + chest to the bottom edge; y_nb = base of the neck, sw = half shoulder width (image right side),
        swL/slopeL = the image-left side when the figure is asymmetric (turned, one shoulder raised); shift moves the
        chest sideways under the head (a body turned a little)."""
        def half(k, sw_, sl_):
            c = cx + shift
            return path((cx, y_nb - 6), (cx + k * neck_w, y_nb - 6),
                        ((cx + k * (neck_w + 60), y_nb + 6), (c + k * sw_ * 0.72, y_nb + sl_ * 0.45), (c + k * sw_ * 0.90, y_nb + sl_)),
                        ((c + k * sw_ * 1.00, y_nb + sl_ + 22), (c + k * sw_ * 1.02, y_nb + sl_ + 90), (c + k * sw_ * 0.99, y_nb + sl_ + 170 + drop)),
                        (c + k * sw_ * 0.95, H + 2), (cx, H + 2))
        r = half(1, sw, slope); l = half(-1, swL or sw, slopeL if slopeL is not None else slope)
        return r + list(reversed(l))

    def eye(self, c, ew, eh, iris, sclera, lid=INK, open_=1.0, low=0.0, look=0.0, side=1, glow=None, iris_r=None):
        """lid, iris, pupil, one light. open_ < 1 = half-lidded, low > 0 = lower lid raised (smile/squint).
        side = +1 for the eye on the image's right (outer corner to the right)."""
        x, y = c
        inner, outer = (x - side * ew / 2, y + eh * 0.10), (x + side * ew / 2, y - eh * 0.06)
        top_h = eh * open_; bot_h = eh * 0.55 * (1 - low)
        up = bez(inner, (inner[0] + side * ew * 0.18, y - top_h * 1.05), (outer[0] - side * ew * 0.22, y - top_h * 1.0), outer)
        dn = bez(outer, (outer[0] - side * ew * 0.20, y + bot_h), (inner[0] + side * ew * 0.22, y + bot_h), inner)
        alm = [inner] + up + dn
        # the eye itself on its own small canvas, clipped by the almond
        box = (int((x - ew) * S), int((y - eh * 2) * S), int((x + ew) * S), int((y + eh * 2) * S))
        bw, bh = box[2] - box[0], box[3] - box[1]
        ey = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ed = ImageDraw.Draw(ey)
        loc = lambda p: (p[0] * S - box[0], p[1] * S - box[1])
        ed.polygon([loc(p) for p in alm], fill=sclera + (255,))
        ir = (iris_r or eh * 0.62) * S
        ix, iy = loc((x + look * ew * 0.18, y + eh * 0.05))
        if glow:
            g = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([ix - ir * 1.6, iy - ir * 1.6, ix + ir * 1.6, iy + ir * 1.6], fill=glow + (200,))
            ey = Image.alpha_composite(ey, g.filter(ImageFilter.GaussianBlur(ir * 0.5))); ed = ImageDraw.Draw(ey)
        ed.ellipse([ix - ir, iy - ir, ix + ir, iy + ir], fill=iris + (255,))
        ed.ellipse([ix - ir * 0.72, iy - ir * 0.72, ix + ir * 0.72, iy + ir * 0.72], outline=tuple(max(0, v - 60) for v in iris) + (255,), width=max(1, int(ir * 0.12)))
        pr = ir * 0.46
        ed.ellipse([ix - pr, iy - pr, ix + pr, iy + pr], fill=(8, 6, 6, 255))
        lx, ly, lr = ix - self.sgn * ir * 0.38, iy - ir * 0.40, ir * 0.24
        ed.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(255, 242, 214, 255))
        m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).polygon([loc(p) for p in alm], fill=255)
        ey.putalpha(Image.fromarray(np.minimum(np.array(ey.getchannel("A")), np.array(m))))
        self.fx.alpha_composite(ey, (box[0], box[1]))
        # upper lid: a thick dark line that runs past the outer corner (the lash line), crease above it
        self.taper([inner] + up + [(outer[0] + side * ew * 0.10, outer[1] - eh * 0.06)], eh * 0.20, eh * 0.30, lid + (255,))
        crease = bez((inner[0] + side * ew * 0.12, inner[1] - top_h * 0.75), (x - side * ew * 0.1, y - top_h * 1.55),
                     (x + side * ew * 0.25, y - top_h * 1.5), (outer[0] - side * ew * 0.02, outer[1] - top_h * 0.75), 12)
        self.taper(crease, eh * 0.05, eh * 0.10, lid + (150,))
        lowline = bez((outer[0] - side * ew * 0.08, outer[1] + eh * 0.12), (outer[0] - side * ew * 0.3, y + bot_h * 0.95),
                      (inner[0] + side * ew * 0.35, y + bot_h * 0.95), (inner[0] + side * ew * 0.12, inner[1] + eh * 0.05), 12)
        self.taper(lowline, eh * 0.09, eh * 0.04, lid + (170,))
        return alm

    def brow(self, c, bw, angle, col, th=14, arch=6, side=1):
        """angle > 0 = the inner end lower (stern/angry); < 0 = raised inner end (worried)."""
        x, y = c
        inner = (x - side * bw / 2, y + angle)
        outer = (x + side * bw / 2, y - angle * 0.3 + 4)
        mid = (x + side * bw * 0.05, y - arch)
        pts = bez(inner, ((inner[0] + mid[0]) / 2, mid[1]), ((outer[0] + mid[0]) / 2, mid[1]), outer, 16)
        self.taper([inner] + pts, th, th * 0.35, col + (255,))

    def mouth(self, c, mw, curve, col, lip=None, th=5, open_=0.0, teeth=None, fangs=None, skew=0.0):
        x, y = c
        l, r = (x - mw / 2, y - curve + skew), (x + mw / 2, y - curve - skew)
        upper = bez(l, (x - mw * 0.2, y + curve * 0.4), (x + mw * 0.2, y + curve * 0.4), r, 18)
        if open_ > 0:
            lower = bez(r, (x + mw * 0.25, y + open_ + curve * 0.3), (x - mw * 0.25, y + open_ + curve * 0.3), l, 18)
            self.poly([l] + upper + lower, (20, 10, 12, 255))
            if teeth:
                band = bez(l, (x - mw * 0.2, y + curve * 0.4 + open_ * 0.42), (x + mw * 0.2, y + curve * 0.4 + open_ * 0.42), r, 18)
                self.poly([l] + upper + band[::-1], teeth + (255,))
            if fangs:
                for k in (-1, 1):
                    fx = x + k * mw * 0.26; fy = y + curve * 0.25
                    self.poly([(fx - 5, fy - 1), (fx + 5, fy - 1), (fx + k * 1.5, fy + open_ * 0.85)], fangs + (255,))
            self.taper([l] + upper, th * 0.7, th * 0.7, col + (255,))
        else:
            self.taper([l] + upper, th * 0.6, th, col + (255,))
        if lip:
            lw = mw * 0.34
            self.taper(bez((x - lw / 2, y + 12 + open_), (x - lw / 4, y + 16 + open_), (x + lw / 4, y + 16 + open_), (x + lw / 2, y + 12 + open_), 10),
                       3, 1.5, lip + (150,))

    def nose(self, c, L, col_hi, col_sh):
        x, y = c; s = self.sgn
        # lamp-side highlight down the bridge, shadow under the tip on the far side
        self.taper(bez((x - s * 4, y - L), (x - s * 7, y - L * 0.6), (x - s * 9, y - L * 0.25), (x - s * 6, y), 10), 2, 4, col_hi + (170,))
        self.taper(bez((x - s * 14, y + 6), (x - s * 4, y + 12), (x + s * 6, y + 12), (x + s * 16, y + 4), 10), 3.5, 2, col_sh + (230,))

    # -------------------------------------------------------------- render
    def render(self, meta):
        names = self.order
        A = {n: np.array(self.reg[n][0]) > 127 for n in names}
        M = np.zeros((H * S, W * S), bool)
        top = np.full((H * S, W * S), -1, np.int16)
        for i, n in enumerate(names):
            M |= A[n]; top[A[n]] = i
        img = np.zeros((H * S, W * S, 4), np.float32)
        xs = np.nonzero(M.any(0))[0]; x0, x1 = xs.min(), xs.max()
        gx = (np.arange(W * S) - x0) / max(1, x1 - x0)
        if self.light == "R": gx = 1 - gx
        grad = ((1 - np.clip(gx, 0, 1)) * 12 - 5)[None, :]
        gy = np.linspace(4, -6, H * S)[:, None]                   # a little darker toward the waist
        for i, n in enumerate(names):
            col = self.reg[n][1]
            if col is None: continue
            vis = top == i
            g = grad + gy
            if n == self.face_name or n.startswith("skin"):
                g = grad * 2.4 + gy                               # faces: rounder light
            for c in range(3):
                img[..., c] = np.where(vis, np.clip(col[c] + g, 0, 255), img[..., c])
        img[..., 3] = M * 255
        # detail strokes (clipped to the figure)
        det = np.array(self.det).astype(np.float32); a = det[..., 3:4] / 255 * M[..., None]
        img[..., :3] = img[..., :3] * (1 - a) + det[..., :3] * a

        def shifted(m, dx, dy):
            o = np.zeros_like(m); h, w = m.shape
            ys0, ys1 = max(0, dy), h + min(0, dy); xs0, xs1 = max(0, dx), w + min(0, dx)
            o[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
            return o
        s = self.sgn
        ww, cw = 7 * S, 3 * S
        warm = M & ~shifted(M, s * ww, int(ww * 0.5))
        cool = M & ~shifted(M, -s * cw, 0) & ~warm
        # inner rims: the lamp side of the face against hair/collar, and of the hair against the background
        fi = names.index(self.face_name) if self.face_name in names else None
        if fi is not None:
            Fv = top == fi
            frim = Fv & ~shifted(Fv, s * 5 * S, int(2 * S))
            fcool = Fv & ~shifted(Fv, -s * 3 * S, 0) & ~frim
        for c in range(3):
            img[..., c] = np.where(warm, WARM[c], img[..., c])
            img[..., c] = np.where(cool, img[..., c] * 0.55 + COOL[c] * 0.45, img[..., c])
            if fi is not None:
                img[..., c] = np.where(frim & ~warm, img[..., c] * 0.35 + WARM[c] * 0.65, img[..., c])
                img[..., c] = np.where(fcool & ~cool, img[..., c] * 0.7 + COOL[c] * 0.3, img[..., c])
        im = Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGBA")
        fx = np.array(self.fx); fx[..., 3] = (fx[..., 3] * M).astype(np.uint8)
        im.alpha_composite(Image.fromarray(fx, "RGBA"))
        im = im.resize((W, H), Image.LANCZOS)
        # round 4 (spec iter_04 P5 item 1): the lowest FADE px fade linearly to alpha 0 (no hard cut on choice screens)
        a = np.asarray(im).copy(); ramp = np.ones(H, np.float32)
        ramp[H - FADE:] = np.linspace(1.0, 0.0, FADE)
        a[..., 3] = (a[..., 3].astype(np.float32) * ramp[:, None]).round().astype(np.uint8)
        im = Image.fromarray(a, "RGBA")
        h = self.head
        info = PngImagePlugin.PngInfo()
        info.add_text("dh_head", f"{h['y0']:.0f},{h['y0'] + h['HH']:.0f},{h['cx']:.0f}")
        for k, v in meta.items():
            info.add_text(k, str(v))
        return im, info


# ====================================================================== the cast
def hair_strands(b, pts_list, col, w=4):
    for pts in pts_list:
        b.taper(pts, w, 1, col + (255,), layer="det")


def ione(expr="neutral"):
    b = Bust("L"); cx, y0, HH, hw = 392, 112, 336, 124
    hair = (11, 15, 24); face = (86, 74, 80) if expr == "after" else (58, 64, 78); s = 1
    # the lance shaft behind her far shoulder (her staff in the idle sprite)
    b.stroke("lance", [(cx + 330, H + 20), (cx + 232, -20)], 17, BODY)
    b.shape("lance", [(cx + 236, 0), (cx + 222, 0), (cx + 226, 36), (cx + 240, 36)], BODY)
    # hair: a bob to the jaw (back layer), the face, then the fringe and the side locks over it
    bob = path((cx, y0 - 16), ((cx + hw * 0.75, y0 - 18), (cx + hw * 1.22, y0 + HH * 0.12), (cx + hw * 1.22, y0 + HH * 0.45)),
               ((cx + hw * 1.22, y0 + HH * 0.70), (cx + hw * 1.10, y0 + HH * 0.86), (cx + hw * 1.20, y0 + HH * 0.93)),
               ((cx + hw * 0.9, y0 + HH * 0.95), (cx + hw * 0.6, y0 + HH * 0.92), (cx + hw * 0.4, y0 + HH * 0.90)), (cx, y0 + HH * 0.9))
    b.shape("hairback", mirror(bob, cx), hair)
    b.shape("neck", [(cx - 46, y0 + HH * 0.70), (cx + 46, y0 + HH * 0.70), (cx + 52, y0 + HH * 1.16), (cx - 52, y0 + HH * 1.16)], (38, 42, 54))
    y_nb = y0 + HH * 1.10
    b.shape("coat", b.torso(cx, y_nb, 292, slope=84, neck_w=56, swL=268, slopeL=100, shift=28), BODY)
    # high stand collar of the ferry coat, open in a V at the throat
    for k in (-1, 1):
        col = path((cx + k * 30, y_nb + 70), (cx + k * 66, y0 + HH * 0.86),
                   ((cx + k * 96, y0 + HH * 0.84), (cx + k * 118, y0 + HH * 0.92), (cx + k * 126, y0 + HH * 1.0)),
                   ((cx + k * 150, y_nb + 20), (cx + k * 150, y_nb + 60), (cx + k * 120, y_nb + 110)))
        b.shape("collar", col, (18, 26, 36))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.74, chin=0.20), face)
    fringe = path((cx, y0 - 14), ((cx + hw * 0.7, y0 - 16), (cx + hw * 1.05, y0 + HH * 0.10), (cx + hw * 1.04, y0 + HH * 0.36)),
                  (cx + hw * 0.55, y0 + HH * 0.37), (cx + hw * 0.30, y0 + HH * 0.35), (cx + hw * 0.05, y0 + HH * 0.375), (cx, y0 + HH * 0.36))
    b.shape("hair", mirror(fringe, cx), hair)
    for k in (-1, 1):                                       # side locks down to the jaw
        lock = path((cx + k * hw * 1.04, y0 + HH * 0.30), (cx + k * hw * 0.80, y0 + HH * 0.36),
                    ((cx + k * hw * 0.86, y0 + HH * 0.55), (cx + k * hw * 0.80, y0 + HH * 0.72), (cx + k * hw * 0.70, y0 + HH * 0.88)),
                    (cx + k * hw * 1.12, y0 + HH * 0.92), (cx + k * hw * 1.18, y0 + HH * 0.6))
        b.shape("hair", lock, hair)
    hair_strands(b, [bez((cx + k * x, y0 + 10), (cx + k * (x + 8), y0 + 60), (cx + k * (x + 4), y0 + 100), (cx + k * (x + 2), y0 + HH * 0.36), 14)
                     for k in (-1, 1) for x in (20, 62, 100)], (30, 40, 56), 4)
    hair_strands(b, [bez((cx + k * hw * 0.98, y0 + HH * 0.42), (cx + k * hw * 0.92, y0 + HH * 0.6), (cx + k * hw * 0.9, y0 + HH * 0.75), (cx + k * hw * 0.84, y0 + HH * 0.87), 14) for k in (-1, 1)], (30, 40, 56), 4)
    # coat details: collar edges, seam, buttons, the brass clasp at the throat
    for k in (-1, 1):
        b.line(bez((cx + k * 64, y0 + HH * 0.88), (cx + k * 100, y0 + HH * 0.86), (cx + k * 122, y0 + HH * 0.95), (cx + k * 124, y0 + HH * 1.02), 12), 3, DETAIL + (255,), "det")
        b.line(bez((cx + k * 120, y_nb + 112), (cx + k * 180, y_nb + 120), (cx + k * 250, y_nb + 110), (cx + k * 300, y_nb + 84), 12), 3, DETAIL + (255,), "det")
    b.line([(cx + 16, y_nb + 112), (cx + 22, H)], 3, DETAIL + (255,), "det")
    for i in range(3):
        b.dot((cx - 6, y_nb + 160 + i * 62), 7, DETAIL + (255,), layer="det")
    b.poly([(cx - 20, y_nb + 82), (cx + 20, y_nb + 82), (cx + 14, y_nb + 104), (cx - 14, y_nb + 104)], BRASS + (255,))
    # face: Unclocked ember eyes
    ey = y0 + HH * 0.52; ew, eh = 60, 25
    hungry = expr == "hungry"; soft = expr == "soft"; after = expr == "after"
    iris = (255, 128, 64) if hungry else (214, 96, 58)
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.42, ey), ew, eh, iris, (126, 112, 110) if after else (112, 104, 104),
              open_=1.05 if hungry else (0.74 if soft else (0.85 if after else 0.92)), low=0.3 if soft else (0.15 if after else 0.0),
              side=k, look=-0.2 if soft else 0.0, glow=(255, 110, 50) if hungry else None, iris_r=eh * (0.60 if hungry else 0.64))
        b.brow((cx + k * hw * 0.42, ey - eh * (1.6 if soft else 1.45)), 66, 9 if hungry else (-5 if soft else (-2 if after else 2)),
               (10, 12, 18), th=11, arch=5 if hungry else 7, side=k)
    b.nose((cx, y0 + HH * 0.70), 50, (140, 128, 132) if after else (120, 118, 126), (24, 26, 34))
    if after:                                              # colour back in the face: a flush across the cheeks
        fl = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
        for k in (-1, 1):
            x, y = cx + k * hw * 0.52, y0 + HH * 0.70
            fd.ellipse([(x - 40) * S, (y - 20) * S, (x + 40) * S, (y + 20) * S], fill=(168, 96, 100, 60))
        b.fx.alpha_composite(fl.filter(ImageFilter.GaussianBlur(14 * S)))
        b.mouth((cx, y0 + HH * 0.82), 50, 3, (70, 16, 26), lip=(150, 40, 56), th=6)
    elif soft:
        b.mouth((cx, y0 + HH * 0.82), 46, 4, (30, 20, 26), lip=(134, 110, 118), th=5, skew=1)
    elif hungry:
        b.mouth((cx, y0 + HH * 0.815), 58, 3, (26, 14, 18), lip=(150, 110, 116), open_=13, teeth=(226, 220, 210), fangs=(244, 240, 232))
    else:
        b.mouth((cx, y0 + HH * 0.82), 48, 1, (24, 18, 24), lip=(130, 110, 118), th=5)
    return b.render({"who": "ione", "expr": expr})


def tamsin(expr="neutral"):
    b = Bust("L"); cx, y0, HH, hw = 408, 178, 318, 126
    hair = (30, 22, 18); face = (72, 58, 52)
    grin = expr == "grin"
    # loose hair under the cap, the tail on the far side
    back = path((cx, y0 + 10), ((cx + hw * 0.8, y0 + 10), (cx + hw * 1.12, y0 + HH * 0.2), (cx + hw * 1.12, y0 + HH * 0.5)),
                ((cx + hw * 1.12, y0 + HH * 0.66), (cx + hw * 1.05, y0 + HH * 0.72), (cx + hw * 0.9, y0 + HH * 0.7)), (cx, y0 + HH * 0.6))
    b.shape("hairback", mirror(back, cx), hair)
    b.shape("hairback", path((cx + hw * 0.9, y0 + HH * 0.45), ((cx + hw * 1.5, y0 + HH * 0.6), (cx + hw * 1.6, y0 + HH * 0.95), (cx + hw * 1.45, y0 + HH * 1.25)),
                             ((cx + hw * 1.25, y0 + HH * 1.0), (cx + hw * 1.1, y0 + HH * 0.85), (cx + hw * 0.95, y0 + HH * 0.75))), hair)
    b.shape("neck", [(cx - 44, y0 + HH * 0.7), (cx + 44, y0 + HH * 0.7), (cx + 50, y0 + HH * 1.14), (cx - 50, y0 + HH * 1.14)], (46, 38, 36))
    y_nb = y0 + HH * 1.10
    b.shape("coat", b.torso(cx, y_nb, 318, slope=72, neck_w=56, drop=10, swL=356, slopeL=30, shift=-34), BODY)
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.80, chin=0.28, cheek=1.02), face)
    # flat cap: a soft crown wider than the head, tipped toward the lamp, and a peak
    capc = path((cx - 10, y0 - 34), ((cx + hw * 0.9, y0 - 44), (cx + hw * 1.32, y0 + HH * 0.06), (cx + hw * 1.26, y0 + HH * 0.25)),
                (cx + hw * 1.05, y0 + HH * 0.30), (cx - hw * 1.05, y0 + HH * 0.28),
                ((cx - hw * 1.26, y0 + HH * 0.2), (cx - hw * 1.1, y0 - 20), (cx - 10, y0 - 34)))
    b.shape("cap", capc, (22, 30, 38))
    peak = path((cx - hw * 1.0, y0 + HH * 0.27), ((cx - hw * 0.5, y0 + HH * 0.22), (cx + hw * 0.6, y0 + HH * 0.22), (cx + hw * 1.12, y0 + HH * 0.27)),
                ((cx + hw * 0.9, y0 + HH * 0.36), (cx - hw * 0.2, y0 + HH * 0.40), (cx - hw * 1.0, y0 + HH * 0.32)))
    b.shape("cap", peak, (16, 22, 28))
    b.line(bez((cx - hw * 1.18, y0 + HH * 0.16), (cx - hw * 0.4, y0 + HH * 0.10), (cx + hw * 0.5, y0 + HH * 0.10), (cx + hw * 1.22, y0 + HH * 0.17), 16), 3, (52, 66, 80, 255), "det")
    b.line(bez((cx - 6, y0 - 30), (cx + 10, y0 + 10), (cx + 6, y0 + 50), (cx, y0 + HH * 0.2), 10), 3, (52, 66, 80, 255), "det")
    b.dot((cx + 2, y0 - 24), 6, (52, 66, 80, 255), layer="det")
    # wisps of hair from under the cap
    hair_strands(b, [bez((cx + k * hw * 0.98, y0 + HH * 0.3), (cx + k * hw * 1.02, y0 + HH * 0.42), (cx + k * hw * 0.96, y0 + HH * 0.52), (cx + k * hw * 0.88, y0 + HH * 0.6), 12) for k in (-1, 1)], (64, 48, 40), 5)
    # scarf (green accent) wrapped high, one end down the chest; satchel strap across the body (brass buckle)
    green = (64, 132, 92)
    for k in (-1, 1):
        b.poly(path((cx + k * 4, y0 + HH * 0.94), ((cx + k * 60, y0 + HH * 0.90), (cx + k * 120, y0 + HH * 0.95), (cx + k * 150, y_nb + 30)),
                    ((cx + k * 130, y_nb + 74), (cx + k * 60, y_nb + 84), (cx + k * 4, y_nb + 80))), green + (255,))
    b.poly(path((cx + 40, y_nb + 60), ((cx + 70, y_nb + 120), (cx + 62, y_nb + 220), (cx + 84, y_nb + 330)), (cx + 30, y_nb + 340),
                ((cx + 20, y_nb + 230), (cx + 22, y_nb + 130), (cx + 4, y_nb + 70))), green + (255,))
    for k in (-1, 1):
        b.taper(bez((cx + k * 30, y0 + HH * 0.98), (cx + k * 70, y_nb + 10), (cx + k * 100, y_nb + 30), (cx + k * 126, y_nb + 40), 10), 4, 2, (40, 92, 62, 255))
    b.taper(bez((cx + 46, y_nb + 150), (cx + 54, y_nb + 200), (cx + 52, y_nb + 250), (cx + 62, y_nb + 300), 10), 4, 2, (40, 92, 62, 255))
    (sx0, sy0), (sx1, sy1) = (cx + 196, y_nb + 50), (cx - 340, H - 24)   # strap over the near shoulder
    b.stroke("strap", [(sx0, sy0), (sx1, sy1)], 30, (24, 30, 36))
    b.line([(sx0, sy0 - 14), (sx1, sy1 - 14)], 2.5, (52, 64, 76, 255), "det")
    b.line([(sx0, sy0 + 14), (sx1, sy1 + 14)], 2.5, (52, 64, 76, 255), "det")
    bx, by = sx0 + (sx1 - sx0) * 0.62, sy0 + (sy1 - sy0) * 0.62
    b.poly([(bx - 18, by - 14), (bx + 18, by - 22), (bx + 22, by + 4), (bx - 14, by + 12)], BRASS + (255,))
    for i in range(3):
        b.dot((cx + 120 + i * 4, y_nb + 150 + i * 70), 7, DETAIL + (255,), layer="det")
    b.line(bez((cx + 130, y_nb + 90), (cx + 160, y_nb + 160), (cx + 150, y_nb + 250), (cx + 160, H), 10), 3, DETAIL + (255,), "det")
    # face
    ey = y0 + HH * 0.53; ew, eh = 58, 24
    tired = expr == "tired"; reckon = expr == "reckon"
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.42, ey), ew, eh, RECKON if reckon else (186, 132, 78), (150, 140, 128),
              open_=0.58 if tired else (1.02 if reckon else 0.95), low=0.45 if grin else 0.0, side=k, look=0.0 if reckon else 0.25,
              glow=RECKON if reckon else None)
        b.brow((cx + k * hw * 0.42, ey - eh * (1.7 if grin else 1.45) - (6 if (grin and k > 0) else 0)), 68,
               -3 if grin else (-6 if tired else (7 if reckon else 1)), (26, 18, 16), th=12, arch=9 if grin else 6, side=k)
        if tired:                                          # shadows under the eyes
            b.taper(bez((cx + k * hw * 0.22, ey + eh * 0.9), (cx + k * hw * 0.35, ey + eh * 1.3), (cx + k * hw * 0.5, ey + eh * 1.3), (cx + k * hw * 0.62, ey + eh * 0.95), 8), 4, 1.5, (44, 32, 34, 170))
    b.nose((cx, y0 + HH * 0.71), 48, (150, 122, 104), (34, 24, 22))
    if grin:
        b.mouth((cx + 4, y0 + HH * 0.815), 92, 13, (36, 18, 18), lip=(160, 112, 100), open_=18, teeth=(232, 224, 208), skew=4)
        for k in (-1, 1):
            b.taper(bez((cx + k * 64, y0 + HH * 0.76), (cx + k * 72, y0 + HH * 0.79), (cx + k * 72, y0 + HH * 0.83), (cx + k * 66, y0 + HH * 0.86), 8), 3, 1, (44, 30, 28, 200))
    elif tired:
        b.mouth((cx, y0 + HH * 0.825), 48, -3, (40, 24, 24), lip=(140, 108, 98), skew=1)
    elif reckon:
        b.mouth((cx, y0 + HH * 0.82), 40, 0, (40, 24, 24), lip=(150, 112, 100), open_=6)
    else:
        b.mouth((cx, y0 + HH * 0.82), 52, 1, (40, 24, 24), lip=(150, 112, 100), skew=2)
    # freckles across the nose (detail, not an accent)
    for (dx, dy) in ((-34, 0.64), (-22, 0.66), (24, 0.645), (36, 0.665), (-44, 0.67), (44, 0.675)):
        b.dot((cx + dx, y0 + HH * dy), 2.2, (52, 38, 34, 200))
    return b.render({"who": "tamsin", "expr": expr})


def crane(expr="neutral"):
    b = Bust("L"); cx, y0, HH, hw = 400, 236, 330, 118
    face = (118, 120, 120)
    # greatcoat with a short shoulder cape and a high collar
    b.shape("neck", [(cx - 44, y0 + HH * 0.7), (cx + 44, y0 + HH * 0.7), (cx + 48, y0 + HH * 1.1), (cx - 48, y0 + HH * 1.1)], (64, 66, 68))
    y_nb = y0 + HH * 1.06
    b.shape("coat", b.torso(cx, y_nb, 322, slope=60, neck_w=54), GREY)
    cape = path((cx, y_nb - 4), (cx + 70, y_nb - 4), ((cx + 180, y_nb + 10), (cx + 330, y_nb + 50), (cx + 360, y_nb + 120)),
                ((cx + 372, y_nb + 160), (cx + 376, y_nb + 200), (cx + 366, y_nb + 236)),
                ((cx + 250, y_nb + 252), (cx + 120, y_nb + 250), (cx, y_nb + 246)))
    b.shape("cape", mirror(cape, cx), (80, 86, 92))
    for k in (-1, 1):                                       # the collar turned up behind the jaw
        b.shape("collar", path((cx + k * 50, y_nb + 40), (cx + k * 70, y0 + HH * 0.78),
                               ((cx + k * 110, y0 + HH * 0.72), (cx + k * 140, y0 + HH * 0.80), (cx + k * 150, y0 + HH * 0.9)),
                               ((cx + k * 160, y_nb), (cx + k * 140, y_nb + 50), (cx + k * 100, y_nb + 80))), (74, 80, 86))
    # white shirt collar points and a silver pin (accents)
    for k in (-1, 1):
        b.poly([(cx + k * 6, y_nb + 6), (cx + k * 50, y0 + HH * 1.0), (cx + k * 34, y_nb + 44)], (226, 226, 220, 255))
    b.poly([(cx - 22, y_nb + 10), (cx + 22, y_nb + 10), (cx + 28, y_nb + 96), (cx, y_nb + 120), (cx - 28, y_nb + 96)], (20, 22, 26, 255))
    b.dot((cx, y_nb + 60), 6, (200, 205, 210, 255))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.80, chin=0.30, cheek=0.96), face)
    # tall hat: brim wider than the head, crown to y0 - 150; the brim's shadow falls over the eyes
    crown = path((cx, y0 - 150), (cx + hw * 0.86, y0 - 154), ((cx + hw * 0.9, y0 - 60), (cx + hw * 0.92, y0 + 20), (cx + hw * 0.96, y0 + HH * 0.18)),
                 (cx, y0 + HH * 0.2))
    b.shape("hat", mirror(crown, cx), (34, 37, 40))
    brim = path((cx, y0 + HH * 0.10), ((cx + hw * 0.9, y0 + HH * 0.10), (cx + hw * 1.55, y0 + HH * 0.12), (cx + hw * 1.62, y0 + HH * 0.20)),
                ((cx + hw * 1.6, y0 + HH * 0.27), (cx + hw * 1.0, y0 + HH * 0.30), (cx, y0 + HH * 0.30)))
    b.shape("hat", mirror(brim, cx), (30, 33, 36))
    b.line(bez((cx - hw * 0.9, y0 + HH * 0.06), (cx - hw * 0.3, y0 + HH * 0.04), (cx + hw * 0.3, y0 + HH * 0.04), (cx + hw * 0.9, y0 + HH * 0.06), 12), 16, (52, 56, 60, 255), "det")
    b.line(bez((cx - hw * 1.55, y0 + HH * 0.19), (cx - hw * 0.5, y0 + HH * 0.235), (cx + hw * 0.5, y0 + HH * 0.235), (cx + hw * 1.55, y0 + HH * 0.19), 14), 2.5, (70, 74, 78, 255), "det")
    # grey hair at the temples, cape edge and buttons
    hair_strands(b, [bez((cx + k * hw * 0.96, y0 + HH * 0.3), (cx + k * hw * 1.0, y0 + HH * 0.4), (cx + k * hw * 0.98, y0 + HH * 0.5), (cx + k * hw * 0.94, y0 + HH * 0.56), 10) for k in (-1, 1)], (150, 152, 150), 7)
    b.line(bez((cx - 360, y_nb + 228), (cx - 200, y_nb + 244), (cx + 200, y_nb + 244), (cx + 360, y_nb + 228), 20), 3, GREY_DETAIL + (255,), "det")
    for k in (-1, 1):
        for i in range(2):
            b.dot((cx + k * 40, y_nb + 290 + i * 70), 7, GREY_DETAIL + (255,), layer="det")
        for fxo in (150, 260):                              # folds in the cape
            b.taper(bez((cx + k * (fxo - 30), y_nb + 60), (cx + k * (fxo - 10), y_nb + 120), (cx + k * fxo, y_nb + 180), (cx + k * (fxo + 12), y_nb + 236), 10), 1.5, 4, GREY_DETAIL + (255,), "det")
    # round 5 (spec iter_05 P5 item 2): no brim-shadow band any more. The face is one flat grey tone with the same
    # shading steps as Pell (render() light gradient, warm face rim on the lamp side, bags under the eyes, cheek lines);
    # only a thin soft line directly under the brim edge, above the brows.
    for k in (-1, 1):
        b.taper(bez((cx + k * hw * 0.92, y0 + HH * 0.31), (cx + k * hw * 0.5, y0 + HH * 0.335), (cx + k * hw * 0.2, y0 + HH * 0.34), (cx, y0 + HH * 0.34), 10), 5, 3, (70, 72, 74, 120))
    # pale eyes in a lit face (round 5: sclera and brows as Pell's, no shadow over them)
    ey = y0 + HH * 0.5; ew, eh = 54, 20
    for k in (-1, 1):
        cold = expr == "cold"
        b.eye((cx + k * hw * 0.42, ey), ew, eh, (150, 176, 190) if cold else (128, 150, 162), (176, 176, 170), lid=(14, 15, 18),
              open_=0.55 if cold else 0.8, side=k, iris_r=eh * (0.42 if cold else 0.5))
        b.brow((cx + k * hw * 0.42, ey - eh * (1.35 if cold else 1.6)), 64, -1 if expr == "smile" else (9 if cold else 3), (66, 68, 70), th=10, arch=2 if cold else 4, side=k)
        b.taper(bez((cx + k * hw * 0.2, ey + eh * 0.9), (cx + k * hw * 0.34, ey + eh * 1.4), (cx + k * hw * 0.52, ey + eh * 1.4), (cx + k * hw * 0.64, ey + eh * 1.0), 8), 3, 1.5, (84, 86, 88, 180))
    b.nose((cx, y0 + HH * 0.70), 56, (176, 178, 176), (56, 58, 60))
    # cheekbone and jaw lines: a long lean face
    for k in (-1, 1):
        b.taper(bez((cx + k * hw * 0.62, y0 + HH * 0.66), (cx + k * hw * 0.56, y0 + HH * 0.74), (cx + k * hw * 0.5, y0 + HH * 0.80), (cx + k * hw * 0.44, y0 + HH * 0.86), 8), 3, 1, (80, 82, 84, 170))
    if expr == "smile":
        b.mouth((cx + 6, y0 + HH * 0.83), 64, 6, (46, 46, 48), lip=(170, 168, 162), th=4, skew=6)
        b.taper(bez((cx + 40, y0 + HH * 0.80), (cx + 46, y0 + HH * 0.82), (cx + 46, y0 + HH * 0.85), (cx + 42, y0 + HH * 0.87), 6), 2.5, 1, (70, 70, 72, 200))
    elif expr == "cold":
        b.mouth((cx, y0 + HH * 0.83), 62, -4, (30, 30, 32), lip=None, th=3)
    else:
        b.mouth((cx, y0 + HH * 0.83), 58, 1, (46, 46, 48), lip=(170, 168, 162), th=4)
    return b.render({"who": "crane", "expr": expr})


def ruth(expr="neutral"):
    b = Bust("L"); cx, y0, HH, hw = 404, 146, 326, 134
    face = (70, 58, 50); hair = (40, 32, 28)
    stern = expr == "stern"
    b.shape("hairback", mirror(path((cx, y0), ((cx + hw * 0.8, y0), (cx + hw * 1.1, y0 + HH * 0.3), (cx + hw * 1.08, y0 + HH * 0.6)),
                                    ((cx + hw * 1.0, y0 + HH * 0.75), (cx + hw * 0.8, y0 + HH * 0.8), (cx, y0 + HH * 0.8))), cx), hair)
    b.shape("neck", [(cx - 54, y0 + HH * 0.7), (cx + 54, y0 + HH * 0.7), (cx + 60, y0 + HH * 1.12), (cx - 60, y0 + HH * 1.12)], (48, 40, 36))
    y_nb = y0 + HH * 1.08
    b.shape("coat", b.torso(cx, y_nb, 392, slope=40, neck_w=66, drop=40), (16, 22, 24))
    # oilskin collar: wide, folded down
    for k in (-1, 1):
        b.shape("collar", path((cx + k * 10, y_nb + 60), (cx + k * 64, y_nb - 18),
                               ((cx + k * 140, y_nb - 6), (cx + k * 220, y_nb + 20), (cx + k * 250, y_nb + 56)),
                               ((cx + k * 200, y_nb + 110), (cx + k * 120, y_nb + 150), (cx + k * 30, y_nb + 170))), (22, 30, 32))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.86, chin=0.36, cheek=1.0), face)
    # sou'wester: rounded crown, wide brim drooping at the sides
    crown = path((cx, y0 - 50), ((cx + hw * 0.9, y0 - 52), (cx + hw * 1.12, y0 + 10), (cx + hw * 1.12, y0 + HH * 0.2)), (cx, y0 + HH * 0.22))
    b.shape("hat", mirror(crown, cx), (26, 34, 34))
    brim = path((cx, y0 + HH * 0.12), ((cx + hw * 0.9, y0 + HH * 0.10), (cx + hw * 1.5, y0 + HH * 0.18), (cx + hw * 1.86, y0 + HH * 0.50)),
                ((cx + hw * 1.72, y0 + HH * 0.56), (cx + hw * 1.3, y0 + HH * 0.36), (cx + hw * 0.9, y0 + HH * 0.30)),
                ((cx + hw * 0.5, y0 + HH * 0.27), (cx + hw * 0.2, y0 + HH * 0.27), (cx, y0 + HH * 0.27)))
    b.shape("hat", mirror(brim, cx), (22, 30, 30))
    for k in (-1, 1):
        b.line(bez((cx + k * hw * 0.1, y0 + HH * 0.25), (cx + k * hw * 0.8, y0 + HH * 0.25), (cx + k * hw * 1.3, y0 + HH * 0.32), (cx + k * hw * 1.74, y0 + HH * 0.52), 14), 2.5, (60, 76, 78, 255), "det")
        b.line(bez((cx + k * hw * 0.05, y0 - 44), (cx + k * hw * 0.6, y0 - 40), (cx + k * hw * 0.9, y0 - 6), (cx + k * hw * 0.98, y0 + HH * 0.1), 12), 2.5, (60, 76, 78, 255), "det")
    # oilskin seams, toggles (one brass), the bell-cord
    for k in (-1, 1):
        b.line(bez((cx + k * 150, y_nb + 140), (cx + k * 170, y_nb + 220), (cx + k * 190, y_nb + 300), (cx + k * 210, H), 10), 3, (44, 58, 62, 255), "det")
    for i in range(3):
        y = y_nb + 200 + i * 66
        b.line([(cx - 16, y), (cx + 16, y)], 6, (44, 58, 62, 255), "det")
    b.poly([(cx - 12, y_nb + 182), (cx + 12, y_nb + 182), (cx + 12, y_nb + 194), (cx - 12, y_nb + 194)], BRASS + (255,))
    # face
    ey = y0 + HH * 0.53; ew, eh = 56, 22
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.40, ey + (2 if stern else 0)), ew, eh, (150, 170, 182), (140, 134, 124), open_=0.78 if stern else 0.9, side=k)
        b.brow((cx + k * hw * 0.40, ey - eh * (1.35 if stern else 1.6)), 72, 10 if stern else 2, (30, 24, 22), th=14, arch=2 if stern else 6, side=k)
    if stern:
        b.taper([(cx - 6, ey - eh * 1.7), (cx - 4, ey - eh * 1.0)], 3, 1.5, (40, 30, 26, 220))
        b.taper([(cx + 8, ey - eh * 1.75), (cx + 6, ey - eh * 1.1)], 3, 1.5, (40, 30, 26, 220))
    b.nose((cx, y0 + HH * 0.71), 50, (150, 124, 104), (36, 26, 22))
    for k in (-1, 1):                                       # lines from nose to mouth: an older, weathered face
        b.taper(bez((cx + k * 40, y0 + HH * 0.70), (cx + k * 54, y0 + HH * 0.75), (cx + k * 56, y0 + HH * 0.80), (cx + k * 52, y0 + HH * 0.84), 8), 3, 1, (46, 36, 30, 190))
    if stern:
        b.mouth((cx, y0 + HH * 0.83), 56, -6, (34, 22, 20), lip=(140, 110, 96), th=6)
    else:
        b.mouth((cx, y0 + HH * 0.83), 54, 0, (40, 26, 22), lip=(146, 112, 98), th=5)
    return b.render({"who": "ruth", "expr": expr})


def wren(expr="deadpan"):
    b = Bust("L"); cx, y0, HH, hw = 400, 176, 312, 120
    hair = (18, 24, 32); face = (78, 86, 96)
    delight = expr == "delight"; sad = expr == "sad"
    # damp hair to the shoulders, in wet points
    pts = [(cx, y0 - 18)]
    pts += bez((cx, y0 - 18), (cx + hw * 0.9, y0 - 20), (cx + hw * 1.26, y0 + HH * 0.2), (cx + hw * 1.28, y0 + HH * 0.55))
    tips = [(1.36, 1.02), (1.18, 0.94), (1.22, 1.12), (1.02, 1.0), (0.98, 1.16), (0.82, 1.02)]
    for i, (tx, ty) in enumerate(tips):
        pts.append((cx + hw * tx, y0 + HH * ty))
        pts.append((cx + hw * (tx - 0.08), y0 + HH * (ty - 0.12)))
    pts.append((cx, y0 + HH * 0.9))
    b.shape("hairback", mirror(pts, cx), hair)
    b.shape("neck", [(cx - 40, y0 + HH * 0.7), (cx + 40, y0 + HH * 0.7), (cx + 44, y0 + HH * 1.1), (cx - 44, y0 + HH * 1.1)], (52, 58, 66))
    y_nb = y0 + HH * 1.12
    b.shape("coat", b.torso(cx, y_nb, 352, slope=110, neck_w=50, drop=40), BODY)       # oversized coat, slumped shoulders
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.76, chin=0.26, cheek=1.0), face)
    # turned-up collar far too big for her: rises to the cheekbones
    for k in (-1, 1):
        b.shape("collar", path((cx + k * 20, y_nb + 120), (cx + k * 92, y0 + HH * 0.80),
                               ((cx + k * 118, y0 + HH * 0.62), (cx + k * 160, y0 + HH * 0.56), (cx + k * 196, y0 + HH * 0.60)),
                               ((cx + k * 214, y0 + HH * 0.9), (cx + k * 230, y_nb + 40), (cx + k * 214, y_nb + 120)),
                               ((cx + k * 150, y_nb + 170), (cx + k * 80, y_nb + 170), (cx + k * 20, y_nb + 150))), (20, 28, 38))
    # parted in the middle, falling like curtains past the cheeks; one wet lock across the forehead
    fringe = path((cx, y0 - 16), ((cx + hw * 0.7, y0 - 18), (cx + hw * 1.08, y0 + HH * 0.1), (cx + hw * 1.08, y0 + HH * 0.46)),
                  (cx + hw * 0.88, y0 + HH * 0.52),
                  ((cx + hw * 0.80, y0 + HH * 0.36), (cx + hw * 0.45, y0 + HH * 0.18), (cx + hw * 0.06, y0 + HH * 0.13)), (cx, y0 + HH * 0.12))
    b.shape("hair", mirror(fringe, cx), hair)
    for k in (-1, 1):
        b.shape("hair", path((cx + k * hw * 1.06, y0 + HH * 0.35), (cx + k * hw * 0.86, y0 + HH * 0.42),
                             ((cx + k * hw * 0.9, y0 + HH * 0.6), (cx + k * hw * 0.84, y0 + HH * 0.74), (cx + k * hw * 0.82, y0 + HH * 0.86)),
                             (cx + k * hw * 1.02, y0 + HH * 0.76)), hair)
    hair_strands(b, [bez((cx + k * x, y0 - 4), (cx + k * (x + 20), y0 + 30), (cx + k * (x + 40), y0 + 60), (cx + k * (x + 54), y0 + HH * 0.3), 12)
                     for k in (-1, 1) for x in (8, 40, 70)], (40, 54, 70), 4)
    b.shape("hair", path((cx + hw * 0.10, y0 + HH * 0.12), ((cx + hw * 0.02, y0 + HH * 0.22), (cx - hw * 0.12, y0 + HH * 0.30), (cx - hw * 0.20, y0 + HH * 0.40)),
                         ((cx - hw * 0.08, y0 + HH * 0.32), (cx + hw * 0.08, y0 + HH * 0.24), (cx + hw * 0.22, y0 + HH * 0.14))), hair)
    # big buttons, the collar's edges
    for k in (-1, 1):
        b.line(bez((cx + k * 96, y0 + HH * 0.8), (cx + k * 120, y0 + HH * 0.64), (cx + k * 160, y0 + HH * 0.58), (cx + k * 192, y0 + HH * 0.62), 12), 3, DETAIL + (255,), "det")
    for i in range(2):
        b.dot((cx - 14, y_nb + 210 + i * 90), 11, DETAIL + (255,), layer="det")
    # lantern light from below on her lamp side (the lantern itself is out of frame)
    gl = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([(cx - 330) * S, (y0 + HH * 0.7) * S, (cx - 40) * S, (y0 + HH * 1.5) * S], fill=(255, 190, 100, 70))
    b.fx.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60 * S)))
    # face: pale eyes; deadpan = half-lidded, delight = wide open with a smile
    pale = (196, 226, 244)
    ey = y0 + HH * 0.55; ew, eh = 62, 27
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.43, ey), ew, eh, pale, (120, 128, 136), lid=(12, 16, 22), open_=1.12 if delight else (0.8 if sad else 0.52),
              low=0.25 if delight else 0.0, side=k, look=-0.3 if sad else 0.0, iris_r=eh * 0.58)
        b.brow((cx + k * hw * 0.43, ey - eh * (1.75 if delight else (1.5 if sad else 1.15))), 60, -5 if delight else (-10 if sad else 0), (16, 20, 28), th=9, arch=10 if delight else (3 if sad else 2), side=k)
    b.nose((cx, y0 + HH * 0.72), 40, (150, 160, 170), (40, 46, 54))
    if delight:
        b.mouth((cx, y0 + HH * 0.825), 56, 11, (30, 20, 26), lip=(160, 150, 160), open_=12, teeth=(226, 228, 230))
        for k in (-1, 1):
            b.taper(bez((cx + k * hw * 0.32, y0 + HH * 0.70), (cx + k * hw * 0.42, y0 + HH * 0.70), (cx + k * hw * 0.52, y0 + HH * 0.69), (cx + k * hw * 0.58, y0 + HH * 0.67), 8), 3, 1, (60, 66, 76, 200))
    elif sad:
        b.mouth((cx, y0 + HH * 0.835), 38, -6, (34, 30, 38), lip=(150, 150, 160), th=4)
        b.dot((cx - hw * 0.40, ey + eh * 1.3), 4, (196, 226, 244, 200), ry=7)          # one tear on the lamp side
    else:
        b.mouth((cx, y0 + HH * 0.835), 34, 0, (34, 30, 38), lip=(150, 150, 160), th=4)
    return b.render({"who": "wren", "expr": expr})


def pell(expr="neutral"):
    """Augustin Pell, Harbourmaster (54, looks 70): bare grey head, heavy grey moustache, black double-breasted
    greatcoat with a stand collar, brass buttons, a brass watch chain across the chest (round 4)."""
    b = Bust("L"); cx, y0, HH, hw = 400, 196, 322, 134
    face = (82, 72, 66); grey = (150, 150, 146)
    stern = expr == "stern"
    # grey hair: thin on top, full at the sides and the back of the head (a broad, low silhouette)
    back = path((cx, y0 + 6), ((cx + hw * 0.8, y0 + 4), (cx + hw * 1.14, y0 + HH * 0.22), (cx + hw * 1.12, y0 + HH * 0.52)),
                ((cx + hw * 1.06, y0 + HH * 0.66), (cx + hw * 0.9, y0 + HH * 0.7), (cx + hw * 0.7, y0 + HH * 0.66)), (cx, y0 + HH * 0.6))
    b.shape("hairback", mirror(back, cx), (104, 104, 100))
    b.shape("neck", [(cx - 58, y0 + HH * 0.7), (cx + 58, y0 + HH * 0.7), (cx + 64, y0 + HH * 1.1), (cx - 64, y0 + HH * 1.1)], (56, 48, 44))
    y_nb = y0 + HH * 1.04
    coat = (9, 13, 18)
    b.shape("coat", b.torso(cx, y_nb, 340, slope=64, neck_w=70, drop=0, swL=300, slopeL=82, shift=24), coat)   # old, sloped, a little turned
    for k in (-1, 1):                                       # stand collar, open at the throat over a white stock
        b.shape("collar", path((cx + k * 36, y_nb + 60), (cx + k * 74, y0 + HH * 0.84),
                               ((cx + k * 110, y0 + HH * 0.82), (cx + k * 140, y0 + HH * 0.88), (cx + k * 150, y0 + HH * 0.96)),
                               ((cx + k * 158, y_nb + 30), (cx + k * 140, y_nb + 70), (cx + k * 100, y_nb + 96))), (16, 22, 28))
    b.poly([(cx - 34, y_nb - 4), (cx + 34, y_nb - 4), (cx + 22, y_nb + 60), (cx - 22, y_nb + 60)], (196, 192, 182, 255))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.88, chin=0.36, cheek=1.02), face)
    # side hair over the ears and a receding line on top
    for k in (-1, 1):
        b.shape("hair", path((cx + k * hw * 1.04, y0 + HH * 0.18), (cx + k * hw * 0.86, y0 + HH * 0.22),
                             ((cx + k * hw * 0.9, y0 + HH * 0.36), (cx + k * hw * 0.92, y0 + HH * 0.48), (cx + k * hw * 0.98, y0 + HH * 0.58)),
                             (cx + k * hw * 1.14, y0 + HH * 0.5)), (120, 120, 116))
    hair_strands(b, [bez((cx + k * x, y0 + 6), (cx + k * (x + 10), y0 + 14), (cx + k * (x + 22), y0 + 30), (cx + k * (x + 30), y0 + 46), 8)
                     for k in (-1, 1) for x in (20, 54, 86)], (130, 130, 126), 4)
    # brass: two rows of buttons, a collar badge, the watch chain in a swag from a button to the pocket
    for k in (-1, 1):
        for i in range(4):
            b.dot((cx + k * 70, y_nb + 120 + i * 78), 10, BRASS + (255,))
            b.dot((cx + k * 70 - 3, y_nb + 117 + i * 78), 3.5, (250, 226, 160, 255))
        b.line(bez((cx + k * 160, y_nb + 90), (cx + k * 180, y_nb + 200), (cx + k * 196, y_nb + 320), (cx + k * 210, H), 10), 3, (30, 40, 50, 255), "det")
    b.dot((cx - 124, y_nb + 34), 9, BRASS + (255,))
    chain = bez((cx + 70, y_nb + 198), (cx + 110, y_nb + 270), (cx + 180, y_nb + 280), (cx + 236, y_nb + 238), 30)
    for i, (x, y) in enumerate(chain):
        if i % 2 == 0: b.dot((x, y), 4, BRASS + (255,), ry=3)
    b.dot((cx + 238, y_nb + 238), 7, BRASS + (255,))
    # face: tired grey-blue eyes with bags, heavy grey brows, the moustache over the mouth
    ey = y0 + HH * 0.52; ew, eh = 56, 21
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.40, ey + (2 if stern else 0)), ew, eh, (128, 148, 160), (128, 120, 110), open_=0.62 if stern else 0.74, side=k)
        b.brow((cx + k * hw * 0.40, ey - eh * (1.4 if stern else 1.7)), 80, 11 if stern else 3, grey, th=17, arch=3 if stern else 7, side=k)
        b.taper(bez((cx + k * hw * 0.2, ey + eh * 0.9), (cx + k * hw * 0.34, ey + eh * 1.45), (cx + k * hw * 0.52, ey + eh * 1.45), (cx + k * hw * 0.64, ey + eh * 1.0), 8), 3.5, 1.5, (48, 40, 36, 190))
        b.taper(bez((cx + k * 44, y0 + HH * 0.70), (cx + k * 60, y0 + HH * 0.76), (cx + k * 64, y0 + HH * 0.82), (cx + k * 60, y0 + HH * 0.88), 8), 3, 1, (50, 40, 36, 200))
    if stern:
        for dx in (-8, 8):
            b.taper([(cx + dx, ey - eh * 1.75), (cx + dx * 0.7, ey - eh * 1.0)], 3, 1.5, (48, 40, 36, 220))
    b.nose((cx, y0 + HH * 0.71), 54, (156, 134, 118), (40, 30, 26))
    b.mouth((cx, y0 + HH * 0.855), 44, -5 if stern else -1, (34, 22, 20), th=4)
    stache = path((cx, y0 + HH * 0.745), ((cx + 30, y0 + HH * 0.73), (cx + 62, y0 + HH * 0.75), (cx + 80, y0 + HH * 0.80)),
                  ((cx + 88, y0 + HH * 0.84), (cx + 84, y0 + HH * 0.87), (cx + 74, y0 + HH * 0.865)),
                  ((cx + 52, y0 + HH * 0.83), (cx + 26, y0 + HH * 0.835), (cx, y0 + HH * 0.83)))
    b.poly(mirror(stache, cx), grey + (255,))
    for k in (-1, 1):
        for x in (14, 32, 50, 66):
            b.taper([(cx + k * x, y0 + HH * 0.76), (cx + k * (x + 6), y0 + HH * 0.825)], 2, 1, (110, 110, 106, 255))
    return b.render({"who": "pell", "expr": expr})


def hester(expr="neutral"):
    """Hester Vane, Master of the Rolls (round 4): hair up in a high knot, a high stand collar trimmed in violet,
    pince-nez on a fine chain, a pen behind the ear. Her smile never reaches her eyes."""
    b = Bust("R"); cx, y0, HH, hw = 404, 168, 316, 116
    hair = (24, 20, 30); face = (88, 82, 92)
    smile = expr == "smile"
    # the knot on top and the hair swept back (a tall, narrow silhouette)
    b.ellipse("hairback", (cx + 6, y0 - 34), 70, 52, hair)
    back = path((cx, y0 - 10), ((cx + hw * 0.8, y0 - 12), (cx + hw * 1.12, y0 + HH * 0.18), (cx + hw * 1.1, y0 + HH * 0.46)),
                ((cx + hw * 1.04, y0 + HH * 0.6), (cx + hw * 0.9, y0 + HH * 0.62), (cx + hw * 0.8, y0 + HH * 0.58)), (cx, y0 + HH * 0.5))
    b.shape("hairback", mirror(back, cx), hair)
    b.shape("neck", [(cx - 40, y0 + HH * 0.7), (cx + 40, y0 + HH * 0.7), (cx + 44, y0 + HH * 1.12), (cx - 44, y0 + HH * 1.12)], (60, 54, 64))
    y_nb = y0 + HH * 1.12
    gown = (16, 14, 24)
    b.shape("coat", b.torso(cx, y_nb, 262, slope=84, neck_w=46, drop=30, swL=252, slopeL=94, shift=-10), gown)
    # high collar up to the jaw, flared, violet edge
    for k in (-1, 1):
        b.shape("collar", path((cx + k * 6, y_nb + 50), (cx + k * 48, y0 + HH * 0.78),
                               ((cx + k * 92, y0 + HH * 0.70), (cx + k * 140, y0 + HH * 0.70), (cx + k * 176, y0 + HH * 0.76)),
                               ((cx + k * 186, y0 + HH * 0.96), (cx + k * 170, y_nb + 30), (cx + k * 120, y_nb + 70))), (26, 22, 36))
        b.line(bez((cx + k * 112, y0 + HH * 0.705), (cx + k * 136, y0 + HH * 0.70), (cx + k * 160, y0 + HH * 0.72), (cx + k * 176, y0 + HH * 0.76), 10), 5, VIOLET + (255,), "fx")
        b.line(bez((cx + k * 176, y0 + HH * 0.76), (cx + k * 186, y0 + HH * 0.96), (cx + k * 170, y_nb + 30), (cx + k * 120, y_nb + 70), 12), 5, VIOLET + (255,), "fx")
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.72, chin=0.22, cheek=0.96), face)
    front = path((cx, y0 - 12), ((cx + hw * 0.7, y0 - 14), (cx + hw * 1.04, y0 + HH * 0.10), (cx + hw * 1.06, y0 + HH * 0.36)),
                 (cx + hw * 0.92, y0 + HH * 0.30), ((cx + hw * 0.7, y0 + HH * 0.12), (cx + hw * 0.3, y0 + HH * 0.10), (cx, y0 + HH * 0.12)))
    b.shape("hair", mirror(front, cx), hair)
    hair_strands(b, [bez((cx + k * 6, y0 - 6), (cx + k * 40, y0 - 4), (cx + k * 80, y0 + 14), (cx + k * hw * 1.0, y0 + HH * 0.28), 12) for k in (-1, 1)], (52, 44, 62), 4)
    # violet brooch at the throat, a row of small jet buttons, ruled seams
    b.dot((cx, y_nb + 30), 15, VIOLET + (255,)); b.dot((cx - 4, y_nb + 25), 5, (210, 190, 240, 255))
    for i in range(6):
        b.dot((cx, y_nb + 90 + i * 44), 5, (40, 34, 52, 255), layer="det")
    for k in (-1, 1):
        b.line(bez((cx + k * 120, y_nb + 90), (cx + k * 140, y_nb + 200), (cx + k * 150, y_nb + 300), (cx + k * 160, H), 10), 3, (40, 34, 52, 255), "det")
    # pen behind the near ear
    b.poly([(cx - hw * 1.02, y0 + HH * 0.30), (cx - hw * 0.98, y0 + HH * 0.28), (cx - hw * 1.32, y0 + HH * 0.62), (cx - hw * 1.36, y0 + HH * 0.60)], (20, 18, 24, 255))
    b.poly([(cx - hw * 1.32, y0 + HH * 0.62), (cx - hw * 1.36, y0 + HH * 0.60), (cx - hw * 1.40, y0 + HH * 0.68)], BRASS + (255,))
    # eyes: level, unsmiling in both expressions; pince-nez over them
    ey = y0 + HH * 0.53; ew, eh = 54, 21
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.42, ey), ew, eh, (110, 92, 140), (130, 124, 134), open_=0.82, side=k, look=0.15)
        b.brow((cx + k * hw * 0.42, ey - eh * 1.55), 62, 2, (22, 18, 28), th=8, arch=8, side=k)
        b.dot((cx + k * hw * 0.42, ey + 2), 40, (200, 210, 230, 34), ry=30)
        b.line([(cx + k * hw * 0.42 + 40 * math.cos(t / 20 * math.tau), ey + 2 + 30 * math.sin(t / 20 * math.tau)) for t in range(21)], 2.5, (196, 176, 120, 255), "fx")
    b.line(bez((cx - hw * 0.42 + 40, ey - 4), (cx - 10, ey - 14), (cx + 10, ey - 14), (cx + hw * 0.42 - 40, ey - 4), 8), 2.5, (196, 176, 120, 255), "fx")
    b.line(bez((cx + hw * 0.42 + 40, ey + 4), (cx + hw * 0.9, ey + 80), (cx + hw * 1.1, ey + 160), (cx + hw * 1.3, y_nb + 10), 20), 1.5, (196, 176, 120, 220), "fx")
    b.nose((cx, y0 + HH * 0.70), 50, (150, 140, 150), (34, 28, 38))
    if smile:
        b.mouth((cx, y0 + HH * 0.815), 56, 7, (40, 22, 34), lip=(150, 96, 126), th=5)
    else:
        b.mouth((cx, y0 + HH * 0.82), 48, 0, (40, 22, 34), lip=(150, 96, 126), th=5)
    return b.render({"who": "hester", "expr": expr})


def abena(expr="neutral"):
    """Abena, who runs the noodle barge (round 5, spec iter_05 P5 item 6): a broad, warm woman in an orange apron
    over a dark blouse, a headwrap with a knot, flour on her hands; worried = brows up in the middle, mouth down,
    one floury hand raised to the apron bib."""
    b = Bust("L"); cx, y0, HH, hw = 400, 214, 306, 130
    skin = (76, 56, 46); wrapc = (58, 74, 92); apron = (176, 94, 42)
    worried = expr == "worried"
    b.shape("neck", [(cx - 54, y0 + HH * 0.7), (cx + 54, y0 + HH * 0.7), (cx + 60, y0 + HH * 1.1), (cx - 60, y0 + HH * 1.1)], (56, 40, 34))
    y_nb = y0 + HH * 1.05
    b.shape("coat", b.torso(cx, y_nb, 330, slope=72, neck_w=66, drop=10), (34, 32, 40))        # broad, rounded shoulders
    # the apron: bib on the chest, straps over the shoulders, skirt to the bottom edge
    bib = [(cx - 112, y_nb + 104), (cx + 112, y_nb + 104), (cx + 128, y_nb + 250), (cx + 214, y_nb + 262), (cx + 236, H + 2),
           (cx - 236, H + 2), (cx - 214, y_nb + 262), (cx - 128, y_nb + 250)]
    b.shape("apron", bib, apron)
    for k in (-1, 1):
        b.shape("apron", [(cx + k * 112, y_nb + 104), (cx + k * 84, y_nb + 104), (cx + k * 120, y_nb + 20), (cx + k * 150, y_nb + 26)], apron)
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.86, chin=0.34, cheek=1.04), skin)
    # the headwrap: a high rounded crown of cloth from the brow up, the knot on the lamp side, two short tails
    wrap = path((cx, y0 + HH * 0.20), ((cx + hw * 0.6, y0 + HH * 0.17), (cx + hw * 1.02, y0 + HH * 0.24), (cx + hw * 1.08, y0 + HH * 0.36)),
                ((cx + hw * 1.22, y0 + HH * 0.10), (cx + hw * 0.96, y0 - HH * 0.26), (cx + hw * 0.20, y0 - HH * 0.30)),
                ((cx - hw * 0.4, y0 - HH * 0.32), (cx - hw * 1.10, y0 - HH * 0.18), (cx - hw * 1.18, y0 + HH * 0.10)),
                ((cx - hw * 1.12, y0 + HH * 0.30), (cx - hw * 1.04, y0 + HH * 0.30), (cx - hw * 1.0, y0 + HH * 0.34)),
                ((cx - hw * 0.8, y0 + HH * 0.22), (cx - hw * 0.4, y0 + HH * 0.18), (cx, y0 + HH * 0.20)))
    b.shape("wrap", wrap, wrapc)
    b.ellipse("wrap", (cx - hw * 0.62, y0 - HH * 0.20), 44, 34)
    for dx, dy in ((-hw * 0.96, -HH * 0.30), (-hw * 0.30, -HH * 0.36)):
        b.shape("wrap", [(cx - hw * 0.62, y0 - HH * 0.22), (cx - hw * 0.62 + dx * 0.4, y0 - HH * 0.2 + dy * 0.6),
                         (cx + dx, y0 + dy), (cx - hw * 0.5, y0 - HH * 0.14)])
    for i in range(4):                                       # folds of the cloth
        y = y0 - HH * 0.18 + i * HH * 0.09
        b.taper(bez((cx - hw * 0.9 + i * 6, y + 10), (cx - hw * 0.3, y - 14), (cx + hw * 0.4, y - 10), (cx + hw * 0.98, y + 18), 12), 4, 2, (34, 44, 58, 230))
    for k in (-1, 1):                                        # small brass earrings
        b.dot((cx + k * hw * 1.0, y0 + HH * 0.64), 7, BRASS + (255,))
    # apron strings and pocket
    b.line([(cx - 90, y_nb + 330), (cx + 90, y_nb + 330)], 3, (130, 66, 28, 255))
    for k in (-1, 1):
        b.line([(cx + k * 128, y_nb + 250), (cx + k * 212, y_nb + 262)], 3, (130, 66, 28, 255))
    # hands: floury, the right one resting on the bib; worried = raised to the strap
    hy = y_nb + (150 if worried else 236)
    hx = cx + (40 if worried else 10)
    ex, ey_ = cx + 236, y_nb + (250 if worried else 300)      # the elbow, at the side of the body
    b.shape("skinarm", [(ex - 8, ey_ - 34), (hx + 30, hy - 22), (hx + 34, hy + 26), (ex + 6, ey_ + 30)], (66, 48, 40))   # bare forearm, sleeve rolled up
    b.shape("cuff", [(ex - 14, ey_ - 46), (ex + 30, ey_ - 40), (ex + 34, ey_ + 40), (ex - 6, ey_ + 42)], (52, 50, 60))
    b.line([(ex - 14, ey_ - 46), (ex - 6, ey_ + 42)], 3, (90, 88, 98, 255))
    fingers = [(hx - 54, hy - 20), (hx - 10, hy - 30), (hx + 36, hy - 22), (hx + 40, hy + 24), (hx - 6, hy + 30), (hx - 52, hy + 20), (hx - 62, hy)]
    b.shape("skinhand", fingers, skin)
    for i in range(3):                                       # the fingers' gaps, lying flat on the bib
        b.line([(hx - 60, hy - 8 + i * 12), (hx - 26, hy - 9 + i * 12)], 2, (44, 32, 26, 255))
    rnd = random.Random(5 if worried else 4)
    for _ in range(26):                                      # flour on the hand and a dusting on the apron
        x = hx + rnd.uniform(-60, 34); y = hy + rnd.uniform(-26, 26)
        b.dot((x, y), rnd.uniform(1.5, 4), (236, 230, 214, rnd.randint(110, 200)))
    for _ in range(18):
        x = cx + rnd.uniform(-150, 150); y = y_nb + rnd.uniform(140, 320)
        b.dot((x, y), rnd.uniform(1.5, 3.5), (236, 230, 214, rnd.randint(60, 120)))
    # face: warm dark eyes, full brows; worried = inner ends up, mouth turned down, a crease between the brows
    ey = y0 + HH * 0.53; ew, eh = 52, 22
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.40, ey), ew, eh, (92, 60, 40), (176, 164, 150), open_=0.95 if worried else 0.78, side=k, look=-0.15 if worried else 0.0)
        b.brow((cx + k * hw * 0.40, ey - eh * (1.95 if worried else 1.7)), 66, -10 if worried else 2, (24, 18, 16), th=11, arch=4 if worried else 8, side=k)
        b.taper(bez((cx + k * hw * 0.52, y0 + HH * 0.70), (cx + k * hw * 0.62, y0 + HH * 0.74), (cx + k * hw * 0.62, y0 + HH * 0.80), (cx + k * hw * 0.56, y0 + HH * 0.84), 8), 3, 1, (50, 36, 30, 180))
    if worried:
        for dx in (-6, 6):
            b.taper([(cx + dx, ey - eh * 2.1), (cx + dx * 0.6, ey - eh * 1.3)], 3, 1.5, (46, 34, 28, 220))
    b.nose((cx, y0 + HH * 0.71), 46, (122, 96, 80), (36, 26, 22))
    if worried:
        b.mouth((cx, y0 + HH * 0.86), 46, -9, (36, 20, 20), lip=(120, 80, 72), th=4)
    else:
        b.mouth((cx, y0 + HH * 0.85), 56, 9, (36, 20, 20), lip=(126, 84, 74), th=5)
    return b.render({"who": "abena", "expr": expr})


def linus(expr="neutral"):
    """Linus, who writes the Gazette's column (round 5, spec iter_05 P5 item 6): a thin young man in a brown coat,
    untidy hair, a pencil behind the ear, a notebook held at the chest; keen = wide eyes, brows up, an open grin."""
    b = Bust("L"); cx, y0, HH, hw = 404, 188, 318, 112
    skin = (90, 76, 66); hair = (40, 30, 24); coat = (62, 44, 30)
    keen = expr == "keen"
    back = path((cx, y0 - 22), ((cx + hw * 0.8, y0 - 26), (cx + hw * 1.18, y0 + HH * 0.12), (cx + hw * 1.10, y0 + HH * 0.48)),
                ((cx + hw * 0.9, y0 + HH * 0.56), (cx + hw * 0.6, y0 + HH * 0.5), (cx, y0 + HH * 0.48)))
    b.shape("hairback", mirror(back, cx), hair)
    b.shape("neck", [(cx - 36, y0 + HH * 0.72), (cx + 36, y0 + HH * 0.72), (cx + 40, y0 + HH * 1.1), (cx - 40, y0 + HH * 1.1)], (64, 52, 46))
    y_nb = y0 + HH * 1.07
    b.shape("coat", b.torso(cx, y_nb, 270, slope=58, neck_w=44, drop=0, swL=262, slopeL=64, shift=-8), coat)   # narrow, a little stooped
    b.poly([(cx - 30, y_nb - 4), (cx + 30, y_nb - 4), (cx + 14, y_nb + 70), (cx - 14, y_nb + 70)], (178, 172, 160, 255))   # shirt
    b.poly([(cx - 8, y_nb + 4), (cx + 8, y_nb + 4), (cx + 4, y_nb + 72), (cx - 4, y_nb + 72)], (30, 34, 40, 255))       # a thin tie
    for k in (-1, 1):                                        # wide lapels
        b.shape("collar", [(cx + k * 30, y_nb - 6), (cx + k * 74, y_nb + 10), (cx + k * 120, y_nb + 120), (cx + k * 30, y_nb + 230), (cx + k * 16, y_nb + 90)], (48, 34, 24))
    b.shape("face", b.skull(cx, y0, HH, hw, jaw=0.72, chin=0.24, cheek=0.98), skin)
    # untidy fringe: points falling different ways
    fr = [(cx - hw * 1.08, y0 + HH * 0.36), (cx - hw * 1.14, y0 + HH * 0.06), (cx - hw * 0.6, y0 - HH * 0.10), (cx + hw * 0.2, y0 - HH * 0.11),
          (cx + hw * 0.9, y0 - HH * 0.04), (cx + hw * 1.12, y0 + HH * 0.16), (cx + hw * 1.08, y0 + HH * 0.38),
          (cx + hw * 0.92, y0 + HH * 0.22), (cx + hw * 0.76, y0 + HH * 0.30), (cx + hw * 0.56, y0 + HH * 0.18), (cx + hw * 0.30, y0 + HH * 0.27),
          (cx + hw * 0.10, y0 + HH * 0.16), (cx - hw * 0.16, y0 + HH * 0.28), (cx - hw * 0.40, y0 + HH * 0.17), (cx - hw * 0.66, y0 + HH * 0.29),
          (cx - hw * 0.86, y0 + HH * 0.20)]
    b.shape("hair", fr, hair)
    hair_strands(b, [bez((cx + x, y0 - 14), (cx + x + 14, y0 + 6), (cx + x + 20, y0 + 30), (cx + x + 18, y0 + 52), 8) for x in (-70, -30, 10, 50)], (66, 50, 38), 4)
    # the pencil behind the right ear (image right), its point toward the back
    px, py = cx + hw * 1.0, y0 + HH * 0.42
    b.taper([(px - 30, py + 30), (px + 66, py - 34)], 11, 11, (176, 140, 60, 255))
    b.taper([(px + 66, py - 34), (px + 84, py - 46)], 9, 1, (120, 96, 70, 255))
    b.taper([(px - 34, py + 33), (px - 26, py + 27)], 11, 11, (150, 80, 70, 255))
    b.ellipse("skinear", (cx + hw * 1.0, y0 + HH * 0.55), 16, 30, (82, 68, 58))
    # the notebook held flat to the chest with the left hand
    nx, ny = cx - 36, y_nb + 150
    b.shape("book", [(nx - 104, ny), (nx + 70, ny - 16), (nx + 82, ny + 200), (nx - 92, ny + 216)], (150, 140, 116))
    b.shape("bookcover", [(nx - 104, ny), (nx - 92, ny + 216), (nx - 80, ny + 216), (nx - 92, ny - 1)], (30, 40, 34))
    for i in range(6):
        y = ny + 30 + i * 26
        b.line([(nx - 76, y - i * 0.0), (nx + 64, y - 13)], 2, (96, 92, 84, 255))
    b.shape("skinhand", [(nx + 50, ny + 60), (nx + 106, ny + 52), (nx + 116, ny + 112), (nx + 90, ny + 140), (nx + 52, ny + 132)], skin)
    for i in range(3):
        b.line([(nx + 56, ny + 78 + i * 18), (nx + 104, ny + 72 + i * 18)], 2, (60, 48, 42, 255))
    # face: bright eyes; keen = wide, brows up, open grin
    ey = y0 + HH * 0.53; ew, eh = 50, 20
    for k in (-1, 1):
        b.eye((cx + k * hw * 0.42, ey), ew, eh, (110, 128, 104), (176, 172, 160), open_=1.1 if keen else 0.82, side=k, look=0.2 if keen else 0.0)
        b.brow((cx + k * hw * 0.42, ey - eh * (2.1 if keen else 1.6)), 56, -4 if keen else 1, hair, th=9, arch=9 if keen else 5, side=k)
    b.nose((cx + 4, y0 + HH * 0.71), 52, (140, 120, 104), (40, 32, 28))
    if keen:
        b.mouth((cx + 4, y0 + HH * 0.85), 54, 10, (34, 20, 22), lip=(140, 104, 94), open_=11, teeth=(220, 214, 200))
    else:
        b.mouth((cx + 4, y0 + HH * 0.85), 42, 3, (34, 20, 22), th=4)
    for x, y in ((-30, 0.62), (-22, 0.66), (28, 0.63), (36, 0.67), (-4, 0.64)):   # freckles
        b.dot((cx + x * 1.4, y0 + HH * y), 2.2, (60, 46, 38, 160))
    return b.render({"who": "linus", "expr": expr})


BUSTS = {
    "ione": lambda: ione("neutral"), "ione_hungry": lambda: ione("hungry"),
    "tamsin": lambda: tamsin("neutral"), "tamsin_grin": lambda: tamsin("grin"),
    "crane": lambda: crane("neutral"), "crane_smile": lambda: crane("smile"),
    "ruth": lambda: ruth("neutral"), "ruth_stern": lambda: ruth("stern"),
    "wren": lambda: wren("deadpan"), "wren_delight": lambda: wren("delight"),
    # round 4 (spec iter_04 Package 5 item 5)
    "pell": lambda: pell("neutral"), "pell_stern": lambda: pell("stern"),
    "hester": lambda: hester("neutral"), "hester_smile": lambda: hester("smile"),
    "ione_soft": lambda: ione("soft"), "ione_after": lambda: ione("after"),
    "tamsin_tired": lambda: tamsin("tired"), "tamsin_reckon": lambda: tamsin("reckon"),
    "crane_cold": lambda: crane("cold"), "wren_sad": lambda: wren("sad"),
    # round 5 (spec iter_05 Package 5 item 6)
    "abena": lambda: abena("neutral"), "abena_worried": lambda: abena("worried"),
    "linus": lambda: linus("neutral"), "linus_keen": lambda: linus("keen"),
}


def sheet(names, out="sheet4_busts.jpg"):
    tiles = []
    for n in names:
        im = Image.open(os.path.join(OUT, n + ".png"))
        bg = Image.new("RGBA", im.size, (56, 70, 78, 255))           # a mid night tone like the graded backgrounds
        bg.alpha_composite(im); d = ImageDraw.Draw(bg); d.text((10, 10), n, fill=(255, 255, 255, 255))
        tiles.append(bg.convert("RGB").resize((400, 450), Image.LANCZOS))
    cols = 5; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 400, rows * 450), (0, 0, 0))
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * 400, (i // cols) * 450))
    p = os.path.join(ROOT, "art_src", out); sh.save(p, quality=86)
    print("sheet", p)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = sys.argv[1:] or list(BUSTS)
    for n in names:
        im, info = BUSTS[n]()
        im.save(os.path.join(OUT, n + ".png"), pnginfo=info, optimize=True)
        print(n, im.size, os.path.getsize(os.path.join(OUT, n + ".png")) // 1024, "KB")
    # a partial run (named busts) writes its own sheet, so it never overwrites the round-4 sheet of all busts
    sheet(list(BUSTS), "sheet4_busts.jpg") if not sys.argv[1:] else sheet(names, "sheet5_busts.jpg")
