#!/usr/bin/env python3
"""Measure rendered text in a web shot: stage scale, and the ink height of text rows in given bands.
Usage: measure_text.py shot.png  -> prints stage box, scale and per-band ink heights."""
import sys
import numpy as np
from PIL import Image

im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
H, W, _ = im.shape
lum = im.mean(axis=2)
# stage = non-black area (Ren'Py letterboxes with black)
cols = np.where(lum.max(axis=0) > 12)[0]; rows = np.where(lum.max(axis=1) > 12)[0]
x0, x1, y0, y1 = cols.min(), cols.max(), rows.min(), rows.max()
sw, sh = x1 - x0 + 1, y1 - y0 + 1
s = min(sw / 1280, sh / 720)
print(f"shot {W}x{H}  stage {sw}x{sh} at ({x0},{y0})  scale {s:.4f}")
for name, src in (("dialogue 30", 30), ("name 36", 36), ("quick menu 24", 24), ("choice 30", 30), ("small floor 24", 24)):
    print(f"  {name:>15}: {src * s:.1f} px em")


def ink(band):  # band in source coords (x0,y0,x1,y1); bright pixels = text
    bx0, by0, bx1, by1 = [int(v * s) for v in band]
    sub = lum[y0 + by0:y0 + by1, x0 + bx0:x0 + bx1]
    r = np.where((sub > 150).sum(axis=1) > 0)[0]
    return (r.max() - r.min() + 1) if len(r) else 0


print(f"  dialogue first line ink height (cap top to descender): {ink((190, 555, 1200, 615))} px")
print(f"  quick menu ink height: {ink((400, 690, 900, 720))} px")
