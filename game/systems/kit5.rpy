## THE DROWNED HOUR · round 5 kit: Night 4 "Low Water" (Route A, Undertow): the lighthouse lamp room, the Market of Last
## Hours (set piece ⑥), the wearing double, the new peaks of Nights 2-3, Abena's and Linus's busts, the Night 4 economy.
## Art comes from SIDE A (side/05a). Every image falls back to existing art when a file is missing (dev.md says which),
## so the script never names a picture that is not there.

init 3 python:
    DH5_MISSING = []
    def dh5_img(path, fallback):
        if dh_has(path):
            return path
        DH5_MISSING.append(path)
        return fallback

    def dh5_dark(path, b=-0.28, s=0.45):
        return Transform(path, matrixcolor=BrightnessMatrix(b) * SaturationMatrix(s))

    # ---- Night 4 backgrounds (SIDE A: CC0 / public-domain prints graded like the others, or own drawing) ----
    for (dh_n, dh_fb) in (("lighthouse_lamp", "images/bg/gantry_wide.jpg"), ("market_low_water", "images/bg/canal_night_wide.jpg")):
        dh5_p = "images/bg/%s_wide.jpg" % dh_n
        if not dh_has(dh5_p):
            dh5_p = "images/bg/%s.jpg" % dh_n
        if dh_has(dh5_p):
            renpy.image(("bg", dh_n), dh5_p)
        else:
            DH5_MISSING.append("images/bg/%s.jpg" % dh_n)
            renpy.image(("bg", dh_n), dh5_dark(dh_fb))

    # ---- the market's layers: lantern rows (fg, 1920x720) and two crowd strips of stall-keepers ----
    if dh_has("images/fg/market_lanterns.png"):
        renpy.image("market_lanterns", "images/fg/market_lanterns.png")
    else:
        DH5_MISSING.append("images/fg/market_lanterns.png")
        renpy.image("market_lanterns", Transform("images/fx/ferry_lamps.png", matrixcolor=TintMatrix("#ffcf8a")))
    for (dh_n, dh_fb) in (("echo_sellers_a", "images/fx/crowd_far.png"), ("echo_sellers_b", "images/fx/crowd_near.png")):
        dh5_p = "images/sprites/%s.png" % dh_n
        if dh_has(dh5_p):
            renpy.image(dh_n, dh5_p)
        else:
            DH5_MISSING.append(dh5_p)
            renpy.image(dh_n, Transform(dh_fb, matrixcolor=TintMatrix("#7fe0a0") * OpacityMatrix(0.55)))

    # ---- Crane's Tallied dockers (620 px, eyes shut, one hand out); fallback: the round 2 figures, darkened ----
    renpy.image("thrall_a", Transform(dh5_img("images/sprites/thrall_a.png", "images/sprites/cabman.png"), zoom=(1.0 if dh_has("images/sprites/thrall_a.png") else SPZ)))
    renpy.image("thrall_b", Transform(dh5_img("images/sprites/thrall_b.png", "images/sprites/constable.png"), zoom=(1.0 if dh_has("images/sprites/thrall_b.png") else SPZ)))
    renpy.image("kell", Transform(dh5_img("images/sprites/kell.png", "images/sprites/ruth.png"), zoom=SPZ))

    # ---- inserts (1280x720) ----
    INSERTS5 = [("lamp_glasses", "images/inserts/watch_stopped.jpg"), ("ione_eyes_1", None), ("ione_eyes_2", None),
                ("sp3_crane_low", None), ("joss_echo", None)]
    for (dh_n, dh_fb) in INSERTS5:
        dh5_p = "images/inserts/%s.jpg" % dh_n
        if dh_has(dh5_p):
            renpy.image(("insert", dh_n), dh5_p)
        else:
            DH5_MISSING.append(dh5_p)
            if dh_n.startswith("ione_eyes"):
                dh5_t = "#cfa06a" if dh_n.endswith("1") else "#c4b49a"
                renpy.image(("insert", dh_n), Fixed(Solid("#05080b"), Transform("images/cutins/ione_eyes.png", xalign=0.5, yalign=0.5, zoom=1.0, matrixcolor=TintMatrix(dh5_t) * SaturationMatrix(0.6 if dh_n.endswith("1") else 0.35))))
            elif dh_fb and dh_has(dh_fb):
                renpy.image(("insert", dh_n), dh_fb)
            else:
                # registered so lint knows the name; the script only shows it when DH5_HAS says the real file landed
                renpy.image(("insert", dh_n), dh5_dark("images/bg/canal_night.jpg", -0.3, 0.3))
    DH5_HAS = dict((n, dh_has("images/inserts/%s.jpg" % n)) for (n, fb) in INSERTS5)
    DH5_HAS["constance_bow_ione"] = dh_has("images/fx/constance_bow_ione.png")
    if DH5_HAS["constance_bow_ione"]:
        renpy.image("constance_bow_ione", "images/fx/constance_bow_ione.png")
    else:
        DH5_MISSING.append("images/fx/constance_bow_ione.png")
        renpy.image("constance_bow_ione", Transform("images/sprites/ione_guard.png", zoom=0.38, xanchor=0.5, yanchor=1.0, xpos=0.5, ypos=720))

    # ---- Abena's and Linus's busts (SIDE A); fallback: head and shoulders cropped from the full-length figure ----
    for (dh_b, dh_s, dh_box) in (("abena", "abena", (40, 0)), ("abena_worried", "abena", (40, 0)),
                                 ("linus", "linus", (60, 0)), ("linus_keen", "linus", (60, 0))):
        dh5_p = "images/bust/%s.png" % dh_b
        if dh_has(dh5_p):
            dh5_d = Transform(dh5_p, zoom=BZ)
        else:
            DH5_MISSING.append(dh5_p)
            dh5_d = Transform(Crop((dh_box[0], dh_box[1], 360, 400), "images/sprites/%s.png" % dh_s), zoom=1.3)
        renpy.image(tuple(("b" + dh_b).split("_", 1)), dh5_d)

