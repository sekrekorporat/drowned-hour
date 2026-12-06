#!/bin/bash
# Round-2 background grade (SIDE A 02): one script, one palette for every period source.
#   bg_grade.sh <source.jpg> <out_name> <mode> <crop> [target_mean]
#   mode : night   colour painting/drawing -> night blue-green, warm lights kept warm
#          etch    print on paper (ink lines) -> gradient map, paper = cool night, ink = near-black
#          dawn    misty morning (barge_morning, quay_day): cool shadows, warm mist, mean 70-140
#          office  lamp/daylit interior: brass + green, mean <= 60
#   crop : x,y,w,h as fractions of the source (e.g. 0.30,0.06,0.68,0.78); the box is widened/narrowed
#          to 16:9 around its centre.  Use 0,0,1,1 for the whole sheet.
#   target_mean : mean luminance 0-255 after grading (default night 38, etch 36, dawn 96, office 52)
#   GLOW="x,y,r;x,y,r" (env, optional): warm lamp glows (#eeb25a, additive) at fractions of the 16:9 frame,
#          for lamps the source draws but cannot light (prints). Added after the exposure match.
# Writes game/images/bg/<out>.jpg (1280x720) and <out>_wide.jpg (1440x810) and prints the mean.
# bg_paint.sh (round 1) is left alone; this script does not use kuwahara (painterly sources need none).
set -e
in="$1"; out="$2"; mode="$3"; crop="${4:-0,0,1,1}"; target="${5:-}"
D="$(cd "$(dirname "$0")/../.." && pwd)/game/images/bg"
python3 - "$in" "$D" "$out" "$mode" "$crop" "$target" <<'EOF'
import sys, numpy as np
from PIL import Image, ImageFilter
src, D, out, mode, crop, target = sys.argv[1:7]
Image.MAX_IMAGE_PIXELS = None
im = Image.open(src).convert("RGB")
W, H = im.size
x, y, w, h = [float(v) for v in crop.split(",")]
cx, cy, bw, bh = (x + w / 2) * W, (y + h / 2) * H, w * W, h * H
if bw / bh > 16 / 9: bw = bh * 16 / 9
else: bh = bw * 9 / 16
box = (int(cx - bw / 2), int(cy - bh / 2), int(cx + bw / 2), int(cy + bh / 2))
box = (max(0, box[0]), max(0, box[1]), min(W, box[2]), min(H, box[3]))
im = im.crop(box)
print(f"{out}: crop {box} = {im.size[0]}x{im.size[1]} px of {W}x{H}")
if im.size[0] < 1440: print("WARNING: crop narrower than 1440 px")
im = im.resize((1440, 810), Image.LANCZOS)
a = np.asarray(im).astype(np.float32) / 255.0
L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
def hexc(s): return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255.0
def ss(e0, e1, v): t = np.clip((v - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)
NIGHT_LO, NIGHT_HI = hexc("#03080b"), hexc("#5f8f96")   # ink / paper of the night palette (blue-green)
WARM = hexc("#eeb25a")                                     # lamp colour shared with the figures' rim light
if mode == "etch":
    lo, hi = np.percentile(L, 2), np.percentile(L, 98)
    t = np.clip((L - lo) / max(1e-3, hi - lo), 0, 1)
    rgb = NIGHT_LO + (NIGHT_HI - NIGHT_LO) * t[..., None]
    default = 36
elif mode == "night":
    # warmth of the source pixel (red over blue) decides what stays a lamp
    warm = np.clip((a[..., 0] - a[..., 2]) * 3, 0, 1) * ss(0.45, 0.8, L) * 0.85
    t = ss(0.0, 1.0, L)
    cool = NIGHT_LO + (NIGHT_HI - NIGHT_LO) * t[..., None]
    sat = a * 0.35 + cool * 0.65                       # keep a little of the painting's own colour
    lamp = np.clip(a * 0.3 + WARM * L[..., None] * 0.75, 0, 1)
    rgb = sat * (1 - warm[..., None]) + lamp * warm[..., None]
    default = 38
elif mode == "dawn":
    mist, shade = hexc("#efd5a8"), hexc("#22414a")
    t = ss(0.0, 1.0, L)
    tone = shade + (mist - shade) * t[..., None]
    rgb = a * 0.45 + tone * 0.55
    default = 96
elif mode == "office":
    green, brass = hexc("#16302a"), hexc("#d9a75a")
    t = ss(0.0, 1.0, L)
    tone = hexc("#05090a") + (brass - hexc("#05090a")) * t[..., None]
    tone = tone * 0.75 + green * (1 - t[..., None]) * 0.6
    rgb = a * 0.3 + tone * 0.7
    default = 52
else:
    sys.exit("unknown mode " + mode)
rgb = np.clip(rgb, 0, 1)
# vignette (corners -35 %) before the exposure match, so the mean is what the player sees
yy, xx = np.mgrid[0:810, 0:1440]
r = np.sqrt(((xx - 720) / 720) ** 2 + ((yy - 405) / 405) ** 2) / np.sqrt(2)
rgb = rgb * (1 - 0.35 * ss(0.35, 1.0, r))[..., None]
tgt = float(target) if target else default
def mean_of(g): return float((0.2126 * g[..., 0] + 0.7152 * g[..., 1] + 0.0722 * g[..., 2]).mean() * 255)
lo_g, hi_g = 0.2, 5.0                                   # gamma search to hit the target mean
for _ in range(40):
    g = (lo_g + hi_g) / 2
    if mean_of(rgb ** g) > tgt: lo_g = g
    else: hi_g = g
rgb = rgb ** g
# warm glows for drawn lamps (own work on top of the source)
import os
for spec in filter(None, os.environ.get("GLOW", "").split(";")):
    gx, gy, gr = [float(v) for v in spec.split(",")]
    d = np.sqrt(((xx - gx * 1440) / (gr * 1440)) ** 2 + ((yy - gy * 810) / (gr * 1440)) ** 2)
    core = np.exp(-(d * 3.2) ** 2)
    rgb = np.clip(rgb + WARM * (0.85 * core + 0.18 * np.exp(-d * 2.2))[..., None], 0, 1)
# fine film grain, same seed every run (reproducible files)
rng = np.random.default_rng(7)
rgb = np.clip(rgb + rng.normal(0, 0.012, rgb.shape[:2])[..., None], 0, 1)
img = Image.fromarray((rgb * 255 + 0.5).astype(np.uint8))
img.save(f"{D}/{out}_wide.jpg", quality=90, subsampling=0)
img.resize((1280, 720), Image.LANCZOS).save(f"{D}/{out}.jpg", quality=90, subsampling=0)
print(f"{out}: mode {mode} gamma {g:.2f} mean {mean_of(rgb):.1f}")
EOF
