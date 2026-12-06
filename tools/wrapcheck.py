#!/usr/bin/env python3
"""ADV lines that wrap to 4+ lines in the 3-line textbox (Cormorant 29 px, 1,020 px box; greedy wrap at W px).
Ren'Py's own wrap fitted 1,014 px of PIL width in a line (iter 04 dialogue2 shot), so W = int(sys.argv[1]) if len(sys.argv) > 1 else 1012 leaves a small margin.
NVL lines (speaker nv) are skipped. Exit 1 if any line is found.   python3 tools/wrapcheck.py [W]"""
import re, glob, sys
os_ = __import__("os"); os_.chdir(os_.path.dirname(os_.path.dirname(os_.path.abspath(__file__))))
from PIL import ImageFont
f = ImageFont.truetype("game/fonts/CormorantGaramond-Regular.ttf", 29)
W = int(sys.argv[1]) if len(sys.argv) > 1 else 1016
def lines(t):
    words = [w for w in re.split(r"(?<=[ \-\u2014])", t) if w]; n = 1; cur = ""
    for w in words:
        c = cur + w
        if f.getlength(c.rstrip()) > W and cur:
            n += 1; cur = w
        else:
            cur = c
    return n
pat = re.compile(r'^\s*(?:[a-z_]+\s+)?(?:[a-z_]+\s+)?"((?:[^"\\]|\\.)*)"\s*(?:with \w+)?\s*$')
bad = []
for p in sorted(glob.glob("game/script/*.rpy")):
    for i, l in enumerate(open(p), 1):
        m = pat.match(l)
        if not m: continue
        s = l.strip()
        if s.startswith(("show", "play", "scene", "jump", "call", "$", "image", "define", "menu", "label", "hide", "voice", "queue", "stop")): continue
        t = re.sub(r"\{[^}]*\}", "", m.group(1)).replace('\\"', '"')
        if len(t) < 200: continue
        n = lines(t)
        if n >= 4 and not s.startswith("nv "):
            bad.append(1); print(p, i, n, len(t), t[:60])
print("wrapcheck: %d ADV lines over 3 lines (W=%d)" % (len(bad), W))
sys.exit(1 if bad else 0)
