#!/usr/bin/env python3
"""Round 4 visual briefs (LEAD 03): the current shot with numbered boxes and a legend strip underneath.
Run: python3 brief.py  (reads iter_03/shots/eval, falls back to shots/dev)."""
import os
from PIL import Image, ImageDraw, ImageFont
L = "/work/vn/loop"
F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
def shot(view):
    for d in ("eval", "dev"):
        p = f"{L}/iter_03/shots/{d}/{view}.png"
        if os.path.exists(p): return Image.open(p).convert("RGB")
    raise SystemExit("no shot " + view)
def brief(view, boxes, out, title):
    im = shot(view); W, H = im.size
    lines = [title] + [f"{i+1}. {t}" for i, (_, t) in enumerate(boxes)]
    strip = 26 * len(lines) + 16
    sheet = Image.new("RGB", (W, H + strip), "#101010"); sheet.paste(im, (0, 0))
    d = ImageDraw.Draw(sheet)
    for i, (b, _) in enumerate(boxes):
        d.rectangle(b, outline="#ff4d4d", width=3)
        d.rectangle((b[0], b[1], b[0] + 30, b[1] + 30), fill="#ff4d4d"); d.text((b[0] + 8, b[1] + 3), str(i + 1), fill="white", font=F(20))
    for i, t in enumerate(lines):
        d.text((12, H + 8 + 26 * i), t, fill="#ffd27f" if i == 0 else "white", font=F(17))
    sheet.save(f"{L}/iter_04/visual/{out}", quality=90); print("ok", out)

brief("sp3", [((575, 50, 700, 425), "Crane = round 2 mannequin (crane.png at zoom 0.5), feet at y=420 in mid-air: no parapet under him"),
              ((0, 30, 1280, 145), "flat black band (arch_wipe Solid) left on screen: reads as a letterbox, not a stone arch"),
              ((0, 145, 1280, 590), "old_bridge etching at full contrast: no clear bridge line, figure and ground do not separate"),
              ((0, 40, 350, 80), "QA-skip notify (not a bug in play): QA shots must wait 3 s or hide notify")],
      "cur_sp3_annotated.jpg", "SP3 peak NOW. TARGET: Crane (redrawn, face under the brim) stands ON a drawn parapet band at y=300-330; bridge arch reads in 1 s; ferry bow in the bottom 160 px")
brief("timed", [((204, 160, 288, 720), "arcade pillars = Solid rectangles 84 px wide, no capital, no arch"),
                ((844, 160, 928, 720), "same: target = drawn stone piers with arch springers, 2560x720 strip, 3 pier shapes"),
                ((0, 0, 1280, 160), "ferry_bow / roof = stacked Solid rectangles: target = drawn bow (rail, lamp, bell, wet deck) and funnel smoke"),
                ((230, 340, 1050, 445), "timeout takes THIS option (dh_timed_default = 0), the rewarded one: must be 'Hold her straight' (index 1)")],
      "cur_timed_annotated.jpg", "TIMED CHOICE NOW. TARGET: same layout and bar; scenery drawn; inaction = hold straight")
brief("sp2", [((790, 40, 1240, 600), "Ione lunge: straight-edged mannequin, square head, 2 dots for eyes (round 2 sprite)"),
              ((0, 160, 450, 600), "the Tallied: same construction; hat is a polygon"),
              ((190, 380, 830, 510), "lance: keep (diagonal, barb, gold edge) - it is the best line in the frame")],
      "cur_sp2_annotated.jpg", "SP2 peak NOW. TARGET: both figures redrawn with make_bust.py's curve kit (jaw, hair, coat hem as Beziers; eyes lid+iris+light) at the SAME poses and file names")
brief("dialogue2", [((0, 0, 1280, 590), "picture: open sky, masts, harbour (bg barge_morning). Text: 'The cabin under the deck is the size of a cupboard'"),
                    ((25, 90, 460, 580), "bust: good size (head ~200 px). Keep.")],
      "cur_dialogue2_annotated.jpg", "TAMSIN'S CABIN NOW. TARGET: an interior (new bg barge_cabin: low ceiling, bunk, lamp; pre-1910 CC0 print or own drawing), mean luminance 25-50")
brief("bite", [((470, 30, 860, 590), "text: 'She kneels on the boards of the booth, so that her head is lower than my hand'. Picture: she stands, full height, on the open pier"),
               ((0, 0, 1280, 590), "bg pier_nine (outdoor) although Sorin has just let her INTO the booth: use the booth interior, bust lowered (head top at y >= 250) or a kneel insert"),
               ((0, 40, 350, 80), "QA-skip notify")],
      "cur_bite_annotated.jpg", "THE BITE (lead-in line) NOW. TARGET: booth interior, Ione low in frame, then insert bite (keep), then her face with colour back")
brief("sp1", [((40, 50, 520, 580), "Crane bust: TOP hat, face, collar (round 3 art)"),
              ((430, 30, 620, 480), "Crane far figure: FLAT wide-brim hat, no face (round 2 art) on screen at the same time: two different men")],
      "cur_sp1_annotated.jpg", "SP1 NOW. TARGET: one Crane design (top hat) on bust, far figure, leap and close-up; hide the far figure while the bust speaks or dim it to alpha 0.35")
