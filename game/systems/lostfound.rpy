init python:
    def dh_tsz(n):
        """Small text grows to 32 on phones (round 4, QA 03: 24 rendered about 7 px of ink at 844x390; 32 = >= 10 px)."""
        return max(n, 32) if renpy.variant("small") else n
    def dh_tcol(c):
        """On phones every list text is #e8dcc0 or lighter on the dark panel (>= 7:1); desktop keeps its colours."""
        return "#e8dcc0" if renpy.variant("small") and c in ("#8c9c9c", "#b8c7c6", "#8a8478", "#a3b0af") else c

## Bad ends, the Lost & Found skits, claim tickets, the ending list, music room, credits.

init python:
    BADENDS = [
        ("BE01", "Overtime",  "When the watch in the echo reaches the minute: LET GO."),
        ("BE02", "Warm Coin", "A coin from a cold hand that stays warm is a debt. Give it back."),
        ("BE03", "Unarmed",   "Never step between them empty-handed. Carry the hook."),
        ("BE04", "Curiosity", "Echoes repeat. They never say your name. If something does, don't answer."),
        ("BE05", "After Two", "After two, keep your eyes on your tea. What rows past is not rowing for you."),
        ("BE06", "Punched",   "A punched ticket is an invitation. Punch only for the ones you'd let into your house."),
        ("BE07", "Too Early", "Rash reckoning kills. Never hand a reckoner a sum she can't afford."),
        ("BE08", "Waterlogged", "Step-ins cost memory. Count your hours, and stop before the jar is empty."),
        ("BE09", "Benefactor", "Pell will cage you. Keep what you know about your pier on your pier."),
        ("BE10", "Terminal Hunger", "Eat. When someone who loves you puts a bowl in front of you, eat it."),
        ("BE11", "Guest Book", "A signature is consent. Never sign the Exchange's paper in ink."),
        ("BE12", "Thirst", "A starving Unclocked doesn't choose. Feed her before she reaches five."),
        ("BE14", "Strangers", "Wearing burns the self. Three hours worn in a night, and nobody comes back."),
    ]
    BE_NAMES = dict((k, n) for (k, n, r) in BADENDS)
    BE_RULES = dict((k, r) for (k, n, r) in BADENDS)
    ALL_ENDINGS = (
        [("TE", "Morning Ferry"), ("NE-A1", "Tide Closes"), ("NE-A2", "Two Tickets"), ("NE-B1", "Mainland"),
         ("NE-B2", "Low Tide"), ("NE-C1", "Ferryman"), ("SECRET", "Everything Claimed")]
        + [("BE%02d" % n, "") for n in range(1, 22)])
    ENDING_IDS = set(e for (e, n) in ALL_ENDINGS)

    def dh_endings_count():
        return len((persistent.endings or set()) & ENDING_IDS)

    def dh_tickets_count():
        return len(persistent.tickets or set())

screen badend_card(eid):
    zorder 50
    vbox:
        xalign 0.5 yalign 0.44 spacing 10
        text "BAD END " + eid[2:] font "fonts/IBMPlexSansCondensed-SemiBold.ttf" size dh_tsz(24) color "#d06a5a" xalign 0.5 kerning 8
        text BE_NAMES.get(eid, "") font "fonts/CormorantGaramond-SemiBold.ttf" size 70 color "#f3ead6" xalign 0.5

screen claim_ticket(eid):
    zorder 50
    frame:
        xalign 0.5 yalign 0.42 xsize 760 ypadding 26 xpadding 40
        background Frame("gui/namebox.png", 20, 9, 44, 9)
        vbox:
            spacing 10
            text "LOST & FOUND · CLAIM TICKET No. " + eid[2:] font "fonts/IBMPlexMono-Regular.ttf" size dh_tsz(18) color "#3a2a10"
            text BE_RULES.get(eid, "") font "fonts/CormorantGaramond-SemiBold.ttf" size 34 color "#1a1406"
            text "Keep this. Wren says you'll need it later." font "fonts/CormorantGaramond-Italic.ttf" size dh_tsz(22) color "#4a3a20"

