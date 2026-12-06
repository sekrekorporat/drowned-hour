## Bad ends, the Lost & Found skits, claim tickets, the ending list, music room, credits.

init python:
    BADENDS = [
        ("BE01", "Overtime",  "When the watch in the echo reaches the minute: LET GO."),
        ("BE02", "Warm Coin", "A coin from a cold hand that stays warm is a debt. Give it back."),
        ("BE03", "Unarmed",   "Never step between them empty-handed. Carry the hook."),
        ("BE04", "Curiosity", "Echoes repeat. They never say your name. If something does, don't answer."),
    ]
    BE_NAMES = dict((k, n) for (k, n, r) in BADENDS)
    BE_RULES = dict((k, r) for (k, n, r) in BADENDS)
    ALL_ENDINGS = (
        [("TE", "Morning Ferry"), ("NE-A1", "Tide Closes"), ("NE-A2", "Two Tickets"), ("NE-B1", "Mainland"),
         ("NE-B2", "Low Tide"), ("NE-C1", "Ferryman"), ("SECRET", "Everything Claimed")]
        + [("BE%02d" % n, "") for n in range(1, 22)]
        + [("M1", "To Be Continued (end of M1)")])

screen badend_card(eid):
    zorder 50
    vbox:
        xalign 0.5 yalign 0.44 spacing 10
        text "BAD END " + eid[2:] font "fonts/IBMPlexSansCondensed-SemiBold.ttf" size 24 color "#d06a5a" xalign 0.5 kerning 8
        text BE_NAMES.get(eid, "") font "fonts/CormorantGaramond-SemiBold.ttf" size 70 color "#f3ead6" xalign 0.5

screen claim_ticket(eid):
    zorder 50
    frame:
        xalign 0.5 yalign 0.42 xsize 760 ypadding 26 xpadding 40
        background Frame("gui/namebox.png", 20, 9, 44, 9)
        vbox:
            spacing 10
            text "LOST & FOUND · CLAIM TICKET No. " + eid[2:] font "fonts/IBMPlexMono-Regular.ttf" size 18 color "#3a2a10"
            text BE_RULES.get(eid, "") font "fonts/CormorantGaramond-SemiBold.ttf" size 34 color "#1a1406"
            text "Keep this. Wren says you'll need it later." font "fonts/CormorantGaramond-Italic.ttf" size 22 color "#4a3a20"

label badend(eid):
    $ store.menu_key = "be_after"
    stop stem_perc fadeout 1.0
    stop stem_str fadeout 1.0
    stop stem_lead fadeout 1.0
    stop amb fadeout 2.0
    stop echo fadeout 2.0
    camera at cam_reset
    hide screen clock
    scene black with slowfade
    play music "audio/music/bad_end.ogg" noloop
    show screen badend_card(eid)
    pause 3.0
    hide screen badend_card with dissolve
    # ---- Lost & Found ----
    scene bg booth at bgc
    show black onlayer master as dim:
        alpha 0.45
    show wren at sp_right with dissolve
    play music "audio/music/wren_waltz.ogg" fadein 1.0
    show screen placeholder_note
    $ renpy.call("skit_" + eid)
    $ qa_mark("skit")
    show screen claim_ticket(eid) with dissolve
    $ persistent.tickets = persistent.tickets | {eid}
    "{i}(Claim ticket filed under Extras → Lost & Found.){/i}"
    hide screen claim_ticket
    hide screen placeholder_note
    $ dh_ending(eid)
    menu:
        "Try again from the last choice" if retry_label:
            stop music fadeout 1.0
            $ renpy.jump(retry_label)
        "Return to the title":
            $ renpy.full_restart()
    return

## ---------------- extras ----------------
screen lost_found():
    tag menu
    use game_menu(_("Lost & Found"), scroll="viewport"):
        vbox:
            spacing 14
            text "Endings reached: [len(persistent.endings)] / 28   ·   Claim tickets: [len(persistent.tickets)] / 21" size 22
            text "Wren keeps a claim ticket for every bad end. Each one is a rule of Merrowgate." size 20 color "#b8c7c6"
            grid 2 14:
                spacing 6
                for (eid, nm) in ALL_ENDINGS:
                    if eid in persistent.endings:
                        text "[eid]  " + (nm or BE_NAMES.get(eid, "")) size 20 color "#efe6d2"
                    else:
                        text "[eid]  · · ·" size 20 color "#6f8080"
            null height 10
            for (eid, nm, rule) in BADENDS:
                if eid in persistent.tickets:
                    text "No. " + eid[2:] + "  " + rule size 20 color "#d9b26a"

init python:
    dh_mr = MusicRoom(fadeout=1.0)
    for _f in ("main_theme", "booth_night", "echo_layer", "noodle_barge", "wren_waltz", "bad_end"):
        dh_mr.add("audio/music/%s.ogg" % _f, always_unlocked=True)
    def mr_fight():
        renpy.music.stop(fadeout=0.5)
        fight_start()
        for ch in ("perc", "str", "lead"):
            stem(ch, 1.0, 0.5)

screen music_room():
    tag menu
    use game_menu(_("Music Room"), scroll="viewport"):
        vbox:
            spacing 8
            text "All music composed for this game and rendered with sfizz from free sample libraries (see Credits)." size 18 color "#b8c7c6"
            textbutton "1. The Tide Going Out (main theme)" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/main_theme.ogg")]
            textbutton "2. Booth, Night" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/booth_night.ogg")]
            textbutton "3. Echo Layer" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/echo_layer.ogg")]
            textbutton "4. Pier Nine, 02:00 (fight, 3 stems)" action Function(mr_fight)
            textbutton "5. Noodle Barge" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/noodle_barge.ogg")]
            textbutton "6. Lost Property (Wren's waltz)" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/wren_waltz.ogg")]
            textbutton "7. Bad End" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/bad_end.ogg")]
            textbutton "Stop" action [Function(fight_stop, 0.3), dh_mr.Stop()]

screen credits():
    tag menu
    use game_menu(_("Credits"), scroll="viewport"):
        vbox:
            spacing 10
            text "THE DROWNED HOUR · M1" size 26 color "#d9b26a"
            text "Story, script, staging, music, code: Sekre Korporat (for Parvez). Original work; licence in LICENSE." size 20
            text "Engine: Ren'Py 8.6.2 (MIT)." size 20
            text "Music samples: VSCO 2 Community Edition (CC0, Versilian Studios) · VCSL (CC0, Versilian Studios) · Salamander Grand Piano V3 by Alexander Holm (CC-BY 3.0). Rendered with sfizz (BSD-2)." size 20
            text "Fonts: Cormorant Garamond (SIL OFL, Christian Thalmann) · IBM Plex Sans Condensed / Plex Mono (SIL OFL, IBM)." size 20
            text "Background photos (CC0 / public domain, processed): see CREDITS.md for each file, author and source link (Wikimedia Commons, rawpixel public-domain collection, Rijksmuseum, Getty)." size 20
            text "Character art, cut-ins, effects, UI: procedural PLACEHOLDERS made for this game." size 20
