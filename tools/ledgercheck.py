#!/usr/bin/env python3
"""THE DROWNED HOUR · drowning-ledger continuity check (round 5, LEAD 04 MUST 1).

The canon table lives in SPEC.md ("The drowning ledger (canon)"):
  1 Tobias Wend  Lampwick landing  200 yd   2 Albert  Stockade steps  160 yd
  3 Joss         Cooper's Stair    120 yd   4 Peter   Tallow stair     80 yd
Night 1 morning = 2 dead (SECOND), Night 2 = 3 (THIRD), Night 3 = 4 (FOURTH).

Usage: python3 tools/ledgercheck.py <game dir>     exit 1 on any fault, else prints "ledger OK (N lines checked)".
Fails on: Rook's Stair, "lamplighter recovered", "three hundred yards"; a Gazette headline "<ORDINAL> DROWNING"
whose ordinal does not match its chapter's night (ch1 SECOND, ch2 THIRD, ch3 FOURTH; none after ch3); a yard
figure written next to a stair name that differs from the table; a bare run of yard figures that is not the
table's order (200, 160, 120, 80).
"""
import os
import re
import sys

YARDS = {"lampwick": 200, "stockade": 160, "cooper": 120, "tallow": 80}
STAIR_RE = re.compile(r"(Lampwick landing|Lampwick Bridge landing|Stockade steps|Stockade stair|Cooper's Stair|"
                      r"Cooper's|Tallow stair|Tallow Stair|Tallow)", re.I)
NUM_WORDS = [
    ("three hundred", 300), ("two hundred and forty", 240), ("two hundred", 200),
    ("a hundred and sixty", 160), ("one hundred and sixty", 160), ("a hundred and twenty", 120),
    ("one hundred and twenty", 120), ("a hundred and twenty", 120), ("a hundred", 100), ("one hundred", 100),
    ("eighty", 80), ("forty", 40),
]
YARD_RE = re.compile(r"(three hundred|two hundred and forty|two hundred|(?:a|one) hundred and sixty|"
                     r"(?:a|one) hundred and twenty|(?:a|one) hundred|eighty|\b\d{2,3}\b)(?=\s*(?:yards|yd|\.|,|\s+last))",
                     re.I)
BANNED = [(re.compile(r"Rook's Stair", re.I), "Rook's Stair is not on the ledger"),
          (re.compile(r"lamplighter recovered", re.I), "the lamplighter was cut from the ledger"),
          (re.compile(r"three hundred yards", re.I), "no ledger stair is 300 yards from the booth")]
ORD = {"ch1": "SECOND", "ch2": "THIRD", "ch3": "FOURTH"}
HEAD_RE = re.compile(r"\b(FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH)\s+DROWNING\b")


def val(word):
    w = word.lower()
    if w.isdigit():
        return int(w)
    for k, v in NUM_WORDS:
        if w == k:
            return v
    return None


def key(stair):
    s = stair.lower()
    for k in YARDS:
        if k in s:
            return k
    return None


def main():
    game = sys.argv[1] if len(sys.argv) > 1 else "game"
    faults, checked = [], 0
    files = []
    for root, _, names in os.walk(os.path.join(game, "script")):
        files += [os.path.join(root, n) for n in names if n.endswith(".rpy")]
    for path in sorted(files):
        base = os.path.basename(path)
        chap = base[:3] if base.startswith("ch") else None
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            if line.lstrip().startswith("#"):
                continue
            where = f"{path}:{i}"
            hit = False
            for rx, why in BANNED:
                if rx.search(line):
                    faults.append(f"{where}: {why}: {rx.pattern}")
            for m in HEAD_RE.finditer(line):
                hit = True
                want = ORD.get(chap)
                if want is None:
                    faults.append(f"{where}: '{m.group(0)}' in a file with no ledger night (only ch1-ch3 print one)")
                elif m.group(1) != want:
                    faults.append(f"{where}: headline '{m.group(0)}' but {chap} is the {want.lower()} drowning")
            if not re.search(r"yards|yd\b", line) and not (STAIR_RE.search(line) and YARD_RE.search(line)):
                if STAIR_RE.search(line):
                    checked += 1
                checked += hit
                continue
            hit = True
            stairs = [(m.start(), key(m.group(0))) for m in STAIR_RE.finditer(line) if key(m.group(0))]
            figs = [(m.start(), val(m.group(1))) for m in YARD_RE.finditer(line)]
            figs = [(p, v) for p, v in figs if v is not None]
            if stairs and figs:
                for p, v in figs:
                    before = [s for s in stairs if s[0] < p]
                    st = (before[-1] if before else stairs[0])[1]
                    if v in (200, 160, 120, 80, 300) and YARDS[st] != v:
                        faults.append(f"{where}: {st} is {YARDS[st]} yards from the booth, the line says {v}")
            elif len(figs) >= 2:
                seq = [v for _, v in figs]
                canon = [200, 160, 120, 80]
                if seq != canon[:len(seq)]:
                    faults.append(f"{where}: yard run {seq} is not the ledger order {canon}")
            checked += 1
    if faults:
        print("\n".join(faults))
        print(f"ledger FAIL ({len(faults)} faults, {checked} lines checked)")
        return 1
    print(f"ledger OK ({checked} lines checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
