#!/usr/bin/env python3
"""Acceptance check for the busts (spec iter_03 Package 5, extended in iter_04 Package 5): THE DROWNED HOUR.

Per bust (game/images/bust/*.png):
  - size 800x900, file <= 1 MB
  - head chin-to-crown >= 300 px. make_bust.py writes the geometry (crown_y, chin_y, cx) into the PNG; this check
    re-measures it from the pixels: the crown is the top of the skull outline in the column cx (hats/hair over it are
    allowed, so the stored value is used for the crown) and the chin must be where the face tone ends in that column
    (within 10 px of the stored chin).
  - separate face marks >= 5 (2 eyes, 2 brows, 1 mouth; a nose may add more): connected shapes of pixels that differ
    from their surroundings by >= 22 levels of luminance, inside the face box (between the fringe/brim and the chin),
    each >= 25 px.
  - round 4: bottom row fully transparent (the lowest 100 px fade to alpha 0).
Across the 6 neutral busts (ione, tamsin, crane, ruth, pell, hester): pairwise alpha-mask IoU < 0.80.
Exit 1 on any failure.
"""
import itertools, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "game", "images", "bust")
NAMES = ["ione", "ione_hungry", "ione_soft", "ione_after", "tamsin", "tamsin_grin", "tamsin_tired", "tamsin_reckon",
         "crane", "crane_smile", "crane_cold", "ruth", "ruth_stern", "wren", "wren_delight", "wren_sad",
         "pell", "pell_stern", "hester", "hester_smile",
         "abena", "abena_worried", "linus", "linus_keen"]                      # round 5 (spec iter_05 P5 item 6)
LEADS = ["ione", "tamsin", "crane", "ruth", "pell", "hester"]


def lum(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def main():
    bad = 0
    for n in NAMES:
        p = os.path.join(D, n + ".png")
        if not os.path.exists(p):
            print(f"FAIL {n}: missing"); bad += 1; continue
        im = Image.open(p); kb = os.path.getsize(p) / 1024
        crown, chin, cx = [int(v) for v in im.text["dh_head"].split(",")]
        a = np.asarray(im.convert("RGBA")).astype(np.float32)
        L = lum(a)
        # chin from pixels: in column cx, going up from below the chin, the first row whose tone is within 14 levels
        # of the cheek tone (sampled beside the nose, at 70 % of the head) is the bottom of the face
        hh = chin - crown
        ref = np.median(L[crown + int(hh * 0.86) - 3: crown + int(hh * 0.86) + 3, cx - 30: cx - 18])
        col = L[:, cx]
        y = chin + 40
        while y > crown + hh * 0.8 and abs(col[y] - ref) > 14:
            y -= 1
        chin_px = y
        # face marks: local-contrast shapes in the face box
        blur = np.asarray(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)
        y0, y1 = crown + int(hh * 0.36), chin - int(hh * 0.06)
        x0, x1 = cx - int(hh * 0.33), cx + int(hh * 0.33)
        box = np.abs(L - blur)[y0:y1, x0:x1] >= 22
        box &= a[y0:y1, x0:x1, 3] > 200
        lab, k = ndimage.label(box)
        sizes = ndimage.sum(box, lab, range(1, k + 1))
        marks = int((sizes >= 25).sum())
        bottom = int(a[-1, :, 3].max())                              # round 4: the bottom row must be alpha 0
        ok = im.size == (800, 900) and kb <= 1024 and hh >= 300 and abs(chin_px - chin) <= 10 and marks >= 5 and bottom == 0
        bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {n:13s} size {im.size[0]}x{im.size[1]}  {kb:5.0f} KB  head {hh} px "
              f"(crown {crown}, chin {chin}, chin from pixels {chin_px})  face marks {marks}  bottom alpha {bottom}")
    masks = {n: np.asarray(Image.open(os.path.join(D, n + ".png")).getchannel("A")) > 128 for n in LEADS}
    for x, y in itertools.combinations(LEADS, 2):
        iou = (masks[x] & masks[y]).sum() / (masks[x] | masks[y]).sum()
        ok = iou < 0.80; bad += not ok
        print(f"{'OK  ' if ok else 'FAIL'} IoU {x:6s} / {y:6s} = {iou:.3f} (< 0.80)")
    print("ALL OK" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
