# BUILDER 03 plan (job d994, started 16:25, time box to ~18:05)
Packages in MUST order (spec iter_03/spec.md):
1. P1 phone menus: copy scrollbar/slider/bar/check/radio art into gui/phone (or point small styles at gui/), fix game-menu title/nav overlap at small variant, Music Room on hide stops stems + resumes title, rotate card only portrait <= 600 px, tools/webqa/dh_menus.py (touch 844x390, 7 screens, exit 1 on exception) wired into release_web.sh.
2. P2 Night 2 "Settling": ch2a/ch2b/ch2c.rpy (>= 7,000 words), BE05/BE06/BE07 + 3 Wren skits, timed choice (5 s countdown bar), Almanac pages 1-2, clues 4/8/10/15/19, >= 5 menus (>= 2 stat gates), END OF NIGHT TWO card, AUTOPATHS n2_main/be05/be06/be07, qa marks bite/sp3/timed/almanac/dialogue2.
3. P3 sound: rain -8.4 dB + amb channel + Ambience slider, strings +8 dB limiter, sound on 16 staged hits (+ every new Night 2 hit), has_voice False, paper.ogg on choices; tools/sound/hits.py.
4. P4 wiring: bust/insert image statements + transforms (fallback to round-2 sprites if side/03a files are missing), close cuts in SP1/SP2, crane_far position, text box <= 150 px with fade, clock hiding, choices off heads, text fixes + simile cut, title subtitle.
Minute 75 (~17:40): merge side/03a if side_a.md says READY.
Cut first if late: P4 items 6-7 (text agree, similes, subtitle), then P4 item 5, then P3 item 2 (strings render). P1 and P2 are not cut.
Then: check.sh ALL OK, release_web.sh, fixed shots (native + web), dev.md, gate judge, 3 launchers, state.json phase judge.
