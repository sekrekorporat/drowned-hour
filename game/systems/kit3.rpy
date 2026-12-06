## THE DROWNED HOUR · round 3 kit: bust figures, full-frame inserts, Night 2 backgrounds and figures, the canal-chase
## layers (set piece ③), the timed choice, the Almanac, and the Night 2 bookkeeping.
## Art comes from SIDE A (side/03a: images/bust, images/inserts, new bg/sprites). Every image statement falls back to
## round 2 art when a file is missing, so the script never names an image that is not there (dev.md says which).

init 1 python:
    def dh_has(path):
        try:
            return renpy.loadable(path)
        except Exception:
            return False
    def dh_img(path, fallback):
        return path if dh_has(path) else fallback

    # Bust figures (canvas 800x900, crown to waist, head >= 300 px in the source). BZ puts the head at about
    # 150-230 px at 1280x720 and the bottom edge on the top of the text box (box top = 720 - 150 = 570).
    BZ = 0.63
    def dh_bust(name, sprite):
        p = "images/bust/%s.png" % name
        if dh_has(p):
            return Transform(p, zoom=BZ)
        # fallback: head and shoulders cropped from the round 2 full-length sprite, a little larger (a crop, not new
        # art). Crop boxes found from the sprite alpha (first row with a run wider than 60 px = the head).
        x0, y0 = BUST_CROP.get(sprite, (0, 0))
        return Transform(Crop((x0, y0, 360, 400), "images/sprites/%s.png" % sprite), zoom=1.3)

    BUST_CROP = {"ione": (0, 536), "ione_guard": (972, 0), "tamsin": (0, 0), "tamsin_lean": (0, 0), "crane": (0, 0),
                 "crane_offer": (57, 0), "ruth": (4, 0), "ruth_write": (62, 0), "wren": (48, 0), "wren_delight": (48, 0)}

    BUSTS = [("ione", "ione"), ("ione_hungry", "ione_guard"), ("tamsin", "tamsin"), ("tamsin_grin", "tamsin_lean"),
             ("crane", "crane"), ("crane_smile", "crane_offer"), ("ruth", "ruth"), ("ruth_stern", "ruth_write"),
             ("wren", "wren"), ("wren_delight", "wren_delight")]
    # image names: "bione", "bione hungry", "btamsin", "btamsin grin", ... (tag b<name>, so a bust and a far
    # full-length figure of the same person can share a shot)
    for (dh_b, dh_s) in BUSTS:
        renpy.image(tuple(("b" + dh_b).split("_", 1)), dh_bust(dh_b, dh_s))

    # Inserts (1280x720 full-frame close-ups). Fallback: the round 2 cut-in strip on black, or a background.
    INSERTS = [("bite", "images/cutins/wrist.png"), ("loaf", None), ("tiller", None), ("almanac_page", None),
               ("sp2_eyes_streak", "images/cutins/ione_eyes.png"), ("sp2_barb_wrist", "images/cutins/lance_barb.png"),
               ("sp1_crane_close", "images/cutins/crane_hands.png"), ("coin_palm", "images/cutins/warm_coin.png"),
               ("watch_stopped", "images/cutins/watch_0311.png"), ("bell_rope", None), ("cuff_marks", "images/cutins/wrist.png"),
               ("punch", None), ("lance_barb", "images/cutins/lance_barb.png"), ("noodle_bowl", None), ("gazette", None)]
    INSERTS_MISSING = []
    for (dh_n, dh_fb) in INSERTS:
        dh_ip = "images/inserts/%s.jpg" % dh_n
        if dh_has(dh_ip):
            renpy.image(("insert", dh_n), dh_ip)
        else:
            INSERTS_MISSING.append(dh_n)
            if dh_fb:
                renpy.image(("insert", dh_n), Fixed(Solid("#05080b"), Transform(dh_fb, xalign=0.5, yalign=0.5, zoom=1.0)))
            else:
                renpy.image(("insert", dh_n), Fixed(Transform("images/bg/canal_night.jpg", matrixcolor=BrightnessMatrix(-0.25) * SaturationMatrix(0.4))))

    # Night 2 backgrounds (SIDE A: pre-1910 open-access pictures); fallback: round 2 backgrounds.
    renpy.image(("bg", "bakery"), dh_img("images/bg/bakery_wide.jpg", "images/bg/street_rain_wide.jpg"))
    renpy.image(("bg", "arcades"), dh_img("images/bg/arcades_wide.jpg", "images/bg/canal_night_wide.jpg"))
    renpy.image(("bg", "old_bridge"), dh_img("images/bg/old_bridge_wide.jpg", "images/bg/canal_night_wide.jpg"))

    # Night 2 figures for far shots (SIDE A); fallback: a round 2 figure that is the same kind of person.
    renpy.image("tidewarden", Transform(dh_img("images/sprites/tidewarden.png", "images/sprites/constable.png"), zoom=SPZ))
    renpy.image("baker", Transform(dh_img("images/sprites/baker.png", "images/sprites/cabman.png"), zoom=SPZ))
    renpy.image("dace", Transform(dh_img("images/sprites/dace.png", "images/sprites/cabman.png"), zoom=SPZ))
    renpy.image(("crane", "leap"), Transform(dh_img("images/sprites/crane_leap.png", "images/sprites/crane_tip.png"), zoom=SPZ))

