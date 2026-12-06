# QA 03 — THE DROWNED HOUR (web play 18:36–19:32, check.sh after)

Build played: the SHIPPED web build https://sekrekorporat.github.io/drowned-hour/ (gh-pages 6af0fb8 = game commit 40bb7b3;
origin/main 4030a9e has no game/ changes after 40bb7b3). Clean worktree /work/vn-wt/qa03 at origin/main 4030a9e.
Headless Chromium (SwiftShader) through Playwright with real mouse clicks, keys and touch taps. Driver:
`qa_work/driver.py` (QA 02's, shots now go to `shots/qa/`); every command with time and audio-channel probes is in
`qa_work/out.txt`, console in `qa_work/console.log` (last page: 15 lines, 0 errors, 0 exceptions).
Route: `iter_03/qa_brief.md` (LEAD 02), items 1, 2, 5 (partly), 6. Night 2 was entered with the game's own harness
`?path=n2s&qa=dialogue2` (Night 1 stats seeded as by main_ione: tamsin_bond 1, ione_trust 1), then played by hand
(choices clicked, Skip/Ctrl only between choices).
Shots: `iter_03/shots/qa/` (m* = touch 844x390 or 390x844, w* = desktop 1280x800). Zooms and contact sheets:
`qa_work/tmp/`.

**Queue note:** the shared heavy queue was held by lb-build08d (4 parallel 30-min headless Godot demos from 18:42),
so the browser play ran outside heavyq at `nice -n 5` (3.8 GB free; LEAD 03 also ran its check outside the queue).
Web page loads took 5–7 min under that load and two screenshots timed out once; nothing else was affected.
check.sh ran inside heavyq (ticket vn-qa03, got the lock 19:22): result at the end.

## Bugs (ranked)

1. **S2: "Try again from the last choice" restores the clock and picture but not the sound — every Night 2 bad end.**
   - BE07: before the bad end `noodle_barge` + `amb_water` play; after "Try again" at ch2_tell: **silence**
     (`out.txt` 19:06:09 waltz, 19:06:57 `running | ` empty). Shots `w05_be07_card_or_skit.png`, `w06_be07_retry.png`.
   - BE05: the booth rain (`amb_rain_harbour`) is gone after the retry at ch2_oars (`out.txt` 19:24:10 empty;
     `w16_be05_after.png`, `w17_be05_retry.png`).
   - BE06: the three fight stems play at the punch choice (`out.txt` 19:28:50); after the retry at ch2_bridge the
     chase climax replays **in silence** (19:31:42 empty; `w24_be06_menu.png`, `w25_be06_retry.png`).
     `ch2_bridge` only calls `stem("str", …)`, which sets a volume on a channel `badend` has stopped.
   - Cause: `game/systems/lostfound.rpy` `label badend` (~50–82) stops music, amb, echo and all stems; the retry
     branch only re-shows `dh_last_clock`. Night 1 retries (pro_choice_hold after BE01 = SP1 stems, ch1_coin_choice)
     go through the same code, so they are almost certainly silent too (not played this round).
   - Fix idea: store the playing music/amb/echo files and stem volumes when `retry_label` is set (like
     `dh_last_clock`) and restore them in the retry branch (`fight_start()` + `stem()` when stems were up).

2. **S2: Crane is on screen twice at the set-piece 3 peak (the punch choice) and through BE06.**
   - The full figure stands on the bridge (`show crane at on_bridge`) while his bust (`show bcrane smile at
     bust_left`) talks in front of it: two Cranes, one grey mannequin and one face, side by side with Ione.
   - Evidence: `w18_after_timed.png` (choice), `w22_be06_after.png` (BE06 text).
   - Suspected: `game/script/ch2c.rpy` ch2_bridge (~160–171): `hide crane` (or a different tag) when the bust comes in.

3. **S2: desktop game menu: the nav list now runs into the screen title (regression from adding Almanac).**
   - 1280x800, in game → History (and every other in-game menu screen): nav "History" (y≈120–150) sits right under
     and touching the 48 px title "History" (y≈80–125); "Help" and "Return" touch (y≈665 / 706).
     Round 2's desktop menu had a ~20 px gap with one entry fewer (`iter_02/qa_work/shots/w12_save.png`).
   - Evidence: `w20_history_again.png`, `w21_history_up.png`. Phone layout is fine now (`m12_gamemenu.png`).
   - Suspected: `game/screens.rpy` screen navigation (11 entries in game + Help) with desktop
     `gui.navigation_spacing` and `game_menu_outer_frame` top_padding 120 (~line 555); the phone fix in round 3 only
     touched the small variant.

4. **S3: phone: list and page text is ~7 px tall and dim — Lost & Found, Almanac, save-slot labels.**
   - At 844x390 touch the Lost & Found entries ("TE ···", "BE05 ···") have a cap height of ~7 px in grey on near-black;
     the Almanac body text (x-height ~4 px) and "empty slot" labels are the same size. Not readable on a real phone.
     The floor works as coded (`dh_tsz` makes it 24 px source = 13 px on screen), but Cormorant Garamond at 13 px has
     a ~7 px cap height and ~4 px x-height, and the locked entries are #8c9c9c on near-black.
   - Evidence: `m02_lostfound.png`, `m16_almanac.png`, `m15_load.png`; zooms `qa_work/tmp/lf_zoom.png`,
     `qa_work/tmp/alm_zoom.png`.
   - Suspected: `game/systems/lostfound.rpy:2` `dh_tsz` (floor 24) used by lost_found (~93–112) and the Almanac in
     `game/systems/kit3.rpy`; a ~32 px source floor or the Plex Sans UI face for these lists would read at phone size.

5. **S3: History speaker names are almost invisible (phone and desktop).**
   - "ABENA", "CRANE", "IONE" in History are dark brown on black (~1.2:1), so it isn't clear who said a line.
   - Evidence: `m14_history.png`, zoom `qa_work/tmp/hist_zoom.png`, `w20_history_again.png`.
   - Suspected: `game/screens.rpy` history screen / `history_name` style takes the speaker's `who_color` meant for
     the name plate; give History its own light colour.

6. **S3: timed choice: running out picks "Throw the tiller over" (the +1 Ione-trust option), and the screen never says what the default is.**
   - Let the 5 s bar run out at ch2_timed: History shows the bank branch ("I throw the tiller over…", "Good. Now go.").
     The dev report says the default is "hold straight"; the spec asks that the timeout take "the stated default",
     but only "decide" is shown under the bar.
   - Evidence: `w21_history_up.png`; dev shot `iter_03/shots/dev/timed.png`.
   - Suspected: `game/script/ch2c.rpy:122` `dh_timed_default = 0` (index 0 = bank). Decide which one is meant and
     mark it (e.g. a small "if you wait: …" under the bar or a highlighted default button).

7. **S3: busts end in a hard horizontal cut mid-frame on every choice screen.**
   - With the text box hidden, the bust art stops at y≈632 of 800 (572 of 720) and the background shows under it,
     so Tamsin, Ione, Crane and Wren float as cut-off torsos.
   - Evidence: `w02_tell_menu.png`, `w03_menu2.png`, `w06_be07_retry.png`, `w09_next_menu.png`, `w18_after_timed.png`.
   - Suspected: `game/systems/kit3.rpy` transforms `bust_left/right/center` (`ypos 572`) with bust art that ends at
     the box line; extend the art below 720 or set ypos to the frame bottom.

8. **S3: the clock still covers the departure board's "PIER NINE" header (QA 01 #5, QA 02 #4, open for 3 rounds).**
   - Every booth shot in Night 2: 01:58 / 02:00 sits on the header.
   - Evidence: `w13_menu_oars.png`, `w14_menu_oars2.png`, `w17_be05_retry.png`.
   - Suspected: `game/systems/core.rpy` screen clock (xalign .97 yalign .04) vs `bg booth` at `bgc`.

9. **S3: picture and text disagree in several Night 2 beats.**
   - Barge: "The cabin under the deck… Tamsin sits cross-legged on her bunk… a blanket round her shoulders" over an
     outdoor harbour, Tamsin standing in her cap (`m11_n2_dialogue2.png`, `w01_n2_start.png`).
   - Bite: "She kneels… her head is lower than my hand" while Ione's bust stands at full height; the bite insert
     only comes on the next line (`w10_after_ask.png`; `ch2b.rpy:175–177`).
   - Baker's echo: "sets it on the bollard" inside a room with no loaf and no bollard; its hat is cut by the top edge
     (`w08_next_menu.png`).
   - Oars: the oarsman "on the black water" is the same standing top-hat silhouette as the baker, on land, waving
     (`w15_follow_menu.png`) — the round 2 stand-ins the dev report lists.
   - Suspected: `ch2a.rpy` ~54–70 (barge staging), `ch2b.rpy` 175–177 (move the insert up one line), `kit3.rpy` stand-ins.

10. **S3: set piece 3: a black band with flat grey/brown boxes across the top of the frame.**
    - During the chase and at the Old Bridge the top ~140 px show a black strip with plain rectangles (layer edges),
      and the bridge background is zoomed into an unreadable scribble.
    - Evidence: `w18_after_timed.png`, `w25_be06_retry.png`, dev shot `iter_03/shots/dev/timed.png`.
    - Suspected: `ch2c.rpy` ch2_bridge `camera at cam_tilt_up(240, 2.4)` and the arcade/ferry layers (kit3.rpy)
      not covering the frame after the tilt and zoom.

Cosmetic, not ranked: Extras → Credits still heads the list "THE DROWNED HOUR · M1" while About says Version 0.3
(`m06` in `qa_work/tmp/qa03_sheet1.png`); on the phone Load/Save page "Page 1" touches the top of the slot row
(`m12_gamemenu.png`).

## What passed

- **Phone 844x390 touch, no crash anywhere (round 2's S1 is fixed).** From the title: Lost & Found, Music Room,
  Credits, About, Preferences, Load. In game: History, Save, Load, Almanac, Lost & Found, Music Room, Return.
  No "An exception" screen, 0 console errors (`m02`–`m19`, sheets `qa_work/tmp/qa03_sheet1.png`, `sheet2.png`).
  Phone nav no longer overlaps the title or Return; save slots are 2x2 with readable dates.
- Lost & Found scrolls with a tap on the scrollbar (`m04_lf_bartap.png`).
- Preferences: Music, Sound and Ambience sliders, no Voice slider (`m10_prefs_bottom.png`).
- **Save in Night 2 → reload the page → Load**: same line, same picture, same music (noodle_barge + amb_water)
  (`m13_saved.png`, `m22`–`m24`, `out.txt` 18:52:15 and 18:55:44).
- Rollback: Back twice on the phone steps back two lines (`m20_adv4.png`, `m21_back2.png`).
- Portrait 390x844 shows the rotate card (`m25_portrait_card.png`).
- BE05, BE06 and BE07 reached on purpose; Wren is visible in every skit (round 3 fix holds), claim ticket shown,
  clock restored on "Try again" (QA 02 #5 fixed).
- Choice buttons stay off the heads in every Night 2 choice I saw (QA 02 #6 fixed for these).
- Bite branch "Ask her first" plays ("Nobody asks… I won't take any face").

## Feel notes (against the Tsukihime remake)

1. **Something to look at now, but it doesn't move.** The busts with faces finally fill the frame in every Night 2
   scene, yet each scene holds one pose and one expression: Ione looks the same "shaking" before the bite and saying
   "Thank you" after it. The remake changes pose and expression every few lines and cuts to a close-up at the
   peak; here the inserts do that job but arrive a line late, so the picture keeps trailing the text.
2. **The chase reads as text over still layers.** At the timed choice and on the bridge nobody is seen running or
   leaping; the peak shows Crane twice and the top of the frame shows layer edges. The remake's action beats rely on
   a full-frame CG at the climax; set piece 3 has no single picture that sells "Ione on the roofs".
3. **The bad-end corner teaches, but the retry deflates it.** Wren's rule line and the claim ticket work, but
   coming back from BE06 into the chase climax in dead silence (bug 1) kills the tension, and three skits in the same
   booth with the same Wren pose start to feel like one screen. Where I was lost: the barge "cabin" that is drawn as
   an open quay.

## Not tested (and why)

- Tablet 820x1180 and a 700 px desktop window (each web load took 5–7 min on the loaded machine; time box).
- Night 1 past the prologue on web (SP2 pier fight, the forecast at dawn, new close cuts) — not reached.
- Night 2 played from Start, timing each night, Skip from Night 1 into Night 2: Night 2 was entered through the
  `?path=n2s&qa=dialogue2` harness instead.
- Answering the timed choice in the last second; rollback across a choice and across the timed choice.
- Music Room track 4 → Return on the web (check.sh's phone pass logs the stems silent natively; the build's own web
  menu check reported 0 stems); dragging Preferences sliders.
- Drag-scrolling by touch: synthetic TouchEvents sent to the canvas were not taken (`m03_lostfound_drag.png`), so
  touch drag is unverified; scrollbar taps work.
- Night 1 bad-end retries (bug 1 almost certainly applies, by the same code).

## check.sh on the clean worktree (/work/vn-wt/qa03, origin/main 4030a9e)

Run inside heavyq (ticket vn-qa03) 19:22:15–19:51:29, `nice -n 10`, log `qa_work/check_qa.log`: **ALL OK**, exit 0.
- lint ok (1,312 blocks, 25,984 words), banned terms ok, clues ok (1–17, 19).
- 15/15 autoplay paths reach their ending with the new timeouts: main_ione, main_tamsin, pro_booth, ch1_nothungry
  → M1; be01–be07 → their BE; n2_main (14 menus), n2s, n2_tamsin, n2_ask → N2.
- staged hits 52, unsounded 0; credits index 215 assets, 0 missing.
- title-menu screens 3/3; phone-layout game-menu screens 8/8, stems after Music Room none; 0 exceptions.
- check.sh does not catch bugs 1–3 above: it never takes "Try again", never looks at what is on screen at the same
  time (two Cranes), and its menu pass runs on the phone layout only.
