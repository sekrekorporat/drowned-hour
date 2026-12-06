#!/usr/bin/env python3
"""P1 acceptance check for the drawn figures.

1. Silhouette distinctness: every pair of idle figures, aligned at the feet and scaled
   to the same height, must have mask IoU < 0.75.
2. Interior detail: each sprite must hold >= 8 connected detail shapes inside the
   silhouette (seams, buttons, cuffs, eyes, accents), the rim excluded.
Prints one line per check and exits 1 on any failure.
"""
import itertools
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

D = os.path.join(os.path.dirname(__file__), "..", "..", "game", "images", "sprites")
IDLE = ["ione", "tamsin", "crane", "ruth", "wren", "pell", "abena", "pim", "linus", "courier", "cabman", "constable"]
ALL = IDLE + ["ione_guard", "ione_lunge", "tamsin_lean", "tamsin_arms", "crane_offer", "crane_tip", "ruth_write",
              "wren_delight", "pell_point", "abena_ladle", "pim_point", "linus_lean", "courier_fall", "sorin_lying"]
BODY = np.array([13, 20, 28])


def load(n):
    return np.asarray(Image.open(os.path.join(D, n + ".png")).convert("RGBA")).astype(np.int16)


def mask_norm(a, H=400, W=300):
    m = a[..., 3] > 128
    ys, xs = np.where(m)
    m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = m.shape
    nw = max(1, int(round(w * H / h)))
    im = Image.fromarray((m * 255).astype(np.uint8)).resize((nw, H), Image.BILINEAR)
    out = np.zeros((H, max(W, nw)), bool)
    x0 = (out.shape[1] - nw) // 2
    out[:, x0:x0 + nw] = np.asarray(im) > 127
    return out


def iou(a, b):
    W = max(a.shape[1], b.shape[1])
    def pad(m):
        p = np.zeros((m.shape[0], W), bool); x0 = (W - m.shape[1]) // 2; p[:, x0:x0 + m.shape[1]] = m; return p
    a, b = pad(a), pad(b)
    return (a & b).sum() / max(1, (a | b).sum())


def details(a):
    m = a[..., 3] > 128
    inner = ndimage.binary_erosion(m, iterations=7)
    px = a[..., :3][inner]
    q = (px // 8).astype(np.int32); key = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    mode = np.bincount(key).argmax(); body = np.array([mode // 4096, (mode // 64) % 64, mode % 64]) * 8 + 4
    diff = np.abs(a[..., :3] - body).sum(axis=2) > 36
    lab, n = ndimage.label(inner & diff)
    if n == 0:
        return 0
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    return int((sizes >= 6).sum())


def main():
    bad = 0
    masks = {n: mask_norm(load(n)) for n in IDLE}
    worst = (0, None)
    for a, b in itertools.combinations(IDLE, 2):
        v = iou(masks[a], masks[b])
        if v > worst[0]:
            worst = (v, (a, b))
        if v >= 0.75:
            print(f"FAIL iou {a}/{b} = {v:.3f}"); bad += 1
    print(f"iou: {len(IDLE)} idle figures, worst pair {worst[1]} = {worst[0]:.3f} (limit < 0.75)")
    for n in ALL:
        k = details(load(n))
        tag = "ok  " if k >= 8 else "FAIL"
        if k < 8:
            bad += 1
        print(f"{tag} details {n}: {k}")
    print("FIG CHECK OK" if not bad else f"FIG CHECK FAILED ({bad})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