## ---------------- Night 4 transforms ----------------
## the market wide: lantern rows in 3 depths, slow push 1.00 -> 1.08 over 9 s (staging list shot 1)
transform parallax3(depth=1):
    subpixel True xpos 0 ypos 0 xoffset 0
    linear (90.0 / depth) xoffset (-160 * depth)
transform market_push:
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.0
    linear 9.0 zoom 1.08
transform sellers_drift(dir=1, speed=12.0):
    subpixel True xpos (0 if dir > 0 else -700) ypos 0 xoffset 0
    linear 60.0 xoffset (dir * speed * 60.0)
## the wearing: a double of her figure at alpha 0.4, lagging 0.1 s behind the figure's own move
transform wear_lunge(x=0.5):
    subpixel True xanchor 0.5 yanchor 1.0 xpos x ypos 720 xoffset -80
    easeout 0.25 xoffset 40
    easein 0.5 xoffset 0
transform ghost_offset(x=0.5):
    subpixel True xanchor 0.5 yanchor 1.0 xpos x ypos 720 xoffset -110 alpha 0.4 matrixcolor TintMatrix("#cfa06a")
    pause 0.1
    easeout 0.25 xoffset 10
    easein 0.5 xoffset -30
    block:
        linear 1.2 alpha 0.32
        linear 1.2 alpha 0.42
        repeat
define flash_white = Fade(0.03, 0.0, 0.25, color="#ffffff")
transform thrall_at(x=0.2, flip=False):
    xanchor 0.5 yanchor 1.0 xpos x ypos 740 xzoom (-1.0 if flip else 1.0) matrixcolor BrightnessMatrix(-0.18) * SaturationMatrix(0.5)
transform kell_far(x=0.82):
    xanchor 0.5 yanchor 1.0 xpos x ypos 560 alpha 0.85 matrixcolor TintMatrix("#a9d8c8") * SaturationMatrix(0.6)
transform lamp_room_dim:
    matrixcolor BrightnessMatrix(-0.06)

## ---------------- Night 4 state ----------------
default worn = 0          # echoes Ione has worn in front of him tonight (0-3; BE14 Strangers at 3)
default knows_wet = False # the wet/dry rule told (Almanac page 4)
default crane_knows = False
default bowed_to_kell = False
default heard_rhyme = False
default ch4_fed_joss = False
default dh_hunger_before = 0
default dh_worn_before = 0
default dh5_timed_snap = None