## Bust placement: bottom edge on the top of the text box (ypos 570 at 1280x720), heads clear of the top edge.
## the bust positions set alpha 1.0: a bust_in_* entrance cut short (skip, fast reading) must not leave alpha 0 to inherit
transform bust_left:
    xanchor 0.5 yanchor 1.0 xpos 0.22 ypos 572 alpha 1.0
transform bust_right:
    xanchor 0.5 yanchor 1.0 xpos 0.78 ypos 572 alpha 1.0
transform bust_center:
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 572 alpha 1.0
transform bust_in_left:
    xanchor 0.5 yanchor 1.0 xpos 0.22 ypos 572 alpha 0.0 xoffset -40
    easeout 0.35 alpha 1.0 xoffset 0
transform bust_in_right:
    xanchor 0.5 yanchor 1.0 xpos 0.78 ypos 572 alpha 0.0 xoffset 40
    easeout 0.35 alpha 1.0 xoffset 0

## Inserts: full frame under narration, with a darkening layer (35-55 %) and a 0.4 s dissolve.
define insert_in = Dissolve(0.4)
image insert_dim = Solid("#00000073")  # 45 % darkening

## ---------------- set piece ③: the canal chase ----------------
## Three layers at three speeds (spec round 3): background 40 px/s, lamps 80 px/s, arcade pillars 160 px/s.
transform chase_bg:
    subpixel True xanchor 0.0 yanchor 0.5 xpos 0 ypos 0.5 zoom 1.25 xoffset 0
    block:
        linear 13.0 xoffset -520
        linear 0.0 xoffset 0
        repeat
transform chase_lamps:
    subpixel True xanchor 0.0 yanchor 0.0 xpos 0 ypos 0 xoffset 0
    block:
        linear 16.0 xoffset -1280
        linear 0.0 xoffset 0
        repeat
transform chase_pillars:
    subpixel True xanchor 0.0 yanchor 0.0 xpos 0 ypos 0 xoffset 0
    block:
        linear 8.0 xoffset -1280
        linear 0.0 xoffset 0
        repeat
## round 4: SIDE A's drawn scenery (fx/chase_piers.png, fx/ferry_bow.png, fx/bridge_parapet.png); no flat colour blocks
image chase_arcade = dh_img("images/fx/chase_piers.png", "images/fx/rain_far.png")
## the arch overhead: the bridge's own stone passes across the frame in 0.35 s and never rests on screen
image arch_wipe = dh_img("images/fx/bridge_parapet.png", "images/fx/vignette.png")
transform arch_pass:
    xanchor 0.0 xpos 1300 ypos 0
    linear 0.35 xpos -1700
    alpha 0.0
## the ferry's bow at the bottom of the frame (POV), bobbing
image ferry_bow = dh_img("images/fx/ferry_bow.png", "images/fx/ferry_lamps.png")
image bridge_parapet = dh_img("images/fx/bridge_parapet.png", "images/fx/vignette.png")
transform bow_bob:
    subpixel True xalign 0.5 yalign 1.0 yoffset 6
    block:
        easein_quad 0.9 yoffset -4 rotate 0.4
        easein_quad 1.1 yoffset 8 rotate -0.4
        repeat
## Crane's leaps: two arcs, boat to boat (spline through a high knot)
transform leap_arc1:
    subpixel True xanchor 0.5 yanchor 1.0 pos (1180, 640) zoom 0.42
    easein 0.65 pos (760, 600) knot (980, 240)
transform leap_arc2:
    subpixel True xanchor 0.5 yanchor 1.0 pos (760, 600) zoom 0.42
    easein 0.7 pos (330, 650) knot (560, 210)
