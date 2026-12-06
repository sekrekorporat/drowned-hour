#!/usr/bin/env python3
"""Gala crowd planes for Night 3 (round 4): crowd_far.png and crowd_near.png.

Own work, CC0. Drawn with PIL: overlapping guest silhouettes (head, neck,
sloped shoulders, some top hats, buns, a feather, a raised glass), built at
2x and downscaled so the edges are soft. The plane is 2600 px wide so it can
drift 1,200 px left over the scene without showing its end.

    python3 tools/art/make_crowd4.py            # writes game/images/fx/crowd_*.png
"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "game", "images", "fx")
W, H = 2600, 720
S = 2  # supersample


def guest(d, cx, top, scale, r, ink):
    """One guest, head top at y=top (2x coordinates), body to the bottom edge."""
    hw = int(15 * scale)          # head half-width
    hh = int(19 * scale)          # head half-height
    hy = top + hh
    sh = int(r.uniform(44, 58) * scale)  # shoulder half-width
    neck = int(9 * scale)
    sy = hy + hh + int(8 * scale)  # shoulder line
    # body: sloped shoulders into a straight torso to the bottom
    d.polygon([
        (cx - neck, hy + hh - 2), (cx + neck, hy + hh - 2),
        (cx + sh - int(10 * scale), sy), (cx + sh, sy + int(18 * scale)),
        (cx + sh + int(4 * scale), H * S), (cx - sh - int(4 * scale), H * S),
        (cx - sh, sy + int(18 * scale)), (cx - sh + int(10 * scale), sy),
    ], fill=ink)
    d.ellipse([cx - sh, sy - int(6 * scale), cx - sh + int(26 * scale), sy + int(30 * scale)], fill=ink)
    d.ellipse([cx + sh - int(26 * scale), sy - int(6 * scale), cx + sh, sy + int(30 * scale)], fill=ink)
    d.ellipse([cx - hw, hy - hh, cx + hw, hy + hh], fill=ink)
    kind = r.random()
    if kind < 0.28:   # top hat
        bw = int(26 * scale)
        d.rectangle([cx - bw, hy - hh + int(4 * scale), cx + bw, hy - hh + int(10 * scale)], fill=ink)
        d.rectangle([cx - int(16 * scale), hy - hh - int(34 * scale), cx + int(16 * scale), hy - hh + int(6 * scale)], fill=ink)
    elif kind < 0.50:  # hair up in a bun
        d.ellipse([cx - int(10 * scale), hy - hh - int(14 * scale), cx + int(10 * scale), hy - hh + int(6 * scale)], fill=ink)
        if r.random() < 0.3:  # a feather
            d.polygon([(cx + int(6 * scale), hy - hh - int(6 * scale)), (cx + int(30 * scale), hy - hh - int(52 * scale)),
                       (cx + int(14 * scale), hy - hh - int(4 * scale))], fill=ink)
    elif kind < 0.62:  # bowler / short crown
        d.ellipse([cx - int(22 * scale), hy - hh + int(2 * scale), cx + int(22 * scale), hy - hh + int(12 * scale)], fill=ink)
        d.ellipse([cx - int(15 * scale), hy - hh - int(14 * scale), cx + int(15 * scale), hy - hh + int(10 * scale)], fill=ink)
    if r.random() < 0.12:  # a raised arm with a glass
        side = 1 if r.random() < 0.5 else -1
        ax = cx + side * sh
        gx = ax + side * int(22 * scale)
        gy = sy - int(40 * scale)
        d.line([(ax, sy + int(12 * scale)), (gx, gy)], fill=ink, width=int(14 * scale))
        d.polygon([(gx - int(8 * scale), gy - int(26 * scale)), (gx + int(8 * scale), gy - int(26 * scale)), (gx, gy - int(6 * scale))], fill=ink)
        d.line([(gx, gy - int(6 * scale)), (gx, gy + int(4 * scale))], fill=ink, width=max(2, int(3 * scale)))


def plane(seed, top0, top1, scale0, scale1, rgb, alpha, blur, rows, step):
    r = random.Random(seed)
    img = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(img)
    # staggered rows so the mass has depth; a back row is a touch smaller and higher
    for dy, sc in rows:
        x = r.randint(0, 60) * S
        while x < (W + 80) * S:
            scale = r.uniform(scale0, scale1) * sc * S
            top = (r.randint(top0, top1) + dy) * S
            guest(d, x, top, scale, r, 255)
            x += int(r.uniform(*step) * scale)
    img = img.resize((W, H), Image.LANCZOS)
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    a = img.point(lambda v: v * alpha // 255)
    out = Image.new("RGBA", (W, H), rgb + (0,))
    out.putalpha(a)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    # far: small guests, heads around y 280-340, two rows, soft; near: big guests, heads lower, gaps between them
    far = plane(31, 290, 340, 0.72, 0.86, (18, 13, 10), 0xcc, 1.8, ((-30, 0.9), (0, 1.0)), (70, 110))
    near = plane(57, 360, 420, 1.3, 1.5, (7, 5, 4), 0xee, 0.6, ((0, 1.0),), (120, 190))
    far.save(os.path.join(OUT, "crowd_far.png"), optimize=True)
    near.save(os.path.join(OUT, "crowd_near.png"), optimize=True)
    for n in ("crowd_far", "crowd_near"):
        p = os.path.join(OUT, n + ".png")
        print(p, os.path.getsize(p))


if __name__ == "__main__":
    sys.exit(main())
