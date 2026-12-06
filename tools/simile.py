#!/usr/bin/env python3
"""Simile rate per file: "like" / "as if" / "as though" per 1,000 words, counted on every quoted string of a script
file (dialogue, narration, NVL, menu choices; text tags removed), minus "like" used as a verb (I'd like, would like,
you like, to like...). Also counts "the way a".   python3 tools/simile.py game/script/ch4a.rpy [...]"""
import re, sys

def strings(path):
    out = []
    for line in open(path, encoding="utf-8"):
        l = line.strip()
        if l.startswith("#") or l.startswith("$") or l.startswith("define ") or l.startswith("image "):
            continue
        for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', l):
            t = m.group(1)
            if t.startswith("audio/") or t.startswith("images/") or t.startswith("fonts/") or " " not in t:
                continue
            out.append(re.sub(r"\{[^}]*\}", "", t).replace('\\"', '"'))
    return " ".join(out)

VERB = r"(?:'d|would|wouldn't|don't|didn't|do|does|you|i|they|we|she|he|to|not) like\b"

def rate(path):
    txt = strings(path)
    low = txt.lower()
    words = len(txt.split())
    n = (len(re.findall(r"\blike\b", low)) - len(re.findall(VERB, low))
         + len(re.findall(r"\bas if\b", low)) + len(re.findall(r"\bas though\b", low)))
    way = len(re.findall(r"\bthe way a\b", low))
    return words, n, (n * 1000.0 / words if words else 0.0), way

if __name__ == "__main__":
    for p in sys.argv[1:]:
        w, n, r, way = rate(p)
        print("%s words %d similes %d rate %.2f the-way-a %d" % (p, w, n, r, way))