label badend(eid):
    $ store.menu_key = "be_after"
    $ store.dh_setpiece = False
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
    show bwren at bust_in_right
    play music "audio/music/wren_waltz.ogg" fadein 1.0
    $ renpy.call("skit_" + eid)
    $ qa_mark("skit")
    show screen claim_ticket(eid) with dissolve
    $ persistent.tickets = persistent.tickets | {eid}
    "{i}(Claim ticket filed in the Lost & Found, on the title screen.){/i}"
    hide screen claim_ticket
    $ dh_ending(eid)
    menu:
        "Try again from the last choice" if retry_label:
            stop music fadeout 1.0
            if dh_menu_clock or dh_last_clock:
                show screen clock(dh_menu_clock or dh_last_clock)
            # round 4: the music, ambience, echo and fight stems that were playing at the last choice come back
            $ dh_audio_restore(dh_last_audio)
            ## Round 5 (QA 04 S3 bug 10): Back after "Try again" walked back into the death; the retry is a clean return.
            $ renpy.block_rollback()
            $ dh_retry_check(eid)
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
            text "Endings reached: [dh_endings_count()] / 28   ·   Claim tickets: [dh_tickets_count()] / 21   ·   Almanac pages: [len(persistent.almanac or set())] / 7" size dh_tsz(24)
            text "Wren keeps a claim ticket for every bad end. Each one is a rule of Merrowgate." size dh_tsz(22) color dh_tcol("#b8c7c6")
            if "M4" in (persistent.endings or set()):
                text "Milestone: Night 4 finished (the story continues in the next update; not counted as an ending)." size dh_tsz(22) color "#d9b26a"
            elif "N3" in (persistent.endings or set()):
                text "Milestone: Night 3 finished (the story continues in the next update; not counted as an ending)." size dh_tsz(22) color "#d9b26a"
            elif "N2" in (persistent.endings or set()):
                text "Milestone: Night 2 finished (the story continues in the next update; not counted as an ending)." size dh_tsz(22) color "#d9b26a"
            elif "M1" in (persistent.endings or set()):
                text "Milestone: Night 1 finished (not counted as an ending)." size dh_tsz(22) color "#d9b26a"
            hbox:
                spacing 40
                for col in (ALL_ENDINGS[:14], ALL_ENDINGS[14:]):
                    vbox:
                        spacing 6
                        xsize (410 if renpy.variant("small") else 440)
                        for (eid, nm) in col:
                            if eid in (persistent.endings or set()):
                                text "[eid]  " + (nm or BE_NAMES.get(eid, "")) size dh_tsz(22) color "#efe6d2"
                            else:
                                text "[eid]  · · ·" size dh_tsz(22) color dh_tcol("#a3b0af")
            null height 10
            for (eid, nm, rule) in BADENDS:
                if eid in (persistent.tickets or set()):
                    text "No. " + eid[2:] + "  " + rule size dh_tsz(22) color "#d9b26a"
    if DH_QA == "lostfound":
        timer 4.0 action Function(qa_take, "lostfound")

init python:
    dh_mr = MusicRoom(fadeout=1.0)
    for _f in ("main_theme", "booth_night", "echo_layer", "noodle_barge", "wren_waltz", "bad_end"):
        dh_mr.add("audio/music/%s.ogg" % _f, always_unlocked=True)
    def mr_fight():
        renpy.music.stop(fadeout=0.5)
        fight_start()
        for ch in ("perc", "str", "lead"):
            stem(ch, 0.85, 0.5)  # round 4 (SOUND 03): the three stems at full level clipped the mix

screen music_room():
    tag menu
    ## Round 3 (QA 02 S3): leaving the Music Room stops the 3 fight stems; on the title the title music comes back.
    on "hide" action [Function(fight_stop, 0), If(main_menu, Play("music", config.main_menu_music, fadein=1.0, if_changed=True))]
    on "replaced" action [Function(fight_stop, 0), If(main_menu, Play("music", config.main_menu_music, fadein=1.0, if_changed=True))]
    use game_menu(_("Music Room"), scroll="viewport"):
        vbox:
            spacing 8
            text "All music composed for this game and rendered with sfizz from free sample libraries (see Credits)." size dh_tsz(18) color dh_tcol("#b8c7c6")
            textbutton "1. The Tide Going Out (main theme)" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/main_theme.ogg")]
            textbutton "2. Booth, Night" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/booth_night.ogg")]
            textbutton "3. Echo Layer" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/echo_layer.ogg")]
            textbutton "4. Pier Nine, 02:00 (fight, 3 stems)" action Function(mr_fight)
            textbutton "5. Noodle Barge" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/noodle_barge.ogg")]
            textbutton "6. Lost Property (Wren's waltz)" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/wren_waltz.ogg")]
            textbutton "7. Bad End" action [Function(fight_stop, 0.3), dh_mr.Play("audio/music/bad_end.ogg")]
            textbutton "Stop" action [Function(fight_stop, 0.3), dh_mr.Stop()]
    if DH_QA == "musicroom":
        timer 4.0 action Function(qa_take, "musicroom")

screen credits():
    tag menu
    use game_menu(_("Credits"), scroll="viewport"):
        vbox:
            spacing 10
            text "THE DROWNED HOUR · version [config.version]" size dh_tsz(26) color "#d9b26a"
            text "Story, script, staging, music, code: Sekre Korporat (for Parvez). Original work; licence in LICENSE." size dh_tsz(20)
            text "Engine: Ren'Py 8.6.2 (MIT)." size dh_tsz(20)
            text "Music samples: VSCO 2 Community Edition (CC0, Versilian Studios) · VCSL (CC0, Versilian Studios) · Salamander Grand Piano V3 by Alexander Holm (CC-BY 3.0). Rendered with sfizz (BSD-2)." size dh_tsz(20)
            text "Fonts: Cormorant Garamond (SIL OFL, Christian Thalmann) · IBM Plex Sans Condensed / Plex Mono (SIL OFL, IBM)." size dh_tsz(20)
            text "Backgrounds: paintings, drawings and prints made before 1910 (Cleveland Museum of Art, CC0; The Metropolitan Museum of Art, Open Access), two older public-domain images and the drawn booth; graded for this game. Each file, artist and record link: CREDITS.md." size dh_tsz(20)
            text "Character figures, dialogue busts, close-up inserts, cut-ins, foreground layers, effects, UI: drawn in code for this game (own work: tools/art/make_fig.py, make_bust.py, make_inserts.py, make_ui.py)." size dh_tsz(20)
            text "Licence texts for the fonts travel with them in game/fonts/ (OFL)." size dh_tsz(20)
    if DH_QA == "credits":
        timer 4.0 action Function(qa_take, "credits")
