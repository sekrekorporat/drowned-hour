#!/usr/bin/env python3
"""Every shipped asset gets its own CREDITS.md line.

  python3 tools/credits_index.py          rewrite the "File index" section of CREDITS.md
  python3 tools/credits_index.py --check  exit 1 if any asset under game/ has no line (or an unknown folder)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRED = os.path.join(ROOT, "CREDITS.md")
EXT = (".png", ".jpg", ".jpeg", ".webp", ".ogg", ".opus", ".mp3", ".wav", ".ttf", ".otf", ".webm")
START, END = "<!-- file-index:start -->", "<!-- file-index:end -->"

BG = {
    "pier_nine": "Dahl, Copenhagen Harbor by Moonlight, 1846, Met Open Access (see Backgrounds round 2)",
    "harbour_night": "Roqueplan, View of a City at Night, 1831, Cleveland CC0 (round 2)",
    "street_rain": "Buhot, Winter Morning on the Quays, c. 1880, Cleveland CC0 (round 2)",
    "gantry": "Bone, Leeds Warehouses, 1905, Cleveland CC0 (round 2)",
    "office": "Fix, Interior of a Smoking-Room or Club-Room, 1878, Met Open Access (round 2)",
    "barge_morning": "Boudin, View of Bordeaux, 1874, Cleveland CC0 (round 2)",
    "canal_night": "Bacher, Rainy Night, Venice, 1880, Cleveland CC0 (round 2)",
    "pier_blue": "Haden, Little Calais Pier, 1865, Cleveland CC0 (round 2)",
    "quay_day": "Canaletto, View Bridge Venice, public domain (kept from round 1)",
    "high_water": "Rijksmuseum, Brug in Rotterdam bij nacht, CC0 (kept from round 1)",
    "booth": "own procedural art, tools/art/make_proc.py booth(), CC0",
    "bakery": "Whistler, The Kitchen, 1858, Cleveland CC0 (round 3)",
    "arcades": "Meryon, The New Bridge and the Samaritaine, 1855, Cleveland CC0 (round 3)",
    "old_bridge": "Blum, Venetian Canal and Bridges, 1886, Cleveland CC0 (round 3)",
    "barge_cabin": "Rembrandt, St. Jerome in a Dark Chamber, 1642, Met Open Access CC0 (round 4)",
    "bell_stair": "Quaglio, Outer Staircase of a Gothic Ruin, 1830, Cleveland CC0 (round 4)",
    "exchange_hall": "Duclos after Saint-Aubin, Le Bal Pare, 1774, Met Open Access CC0 (round 4)",
    "lighthouse_lamp": "own procedural art, tools/art/make_night4.py (round 5), CC0",
    "market_low_water": "own procedural art, tools/art/make_night4.py (round 5), CC0",
}
# round 4: single files whose source differs from their folder's default
FILES = {
    "game/audio/sfx/amb_gala.ogg": "own work, ffmpeg brown noise 200-1200 Hz, tremolo, crossfaded loop, -28 LUFS (round 4), CC0",
    "game/audio/sfx/amb_room.ogg": "own work, ffmpeg brown noise 40-350 Hz, crossfaded loop, -30 LUFS (round 4), CC0",
    "game/audio/sfx/bell_far_089.ogg": "own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.89 with ffmpeg (round 4), CC0",
    "game/audio/sfx/bell_far_075.ogg": "own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.75 with ffmpeg (round 4), CC0",
    "game/audio/sfx/bell_far_067.ogg": "own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.67 with ffmpeg (round 4), CC0",
    "game/audio/sfx/whoosh.ogg": "own synthesis, tools/sfx/make_sfx.py, lowered 6 dB with ffmpeg (round 4), CC0",
}
for _n in ("chase_piers", "ferry_bow", "bridge_parapet", "ledger_line_1", "ledger_line_2", "ledger_line_3", "ledger_line_4"):
    FILES["game/images/fx/%s.png" % _n] = "own work, tools/art/make_scenery4.py (round 4), CC0"
for _n in ("crowd_far", "crowd_near"):
    FILES["game/images/fx/%s.png" % _n] = "own work, tools/art/make_crowd4.py (round 4), CC0"
for _n in ("ione_kneel", "map_pins", "rsvp_card", "bell_falling", "white_strand", "guest_book", "gala_gloves"):
    FILES["game/images/inserts/%s.jpg" % _n] = "own work, tools/art/make_inserts4.py (round 4), CC0"
for _n in ("pell", "pell_stern", "hester", "hester_smile", "ione_soft", "ione_after", "tamsin_tired", "tamsin_reckon",
           "crane_cold", "wren_sad"):
    FILES["game/images/bust/%s.png" % _n] = "own work, tools/art/make_bust.py (round 4), CC0"
# round 5 (SIDE A, iteration 5): redrawn and new files
for _n in ("map_pins", "sp3_crane_low", "joss_echo"):
    FILES["game/images/inserts/%s.jpg" % _n] = "own work, tools/art/make_art5.py (round 5), CC0"
for _n in ("ledger_line_1", "ledger_line_2", "ledger_line_3", "ledger_line_4", "constance_bow_ione"):
    FILES["game/images/fx/%s.png" % _n] = "own work, tools/art/make_art5.py (round 5), CC0"
for _n in ("crane", "crane_smile", "crane_cold", "abena", "abena_worried", "linus", "linus_keen"):
    FILES["game/images/bust/%s.png" % _n] = "own work, tools/art/make_bust.py (round 5), CC0"
for _n in ("lamp_glasses", "ione_eyes_1", "ione_eyes_2"):
    FILES["game/images/inserts/%s.jpg" % _n] = "own work, tools/art/make_night4.py (round 5), CC0"
FILES["game/images/fg/market_lanterns.png"] = "own work, tools/art/make_night4.py (round 5), CC0"
for _n in ("echo_sellers_a", "echo_sellers_b"):
    FILES["game/images/sprites/%s.png" % _n] = "own work, tools/art/make_night4.py (round 5), CC0"
for _n in ("thrall_a", "thrall_b"):
    FILES["game/images/sprites/%s.png" % _n] = "own work, tools/art/make_fig.py docker kinds (round 5), CC0"
for _n in ("heartbeat", "impact", "splash", "steps_boards", "drawer", "boom", "door"):
    FILES["game/audio/sfx/%s.ogg" % _n] = "own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0"
DIRS = {
    "game/audio/music": "original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)",
    "game/audio/sfx": "own synthesis, tools/sfx/make_sfx.py, CC0",
    "game/images/sprites": "own work, tools/art/make_fig.py, CC0",
    "game/images/cutins": "own work, tools/art/make_fig_scenes.py, CC0",
    "game/images/fg": "own work, tools/art/make_fig_scenes.py, CC0",
    "game/images/fx": "own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0",
    "game/images/bust": "own work, tools/art/make_bust.py (round 3), CC0",
    "game/images/inserts": "own work, tools/art/make_inserts.py (round 3), CC0",
    "game/images/ui": "own work, tools/art/make_ui.py, CC0",
    "game/gui": "own work, tools/art/make_ui.py, CC0",
    "game/fonts/Cormorant": "Cormorant Garamond, Christian Thalmann, SIL OFL 1.1",
    "game/fonts/IBMPlex": "IBM Plex, IBM, SIL OFL 1.1",
}


def assets():
    out = []
    for d, _, fs in os.walk(os.path.join(ROOT, "game")):
        if "/cache" in d or "/saves" in d:
            continue
        for f in fs:
            if f.lower().endswith(EXT):
                out.append(os.path.relpath(os.path.join(d, f), ROOT))
    return sorted(out)


def credit(path):
    if path in FILES:
        return FILES[path]
    if path.startswith("game/images/bg/"):
        stem = re.sub(r"_wide$", "", os.path.splitext(os.path.basename(path))[0])
        return BG.get(stem)
    for k in sorted(DIRS, key=len, reverse=True):
        if path.startswith(k):
            return DIRS[k]
    return None


def main():
    files = assets()
    missing = [p for p in files if credit(p) is None]
    text = open(CRED, encoding="utf-8").read()
    if "--check" in sys.argv:
        idx = text.split(START, 1)[1].split(END, 1)[0] if START in text else ""
        unlisted = [p for p in files if "`%s`" % p not in idx]
        bad = missing + [p for p in unlisted if p not in missing]
        print("credits index: %d assets, %d without a CREDITS line" % (len(files), len(bad)))
        for p in bad[:40]:
            print("  NO CREDIT:", p)
        sys.exit(1 if bad else 0)
    if missing:
        print("unknown folder for:", *missing, sep="\n  ")
        sys.exit(1)
    lines = [START, "## File index (every shipped asset, one line each)", "",
             "Generated by `python3 tools/credits_index.py`; `tools/check.sh` fails if a file under game/ has no line here.", ""]
    lines += ["- `%s` — %s" % (p, credit(p)) for p in files]
    lines.append(END)
    block = "\n".join(lines)
    if START in text:
        text = text.split(START, 1)[0] + block + text.split(END, 1)[1]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    open(CRED, "w", encoding="utf-8").write(text)
    print("CREDITS.md file index: %d lines" % len(files))


if __name__ == "__main__":
    main()