init python:
    def n4_wear():
        store.worn += 1
        store.hunger = max(0, store.hunger - 1)
    def n4_bite():
        store.hunger = max(0, store.hunger - 2)
        store.drowned += 1
    def n4_neither():
        store.hunger = min(5, store.hunger + 1)
    def n4_snap():
        """Values before a fatal choice: BE12 / BE14 / BE08 restore them on Try again (as BE08 / BE10 do)."""
        store.dh_hunger_before = store.hunger
        store.dh_worn_before = store.worn
        store.dh_drowned_before = store.drowned
    def n4_restore():
        store.hunger = store.dh_hunger_before
        store.worn = store.dh_worn_before
        store.drowned = store.dh_drowned_before
    def n4_timeout_check():
        """n4_timeout: menu 6 ran out; "Stand still and listen" was taken: no wearing, no bite, hunger +1."""
        if DH_AUTOPLAY == "n4_timeout" and store.dh5_timed_snap is not None:
            w0, d0, h0 = store.dh5_timed_snap
            ok = store.worn == w0 and store.drowned == d0 and store.hunger == min(5, h0 + 1)
            dh_log("TIMEOUT_CHECK %s n4 worn %d->%d drowned %d->%d hunger %d->%d" % ("ok" if ok else "FAIL", w0, store.worn, d0, store.drowned, h0, store.hunger))
            store.dh5_timed_snap = None

## Night 4 morning paper: no body, coal and a cab horse; the Night Desk box at the foot (Plex Mono, Linus's column).
image gazette_n4 = Fixed(
    Solid("#05080bd0"),
    Fixed(
        Solid("#e6e0cc"),
        Text("THE GAZETTE", font="fonts/CormorantGaramond-Bold.ttf", size=64, color="#2a241c", xalign=0.5, ypos=26),
        Text("ONE PENNY  ·  TIDE TABLES WITHIN  ·  WINTER EDITION", font="fonts/CormorantGaramond-Regular.ttf", size=20, color="#2a241c", xalign=0.5, ypos=104),
        Solid("#2a241c", xysize=(840, 2), xalign=0.5, ypos=134),
        Text("COAL UP A PENNY THE HUNDREDWEIGHT", font="fonts/CormorantGaramond-SemiBold.ttf", size=38, color="#2a241c", xalign=0.5, ypos=150),
        Text("Cab horse in the Tallow basin got out alive by six men and a crane", font="fonts/CormorantGaramond-Italic.ttf", size=24, color="#2a241c", xalign=0.5, ypos=200),
        Solid("#2a241c", xysize=(250, 3), xpos=60, ypos=262), Solid("#2a241c", xysize=(250, 3), xpos=345, ypos=262), Solid("#2a241c", xysize=(250, 3), xpos=630, ypos=262),
        Solid("#2a241c55", xysize=(250, 160), xpos=60, ypos=280), Solid("#2a241c55", xysize=(250, 160), xpos=345, ypos=280),
        Solid("#2a241c", xysize=(250, 170), xpos=630, ypos=275), Solid("#e6e0cc", xysize=(244, 164), xpos=633, ypos=278),
        Text("THE NIGHT DESK\n· L. FARO", font="fonts/IBMPlexMono-Regular.ttf", size=19, color="#2a241c", xpos=646, ypos=290),
        Text("No body this\nmorning.", font="fonts/IBMPlexMono-Regular.ttf", size=19, color="#2a241c", xpos=646, ypos=360),
        xysize=(940, 470), xalign=0.5, ypos=40))
default dh_setpiece = False

## Night 4 fog over the drained basin (a white wall; the market goes out "like a blown candle").
image fog_wall = Solid("#cdd5d3c4")

## The tag on the empty glass (clue 21): no time, one word, in an upright hand with a looped capital S (the RSVP hand).
image insert glass_tag = Fixed(
    Solid("#05080b"),
    Transform(Fixed(
        Solid("#5a4a30", xysize=(520, 300)),
        Solid("#e9dfc4", xysize=(510, 290), xpos=5, ypos=5),
        Solid("#05080b", xysize=(26, 26), xpos=40, ypos=137),
        Text("Settled.", font="fonts/CormorantGaramond-Italic.ttf", size=88, color="#2a2418", xpos=130, ypos=92),
        xysize=(520, 300)), rotate=-6, xalign=0.5, yalign=0.45))