## Crane standing on the parapet coping of fx/bridge_parapet.png (coping top y 300 of 720): his boot soles (8 px of
## transparent margin under them in sprites/crane_bridge.png, 3 px at zoom 0.38) land on y 300.
transform on_bridge:
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 303 zoom 0.38

## ---------------- timed choice ----------------
## $ dh_timed = 5.0 ; $ dh_timed_default = 0  before a menu: the choice screen shows a countdown bar and takes the
## default option when it runs out. dh_menu() resets both after the menu.
default dh_choice_y = 0  # a one-menu override of the choice band height (when a figure's head sits at 440)
default dh_timed = 0.0
default dh_timed_default = 0

## ---------------- Almanac (our ledger-page diagrams; Pages 1-2 in Night 2) ----------------
default persistent.almanac = set()
init python:
    ALMANAC = [
        (1, "Echoes", [
            "Every death in Merrowgate leaves an echo: the last sixty minutes, replayed each night where it happened, at the same clock time.",
            "Only the tide-marked see them. Reckoners learn to. The Unclocked smell them.",
            "A step-in lives the hour from inside. It changes nothing. It costs one hour of your own memory.",
            "Still inside at the death minute: you die with them.",
            "Settling = finishing the dead person's business among the living. The echo ends gently.",
            "Wearing = an Unclocked drinks the echo for its skills. The echo is gone for good.",
            "No echoes past the old tide line."]),
        (2, "The Unclocked", [
            "A bad death while the account is open, and some rise. The heart stops on the death minute; a stopped watch is carried on the body. Break the watch and they finish dying.",
            "They move through time by drinking hours: a bite takes minutes out of the blood.",
            "No footsteps. No echo. No breath in the cold.",
            "Running water stops them. Ferries, bridges built before the flood, or a living carrier do not.",
            "A vessel only with a punched ticket. Warm coins are their money, and their strings.",
            "Each dawn costs one hour. Unpaid, they salt."]),
        (3, "Reckoning", [
            "The rule: a reckoner draws ledger lines in the air and moves time between accounts. A bell is slowed, a tide held back, a wound aged a week. Every sum balances.",
            "The cost: any shortfall comes out of the reckoner's own life. A birthday, a year, a strand of hair gone white from root to tip. Tamsin has paid about six years.",
            "What it cannot do: move a living person's time without their signature (or a guardian's). Reckoners read open accounts; they cannot read whose name is on a sealed contract."]),
        (4, "Wet and Dry", [
            "Wet: the water took them. They went in and did not come out the way they went in.",
            "Dry: they died with their feet on the ground (a bed, a street, a counting-house) and got up anyway.",
            "The wet end when the account closes: whatever kept them here is paid or written off, and they go back into the water all at once.",
            "The dry go on, account or no account, buying hours for as long as there are hours to buy.",
            "Wearing an echo gives its skills for the length of the hour; the echo is gone out of the world, and the wearer pays a piece of herself she does not choose."]),
    ]
    def almanac_unlock(n):
        persistent.almanac = (persistent.almanac or set()) | {n}
        if not DH_QA:  # round 4: no notify overlay in the fixed QA shots
            renpy.notify("Almanac page %d added (game menu → Almanac)" % n)

screen almanac():
    tag menu
    use game_menu(_("Almanac"), scroll="viewport"):
        vbox:
            spacing 18
            text "A clerk's copy of a reckoner's ledger pages, filled in as you learn the rules." size dh_tsz(22) color dh_tcol("#b8c7c6")
            for (n, title, lines) in ALMANAC:
                if n in (persistent.almanac or set()) or DH_QA:
                    frame:
                        background Frame("gui/frame.png", 12, 12)
                        xfill True
                        padding (26, 18)
                        vbox:
                            spacing 8
                            text "PAGE %d · %s" % (n, title.upper()) font "fonts/IBMPlexSansCondensed-SemiBold.ttf" size dh_tsz(22) color "#d9b26a" kerning 3
                            for l in lines:
                                text "· " + l size dh_tsz(22) color "#efe6d2"
                else:
                    text "PAGE %d · · · ·" % n size dh_tsz(22) color dh_tcol("#8c9c9c")
            text "Pages 5-7 come later in the story." size dh_tsz(20) color dh_tcol("#8c9c9c")
    if DH_QA == "almanac":
        timer 4.0 action Function(qa_take, "almanac")
