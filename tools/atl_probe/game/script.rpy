# Feasibility probe only (not game code): checks that the planned ATL / audio / text features parse and lint.
init python:
    renpy.music.register_channel("music_perc", "music", loop=True)
    renpy.music.register_channel("music_str", "music", loop=True)
    renpy.music.register_channel("sting", "sfx", loop=False)
    def drip_tag(tag, argument, contents):
        return contents
    config.custom_text_tags["drip"] = drip_tag

image bg_far = Solid("#0f1a1f")
image bg_mid = Solid("#24343b", xysize=(1400, 400))
image fg_rain = Solid("#ffffff22", xysize=(1920, 1080))

transform cam_push(z=1.25, t=6.0):
    ease t zoom z
transform whip(x0=0.0, x1=1.0):
    xalign x0
    easeout 0.25 xalign x1
transform shake_big:
    xoffset 0
    block:
        linear 0.04 xoffset 12
        linear 0.04 xoffset -12
        repeat 6
    linear 0.04 xoffset 0
transform flash_white(t=0.08):
    matrixcolor BrightnessMatrix(0.6)
    linear t matrixcolor BrightnessMatrix(0.0)
transform freeze_desat:
    linear 1.5 matrixcolor SaturationMatrix(0.0)
transform ghost_offset:
    alpha 0.4 xoffset 8
    linear 0.1 xoffset 0
transform cutin_strip:
    crop (600, 200, 600, 160) zoom 2.0 yalign 0.3 xalign 0.5

define n = Character(None, kind=nvl)
label start:
    camera:
        perspective True
    show bg_far:
        zpos -800
    show bg_mid:
        zpos -300 yalign 0.7
    show fg_rain:
        zpos 100
    camera at shake_big
    n "There is no boat.{w=0.8} {cps=10}Oh.{/cps}{nw}"
    $ renpy.music.set_volume(0.0, delay=0.2, channel="music_str")
    show bg_mid at flash_white, freeze_desat
    "{drip}It's me.{/drip}"
    return
