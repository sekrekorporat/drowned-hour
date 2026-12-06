"""Checks for round-3 inserts and backgrounds (spec iter_03 Package 5).

inserts: 1280x720, JPEG, opaque, <= 300 KB, subject box (art_src/inserts_subject.json) >= 40 % of the frame height.
backgrounds: <name>.jpg 1280x720 and <name>_wide.jpg 1440x810, mean luminance 18-60 (round 4: per-room ranges), <= 1 MB.

  python3 tools/art/insert_check.py
"""
import json, os, sys
import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
INS = ["bite", "loaf", "tiller", "almanac_page", "sp2_eyes_streak", "sp2_barb_wrist", "sp1_crane_close",
       "coin_palm", "watch_stopped", "bell_rope", "cuff_marks", "punch", "lance_barb", "noodle_bowl", "gazette",
       "ione_kneel", "map_pins", "rsvp_card", "bell_falling", "white_strand", "guest_book", "gala_gloves",   # + round 4
       "sp3_crane_low", "joss_echo", "lamp_glasses", "ione_eyes_1", "ione_eyes_2"]                       # + round 5
BGS = ["bakery", "arcades", "old_bridge", "barge_cabin", "bell_stair", "exchange_hall",
       "lighthouse_lamp", "market_low_water"]                                                           # + round 5
# luminance range per background (spec iter_04 P5 item 3); default 18-60
RANGE = {"barge_cabin": (25, 50), "bell_stair": (18, 60), "exchange_hall": (40, 90),
         "lighthouse_lamp": (30, 45), "market_low_water": (25, 40)}                                     # round 5: spec iter_05 P5 item 5
bad = 0
subj = json.load(open(os.path.join(ROOT, "art_src", "inserts_subject.json")))
for n in INS:
    p = os.path.join(ROOT, "game", "images", "inserts", n + ".jpg")
    if not os.path.exists(p):
        print(f"{n:16s} MISSING"); bad += 1; continue
    im = Image.open(p); kb = os.path.getsize(p) / 1024
    box = subj.get(n); hfrac = (box[3] - box[1] + 1) / im.size[1] if box else 0
    ok = im.size == (1280, 720) and im.format == "JPEG" and im.mode == "RGB" and kb <= 300 and hfrac >= 0.40
    bad += not ok
    print(f"{n:16s} {im.size[0]}x{im.size[1]} {im.format} {im.mode} {kb:5.0f} KB  subject {hfrac*100:3.0f}% of height  {'OK' if ok else 'FAIL'}")
for n in BGS:
    for suf, size in (("", (1280, 720)), ("_wide", (1440, 810))):
        p = os.path.join(ROOT, "game", "images", "bg", n + suf + ".jpg")
        if not os.path.exists(p):
            print(f"{n + suf:16s} MISSING"); bad += 1; continue
        im = Image.open(p); kb = os.path.getsize(p) / 1024
        a = np.asarray(im.convert("RGB")).astype(np.float32)
        lum = float((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean())
        lo, hi = RANGE.get(n, (18, 60))
        ok = im.size == size and lo <= lum <= hi and kb <= 1024
        bad += not ok
        print(f"{n + suf:16s} {im.size[0]}x{im.size[1]} {kb:5.0f} KB  mean lum {lum:4.1f} ({lo}-{hi})  {'OK' if ok else 'FAIL'}")
print("ALL OK" if not bad else f"{bad} FAILED")
sys.exit(1 if bad else 0)
