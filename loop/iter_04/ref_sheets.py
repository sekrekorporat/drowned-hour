#!/usr/bin/env python3
"""Round 4 reference sheets: ours (left, LEAD's own shot; falls back to the dev shot) | reference (right half of the
round 2 sheet = the same reference frame). Output iter_04/ref/<view>.jpg (local only, gitignored: reference frames are
analysis material and never enter the repo or a build). Same method as iter_03/ref_sheets.py, plus the Night 3 views."""
import os
from PIL import Image, ImageDraw, ImageFont
L = "/work/vn/loop"; out = f"{L}/iter_04/ref"; os.makedirs(out, exist_ok=True)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
pairs = {  # our view -> round 2 sheet that holds the reference frame on its right half
 "title": "title", "dialogue": "dialogue", "dialogue2": "dialogue", "nvl": "nvl", "bite": "nvl", "choice": "choice",
 "timed": "choice", "sp1": "sp1", "sp2": "sp2", "sp3": "sp2", "skit": "skit", "ending3": "ending",
 "gala1": "sp1", "gala7": "dialogue", "bell2": "sp2", "bell6": "sp1", "lighter": "nvl", "padlock": "choice"}
for view, refv in pairs.items():
    ours = None
    for d in ("eval", "dev"):
        p = f"{L}/iter_04/shots/{d}/{view}.png"
        if os.path.exists(p): ours = (p, d); break
    if not ours: print("missing", view); continue
    a = Image.open(ours[0]).convert("RGB").resize((960, 540), Image.LANCZOS)
    sheet = Image.new("RGB", (1920, 580), "black"); sheet.paste(a, (0, 0))
    r = Image.open(f"{L}/iter_02/ref/{refv}.jpg").convert("RGB")
    sheet.paste(r.crop((960, 0, 1920, 540)), (960, 0))
    ImageDraw.Draw(sheet).text((20, 548), f"{view.upper()}: ours round 4 ({ours[1]} shot, left) | reference frame of round 2 sheet '{refv}' (right)", fill="white", font=font)
    sheet.save(f"{out}/{view}.jpg", quality=88); print("ok", view, ours[1])
