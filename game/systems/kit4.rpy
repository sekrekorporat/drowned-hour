## THE DROWNED HOUR · round 4 kit: Night 3 "The Gala" pictures, the Bell Stair's ledger lines, the gala floor layers,
## the new busts and expressions, the far-figure dimming rule and the "never the same person twice" check.
## Art comes from SIDE A (side/04a). Every image falls back to existing art when a file is missing (dev.md says which),
## so the script never names a picture that is not there.

init 2 python:
    DH4_MISSING = []
    def dh4_img(path, fallback):
        if dh_has(path):
            return path
        DH4_MISSING.append(path)
        return fallback

    # ---- backgrounds (pre-1910 open-access pictures or own drawing, SIDE A) ----
    renpy.image(("bg", "bell_stair"), dh4_img("images/bg/bell_stair_wide.jpg", "images/bg/gantry_wide.jpg"))
    renpy.image(("bg", "exchange_hall"), dh4_img("images/bg/exchange_hall_wide.jpg", "images/bg/office_wide.jpg"))
    renpy.image(("bg", "barge_cabin"), dh4_img("images/bg/barge_cabin_wide.jpg", "images/bg/booth_wide.jpg"))

    # ---- new busts and expressions: fall back to the nearest existing bust of the same person ----
    BUSTS4 = [("pell", "ruth_stern"), ("pell_stern", "ruth_stern"), ("hester", "ruth"), ("hester_smile", "ruth"),
              ("ione_soft", "ione"), ("ione_after", "ione"), ("tamsin_tired", "tamsin"), ("tamsin_reckon", "tamsin"),
              ("crane_cold", "crane"), ("wren_sad", "wren")]
    for (dh_b, dh_fb) in BUSTS4:
        dh4_p = "images/bust/%s.png" % dh_b
        if dh_has(dh4_p):
            dh4_d = Transform(dh4_p, zoom=BZ)
        else:
            DH4_MISSING.append(dh4_p)
            dh4_fbp = "images/bust/%s.png" % dh_fb
            dh4_d = Transform(dh4_fbp, zoom=BZ) if dh_has(dh4_fbp) else dh_bust(dh_fb, dh_fb.split("_")[0])
        renpy.image(tuple(("b" + dh_b).split("_", 1)), dh4_d)

    # ---- Night 3 and bite inserts (1280x720) ----
    INSERTS4 = [("map_pins", "images/inserts/gazette.jpg"), ("rsvp_card", "images/inserts/punch.jpg"),
                ("bell_falling", "images/inserts/bell_rope.jpg"), ("white_strand", None),
                ("guest_book", "images/inserts/almanac_page.jpg"), ("gala_gloves", "images/inserts/sp1_crane_close.jpg"),
                ("ione_kneel", "images/inserts/bite.jpg")]
    for (dh_n, dh_fb) in INSERTS4:
        dh4_p = "images/inserts/%s.jpg" % dh_n
        if dh_has(dh4_p):
            renpy.image(("insert", dh_n), dh4_p)
        else:
            DH4_MISSING.append(dh4_p)
            if dh_fb and dh_has(dh_fb):
                renpy.image(("insert", dh_n), dh_fb)
            else:
                renpy.image(("insert", dh_n), Fixed(Transform("images/bg/canal_night.jpg", matrixcolor=BrightnessMatrix(-0.3) * SaturationMatrix(0.3))))

    # ---- the four ledger lines of the Bell Stair (fallback: a drawn sea-green line with a soft glow) ----
    LEDGER_FB = [(260, 250, 760, -4), (300, 330, 700, 3), (220, 410, 820, -2), (340, 480, 640, 5)]
    for dh_i in range(1, 5):
        dh4_p = "images/fx/ledger_line_%d.png" % dh_i
        if dh_has(dh4_p):
            renpy.image("ledger_line_%d" % dh_i, dh4_p)
        else:
            DH4_MISSING.append(dh4_p)
            dh4_x, dh4_y, dh4_w, dh4_r = LEDGER_FB[dh_i - 1]
            renpy.image("ledger_line_%d" % dh_i, Fixed(
                Transform(Solid("#7fe0a033"), xysize=(dh4_w, 30), xpos=dh4_x, ypos=dh4_y - 13, rotate=dh4_r, rotate_pad=False),
                Transform(Solid("#7fe0a0"), xysize=(dh4_w, 3), xpos=dh4_x, ypos=dh4_y, rotate=dh4_r, rotate_pad=False),
                xysize=(1280, 720)))

    # ---- chase / bridge scenery for set piece 3 (SIDE A); the round 3 Solid() blocks are gone ----
    CHASE4 = {}
    for dh_n in ("chase_piers", "ferry_bow", "bridge_parapet"):
        dh4_p = "images/fx/%s.png" % dh_n
        CHASE4[dh_n] = dh_has(dh4_p)
        if not CHASE4[dh_n]:
            DH4_MISSING.append(dh4_p)
    renpy.image(("crane", "bridge"), Transform(dh4_img("images/sprites/crane_bridge.png", "images/sprites/crane.png"), zoom=SPZ))

    # ---- the gala floor's moving layers (own work, drawn in code) ----
    def dh_crowd_plane(seed, n, h0, h1, col):
        import random
        r = random.Random(seed)
        parts = []
        x = 0
        while x < 2560:
            w = r.randint(46, 78)
            h = r.randint(h0, h1)
            parts += [(x, 720 - h), Solid(col, xysize=(w, h))]
            parts += [(x + w // 2 - 15, 720 - h - 34), Solid(col, xysize=(30, 36))]
            x += w + r.randint(4, 40)
        return Composite((2600, 720), *parts)
    # round 4 (iter 04): drawn guest silhouettes from tools/art/make_crowd4.py; the code-drawn bars stay only as a fallback
    for dh_n, dh_args in (("crowd_far", (31, 0, 250, 330, "#120d0acc")), ("crowd_near", (57, 0, 380, 470, "#070504ee"))):
        dh4_p = "images/fx/%s.png" % dh_n
        if dh_has(dh4_p):
            renpy.image(dh_n, dh4_p)
        else:
            DH4_MISSING.append(dh4_p)
            renpy.image(dh_n, dh_crowd_plane(*dh_args))

## gala crowd planes: far 12 px/s, near 24 px/s (spec round 4, ★5 shot 1)
transform crowd_drift_far:
    subpixel True xpos 0 ypos 0 xoffset 0
    linear 100.0 xoffset -1200
transform crowd_drift_near:
    subpixel True xpos 0 ypos 0 xoffset 0
    linear 50.0 xoffset -1200
image chandelier_glow = Transform("images/fx/lamp_glow.png", zoom=2.2)
transform chandelier_at:
    xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.16 blend "add" alpha 0.8
    block:
        linear 2.4 alpha 0.6
        linear 2.0 alpha 0.85
        repeat

## the Bell Stair: a line drawn left to right in 1.2 s (crop reveal)
transform ledger_reveal(t=1.2):
    crop (0, 0, 0, 720) xpos 0 ypos 0
    linear t crop (0, 0, 1280, 720)
transform ledger_glow:
    crop (0, 0, 1280, 720) xpos 0 ypos 0 alpha 1.0
    block:
        linear 1.1 alpha 0.75
        linear 1.3 alpha 1.0
        repeat
image dust_motes = SnowBlossom("images/fx/spray.png", count=24, border=40, xspeed=(-12, 12), yspeed=(8, 22), start=0, fast=True, horizontal=False)
transform bell_fall_zoom:
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.0
    linear 4.0 zoom 1.25

## Bust variants: a bust kneeling low (head top at y >= 250) and the gala's three-in-a-frame positions.
transform bust_low:
    xanchor 0.5 yanchor 1.0 xpos 0.5 ypos 760
transform bust_at(x=0.5):
    xanchor 0.5 yanchor 1.0 xpos x ypos 572 alpha 1.0
transform bust_window:
    xanchor 0.5 yanchor 1.0 xpos 0.74 ypos 300 zoom 0.42 alpha 0.0
    linear 0.4 alpha 0.6
    pause 1.1
    linear 0.4 alpha 0.0
## a far figure of a person whose bust is speaking: a silhouette at alpha <= 0.35
transform far_dim:
    alpha 0.3 matrixcolor BrightnessMatrix(-0.4) * SaturationMatrix(0.0)
transform cam_drift40(t=6.0):
    subpixel True xanchor 0.5 yanchor 0.5 xpos 0.5 ypos 0.5 zoom 1.06 xoffset -20 yoffset 0 rotate None matrixcolor None
    ease t xoffset 20

## ---------------- "never the same person twice" (round 4 check, autoplay harness) ----------------
## At every say line in autoplay: fail when a person's far figure and bust are both on screen at alpha > 0.35.
init python:
    DH_PAIRS = [("ione", "bione"), ("tamsin", "btamsin"), ("crane", "bcrane"), ("ruth", "bruth"), ("wren", "bwren"),
                ("pell", "bpell"), ("sp1_punt", "bcrane")]
    DH_DOUBLES = []
    def _dh_tag_alpha(tag):
        """Alpha of a showing tag. ATL has not run yet at say time, so a far_dim anywhere in the chain counts as
        0.3; otherwise the lowest alpha found on the transform chain (1.0 when none is set)."""
        try:
            d = renpy.display.scenelists.scene_lists().get_displayable_by_tag("master", tag)
        except Exception:
            d = None
        if d is None:
            return 1.0  # showing but not found: count it as visible (a blind check passes everything)
        dim_atl = getattr(getattr(store, "far_dim", None), "atl", None)
        a = 1.0
        x = d
        for _i in range(10):
            if x is None:
                break
            if dim_atl is not None and getattr(x, "atl", None) is dim_atl:
                return 0.3
            st = getattr(x, "state", None)
            v = getattr(st, "alpha", None) if st is not None else None
            if isinstance(v, (int, float)):
                a = min(a, float(v))
            x = getattr(x, "child", None)
        return a
    def dh_doubles_check(*args, **kwargs):
        if not DH_AUTOPLAY:
            return
        try:
            showing = set(renpy.get_showing_tags("master"))
        except Exception:
            return
        for (far, bust) in DH_PAIRS:
            if far in showing and bust in showing and _dh_tag_alpha(far) > 0.35:
                key = "%s/%s@%s" % (far, bust, renpy.get_filename_line()[1] if renpy.get_filename_line() else "?")
                if key not in DH_DOUBLES:
                    DH_DOUBLES.append(key)
                    dh_log("DOUBLE %s %s:%s" % (far + "+" + bust, *(renpy.get_filename_line() or ("?", 0))))
    config.say_arguments_callback = None
    def _dh_say_cb(who, interact=True, *args, **kwargs):
        dh_doubles_check()
        return args, dict(interact=interact, **kwargs)
    config.say_arguments_callback = _dh_say_cb
