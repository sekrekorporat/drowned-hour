#!/usr/bin/env python3
"""Smallest text rows in a shot: finds horizontal text lines (runs of rows with bright ink) in a region and prints
their ink heights. Usage: measure_rows.py shot.png x0 y0 x1 y1 [thr]"""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
x0, y0, x1, y1 = map(int, sys.argv[2:6]); thr = int(sys.argv[6]) if len(sys.argv) > 6 else 110
sub = im[y0:y1, x0:x1].max(axis=2)
rows = (sub > thr).sum(axis=1) > 0
runs = []; start = None
for i, r in enumerate(list(rows) + [False]):
    if r and start is None: start = i
    if not r and start is not None: runs.append((start + y0, i - start)); start = None
hs = [h for _, h in runs if h >= 4]
print(sys.argv[1].split('/')[-1], "lines", len(hs), "ink heights", sorted(hs)[:12], "min", min(hs) if hs else None)
