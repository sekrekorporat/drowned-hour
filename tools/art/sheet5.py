#!/usr/bin/env python3
"""Round-5 contact sheets (spec iter_05 Package 5, "checks SIDE A runs itself"): THE DROWNED HOUR.

Every new or redrawn picture of Package 5, each shown as a 1280x720 game frame (inserts and rooms as they are,
overlays composited over the room they play in, busts over a room at their in-game size), tiled 2 across at half
size, with the round-4 eval frame gala7 as the first tile of every sheet for the style match.

usage: python3 tools/art/sheet5.py <path to gala7.png>
writes art_src/sheet5_a.jpg (inserts), sheet5_b.jpg (rooms + overlays), sheet5_c.jpg (busts).
The gala7 frame is only read, never copied into the repo on its own.
"""
import os, sys
from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
G = os.path.join(ROOT, "game", "images")
FW, FH = 1280, 720


def img(rel):
    return Image.open(os.path.join(G, rel)).convert("RGBA")


def frame(bg, *layers):
    """bg: a picture path (resized to 1280x720); layers: (rgba image, (x, y)) pasted over it."""
    f = img(bg).resize((FW, FH), Image.LANCZOS)
    for im, xy in layers:
        f.alpha_composite(im, xy)
    return f


def bust_at(name, scale=0.8):
    b = img(os.path.join("bust", name + ".png"))
    return b.resize((int(b.width * scale), int(b.height * scale)), Image.LANCZOS)


def sheet(tiles, out):
    cols = 2; tw, th = FW // 2, FH // 2
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (cols * tw, rows * (th + 22)), (0, 0, 0))
    d = ImageDraw.Draw(sh)
    for i, (label, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 22)
        sh.paste(im.convert("RGB").resize((tw, th), Image.LANCZOS), (x, y + 22))
        d.text((x + 8, y + 5), label, fill=(240, 240, 230))
    p = os.path.join(ROOT, "art_src", out)
    sh.save(p, quality=80, optimize=True)
    print("sheet", os.path.relpath(p, ROOT), sh.size, os.path.getsize(p) // 1024, "KB")


def main(gala7):
    ref = ("gala7 (round-4 eval frame, style reference)", Image.open(gala7).convert("RGBA").resize((FW, FH)))
    ins = ["map_pins", "sp3_crane_low", "joss_echo", "lamp_glasses", "ione_eyes_1", "ione_eyes_2"]
    sheet([ref] + [("inserts/" + n, img(os.path.join("inserts", n + ".jpg"))) for n in ins], "sheet5_a.jpg")

    lan = img("fg/market_lanterns.png").crop((0, 0, FW, FH))
    sa = img("sprites/echo_sellers_a.png").crop((0, 0, FW, FH))
    sb = img("sprites/echo_sellers_b.png").crop((700, 0, 700 + FW, FH))
    ta, tb = img("sprites/thrall_a.png"), img("sprites/thrall_b.png")
    ledger = [(img(f"fx/ledger_line_{i}.png"), (0, 0)) for i in range(1, 5)]
    tam = bust_at("tamsin_reckon", 0.8)
    tiles = [ref,
             ("bg/lighthouse_lamp", frame("bg/lighthouse_lamp.jpg")),
             ("bg/market_low_water (bare)", frame("bg/market_low_water.jpg")),
             ("market + fg/market_lanterns + echo_sellers_a", frame("bg/market_low_water.jpg", (sa, (0, 0)), (lan, (0, 0)))),
             ("market + echo_sellers_b + thrall_a / thrall_b", frame("bg/market_low_water.jpg", (sb, (0, 0)), (ta, (180, 100)), (tb, (700, 100)))),
             ("bg/market_low_water_wide (scaled)", frame("bg/market_low_water_wide.jpg")),
             ("bg/lighthouse_lamp_wide (scaled)", frame("bg/lighthouse_lamp_wide.jpg")),
             ("fx/ledger_line_1-4 over bell_stair + tamsin_reckon", frame("bg/bell_stair.jpg", (tam, (-40, FH - tam.height + 60)), *ledger)),
             ("fx/constance_bow_ione over harbour_night", frame("bg/harbour_night.jpg", (img("fx/constance_bow_ione.png"), (0, 0))))]
    sheet(tiles, "sheet5_b.jpg")

    def row(names, bg, x0=20, step=310, scale=0.62):
        layers = []
        for i, n in enumerate(names):
            b = bust_at(n, scale); layers.append((b, (x0 + i * step, FH - b.height + 40)))
        return frame(bg, *layers)
    tiles = [ref,
             ("bust/crane, crane_smile, crane_cold + pell (reference)", row(["crane", "crane_smile", "crane_cold", "pell"], "bg/office.jpg", x0=-60)),
             ("bust/abena, abena_worried (barge)", row(["abena", "abena_worried"], "bg/barge_morning.jpg", x0=60, step=560, scale=0.8)),
             ("bust/linus, linus_keen", row(["linus", "linus_keen"], "bg/quay_day.jpg", x0=60, step=560, scale=0.8))]
    sheet(tiles, "sheet5_c.jpg")


if __name__ == "__main__":
    main(sys.argv[1])
