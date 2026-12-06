# QA 04 — THE DROWNED HOUR

Judged: the SHIPPED web build https://sekrekorporat.github.io/drowned-hour/ (gh-pages 621be89 = game commit 8efd5f6,
00:48), plus tools/check.sh on a worktree of origin/main 5e2e42e (/work/vn-wt/qa04, removed after). main was one fix
ahead of the web build: 30e8f10 "Try again restores the HUD time" is NOT shipped (bug 2).
Driver: `qa_work/qa04.py` (Playwright on $CHROMIUM/SwiftShader, real mouse clicks, touch taps and keys; the harness
`?path=..&qa=<mark>` only reaches a scene, play after the mark is manual). Logs `qa_work/run1..20.log` (+
`shots/qa/out.txt`), consoles `shots/qa/console_*.log`, shots `shots/qa/`, sheets/zooms `qa_work/`.
Queue: check.sh went through heavyq as vn-qa04 (waited 01:26-03:07 behind lb-build09s). Browser play ran outside the
queue at nice 5 (as QA 03). Screenshots took ~45 s each under load, and the workspace hit its disk quota three times
(03:40, 04:06, 04:23; not my files, but each stop killed my running browsers), so coverage is smaller than planned
and all timings are slow-machine timings.

## Bugs (ranked)

1. **S2 (top; S1 for anyone on a slow device) — the timed choice ignores clicks: "Throw the tiller over" cannot be
   taken on the web build.** Steps: `?path=n2s&qa=timed` (desktop 1280x800), click "Throw the tiller over. Put the
   bow on the bank for her." while the bar counts down. 6 tries, 6 times the game took "Hold her straight": single
   clicks at +0.7 s, +3.5 s, +4.4 s, +6.1 s after the mark, 7 clicks spread over 5.5 s, and a slow hover +
   press/release at +1.0 s. History shows no choice line: "Sorin!" then "I hold her straight..." (`t6_history`).
   No harness menu line was logged, so the real menu was up. Control: an untimed menu reached the same way
   (`?path=main_ione&qa=choice`) took its click at once ("I put my hand flat on the window.", `mc_after_click`).
   Evidence: `shots/qa/t5_history_1280x800.png`, `t6_history_1280x800.png`, `t4_*`, `qa_work/run13..18.log`,
   `shots/qa/console_timedspam_1280x800.log`. Suspected: game/screens.rpy choice screen (8efd5f6 lines 216-229):
   `timer 1.0 repeat True action SetScreenVariable("_dh_left", ...)` restarts the interaction every second; on a slow
   web frame the press/release seems to fall into those restarts. Drawing the count without restarting the
   interaction would fix it. Check natively and on a phone. check.sh's TIMEOUT_CHECK only proves the run-out side.
2. **S2 — the shipped build restores the wrong clock after "Try again" (main has the fix, the web does not).**
   Steps: desktop, real clicks from Start: Step into the echo -> "Hold on. I want to see his face." -> bad-end card ->
   claim ticket -> "Try again from the last choice". HUD showed 02:51 at the choice, **02:40** after Try again,
   while the text says "The courier's watch says 02:59." Music and echo come back (echo_layer playing at +1.5 s).
   Evidence: `shots/qa/console_play_1280x800.log` (DH SMOKE 03:04:31 vs 03:06:48), `qa_work/run4.log`.
   Suspected: game/systems/core.rpy dh_menu clock. Fixed in 30e8f10 (check.sh: "RETRY BE01 OK ... clock 02:51"); ship it.
3. **S2 — Music Room "3. Echo Layer" never plays.** Steps: title -> Music Room -> click "3. Echo Layer", wait. 45 s
   later the main theme is still playing and still marked as playing (run 6, `shots/qa/m3_echo_1280x800.png`); the
   same in run 4 (the fight stems kept playing) and run 5 (booth_night kept playing). Tracks 1, 2, 4 (all 3 stems), 5, 6
   and 7 start; Stop silences; Return stops the stems and brings the title theme back. The file is served (200, 632 KB)
   and plays in game on the "echo" channel. Evidence: `qa_work/run4.log`, `run5.log`, `run6.log`, `qa_work/sheet_m2.jpg`.
   Suspected: game/systems/lostfound.rpy:150 (`dh_mr.Play("audio/music/echo_layer.ogg")`). Check natively with
   renpy.music.get_playing() after the click.
4. **S2 — Bell Stair: ledger line 4 "Paid: the next birthday" is drawn under the quick-menu row and the textbox top**,
   struck through by "Back History Skip Auto Save". Steps: `?path=n3s&qa=bell2`, 6 clicks. ledger_line_4 ink is y
   539-627 of 720, and `camera at cam_push(1.1, 9.0)` pushes it down to ~600-690. Line 1 runs through Tamsin's eyes.
   Evidence: `qa_work/z_bell_paid.png`, `qa_work/sheet_bell2.jpg`, `shots/qa/m_bell2_00..06_1280x800.png`.
   Suspected: game/script/ch3a.rpy:250 (cam_push), game/systems/kit4.rpy ledger images (49-60, 110-120).
5. **S3 (not reproduced) — phone 844x390 touch: once, fast taps left the game stuck on one prologue line.**
   Run 4 tapped every ~1.9 s from Start: "Every death in this city leaves one: the last hour of a life..."
   (prologue.rpy:175) then stayed for 15 min (907 s) of taps (Skip greyed, amb_rain_harbour playing, no exception),
   while the same loop with mouse clicks at 1280x800 reached the first choice in 284 s. The final run (run 20, 2.5 s
   taps, nothing else of mine running) went past line 175 and **reached the first choice by real taps** (1702 s, 98
   taps). So touch play works. The stall is unexplained (slow machine, or taps landing during the 02:51 whip/rain
   transition). Evidence: `shots/qa/p_choice1_844x390t.png`, `qa_work/run4.log`, `run20.log`,
   `shots/qa/td_choice_844x390t.png`. Suspected: prologue.rpy:163-175 (`camera at cam_whip`, rain layers).
6. **S3 — Bell Stair: the words and the sound disagree with the text.** The art reads "Paid: the next birthday" and
   shows it before the price is paid; Tamsin says "Paid: my next birthday" (ch3a.rpy:285). amb_rain keeps playing
   (step-4 probe: amb_rain only) while the text says the rain stopped sounding like rain; my probes found no
   silence. Evidence: `qa_work/run3.log`, `qa_work/sheet_bell2.jpg`. Suspected: ch3a.rpy 248-300, kit4.rpy.
7. **S3 — timed choice: picture vs text.** "Ione is clinging to the bow rail" and "Her face is black with soot" play
   over the empty arch: no boat, no Ione. Evidence: `qa_work/sheet_timed.jpg`, `shots/qa/t3_after_answer_1280x800.png`.
   Suspected: ch2c.rpy 146-160.
8. **S3 — the quick-menu row collides with content.** At 844x390 the second choice box ("Stay in the booth.") covers
   Back/Skip (`shots/qa/pb_ready_844x390t.png`). At the gala the row (y 631) sits on the three bust coats
   (`shots/qa/m_gala7_00..02_1280x800.png`), and Crane's dark band across the eyes still reads as a blindfold (known).
   Suspected: screens.rpy choice ypos with dh_choice_y 610 on phones; ch3b.rpy gala7 staging.
9. **S3 — two art seams.** Bite opener: the HUD clock "00:51" sits on the PIER NINE board header
   (`shots/qa/m_bite_1_00_1280x800.png`, `qa_work/z_clockboard.png`; ch2b.rpy bite scene). Bridge peak: the old_bridge
   strip ends in a hard straight edge across the sky (`qa_work/sheet_sp3.jpg`; ch2c.rpy sp3 / bg old_bridge).
10. **S3 — rolling back after "Try again" walks back into the death.** Back x3 after Try again: retry menu -> claim
   ticket -> "Mister Clerk. There's always a next." (bad-end text). Standard Ren'Py, but the retry stops feeling like a
   clean return. Evidence: `qa_work/run4.log` (03:07:19-03:07:48). Suspected: core.rpy retry; a
   `renpy.block_rollback()` after the jump back would stop it.

## Passed on the web build (real input)
- Phone 844x390 touch from the title: Start -> real taps -> first choice (run 20).
- Desktop from the title: Start -> advance -> first choice -> BE01 -> bad-end card -> claim ticket -> retry menu
  (wren_waltz) -> Try again (echo_layer back). An untimed harness menu takes a click (`mc_after_click`).
- Save in Night 3 (gala1) -> reload the page -> title Load -> slot -> same line, same clock 21:40, main_theme +
  amb_gala playing again; the slot keeps its thumbnail across the reload (`qa_work/sheet_sl.jpg`, `shots/qa/sl_*`).
- Timed choice: running out takes "Hold her straight" (bar "hold her straight in 3..."). Rolling back across it
  (PageUp x6) brings the menu back with a fresh countdown, which runs out to the same default; no crash (`sheet_t3.jpg`).
- Gala 3 busts (Pell, Crane, Hester) drawn and fitting at 1280x800 and 844x390 touch (round-3 alpha bug fixed).
- Bite: one Ione at a time, echo_layer + rain. Bridge peak: one Crane, 3 fight stems.
- Tablet 820x1180 touch and a 700x800 window: game shown, no rotate card (`title_820x1180t.png`, `title_700x800.png`).
- Quick-menu Skip runs (21:40 -> 22:00 in 8 s), but only tested in harness mode, which forces skip_unseen on (`sheet_skip.jpg`).
- Music Room: 6 of 7 tracks start, Stop silences, Return restores the title theme (track 3 is bug 3). Under this load a
  track's first play took up to ~30 s and the "playing" mark lagged one click; likely the machine, not the game.

## Feel notes (against the Tsukihime remake)
1. The Bell Stair is the right kind of scene: writing on the image, the camera pushing in, a price named. But in
   the remake a line like that is set in clear space and held in silence. Here the push buries line 4 under the UI
   and the rain never stops, so the line that should land hardest is the hardest to read.
2. The bad-end loop has the remake's "teach me" charm (card, Wren's waltz, claim ticket). The one timed choice
   should be the sharpest moment in Night 2, but on the web it can't be answered, so it plays as an unanswerable
   bar. And on the shipped build Try again winds the clock back 11 minutes, which breaks the "same hour, again"
   promise.
3. The gala crowd (silhouettes raising glasses behind three busts) reads well at both sizes. It is the closest the
   game gets to the remake's layered scenes, but the busts are flat and equal: the remake lights or moves whoever is
   speaking, and dimming the two who are not would do it here. The timed-choice frames with no boat and no Ione are
   the opposite case: the remake never narrates the climax's action over an empty plate.

## Rig / autopilot numbers
- check.sh on 5e2e42e (heavyq vn-qa04, `iter_04/check_qa.log`): **NOT all OK.**
  - Paths: 22 of 26 autoplay paths reach their ending (all Night 2, Night 3 and BE01-BE11 paths). The 4 Night 1 paths
    (main_ione, main_tamsin, pro_booth, ch1_nothungry) FAIL with 'none' (expected M1). Their run.log says "X connection
    to :407 broken": the Xvfb display died, check.sh calls it "X display lost (not a game failure)", and its one
    retry died the same way. That is an environment failure, not a verdict on Night 1. Not re-run: heavyq was full
    of LANEBREAK tickets until after 05:25.
  - Passing checks: RETRY BE01-BE11 all OK, with the clock now logged (BE01 02:51, BE02 00:21, BE03 02:00, BE04 01:34,
    BE05 02:00, BE06 02:47, BE07 15:05, BE08 02:02, BE09 22:30, BE10 01:05, BE11 21:05). TIMEOUT_CHECK ok (ione_trust
    1 -> 1). Doubles 0. Staged hits 83, unsounded 0. Credits 253 assets, 0 without a line. Clues 1-19 ok. Ledger OK
    (65 lines). Title screens lostfound/musicroom/credits open.
  - Log tail: it then repeats sections and ends in "line 117: ay: command not found" / "line 130: OUT: unbound
    variable". tools/check.sh was rewritten at 03:41:31 while it ran (bash reads the file as it goes), so the tail
    comes from that edit, not from the game.
- Builder's re-ship check (`check_reship.log`, native): RETRY OK BE01-BE11; TIMEOUT_CHECK ok; doubles 0; staged hits
  62, unsounded 0; credits 253 / 0.
- RETRY on the shipped web build (my harness runs, Ren'Py channel state): BE06, BE08, BE09, BE10, BE11 OK
  (`qa_work/run1.log`, `run2.log`). Harness autoplay never creates the browser audio layer, so these prove Ren'Py's
  channels only. I listened only in the real-click runs (BE01 above).
- rig.txt (builder, 23:22): every screen OK at 1280x800 and 844x390 touch, 0 overlaps, cap >= 10.6 px; 390x844 shows
  the rotate card by design. It measures text size only: it did not catch bug 8. wrapcheck: 1 ADV line over 3 lines
  (ch2c.rpy:287).

## Could not test
- Night 1 past the prologue on the web (pier fight, forecast at dawn); Night 1 retries other than BE01; BE02-BE11 with
  real clicks (harness only); Night 3 from Start (only from harness marks gala1/gala7/bell2); BE08 by hand.
- The bank option of the timed choice at all (bug 1), so its branch and trust gain were never seen on the web.
- Phone play past the first choice: phone save/load, phone retry, phone rollback across 3 choices (run 20 reached
  the first choice at 04:55 with no time left; harness-reached menus have nothing to roll back to, because
  fast skip leaves no rollback points). Why run 4's fast taps stalled (bug 5).
- Skip on real (non-harness) play, and whether a click stops it; Auto; Q.Save/Q.Load.
- Lost & Found, Almanac, save slots and History text at 844x390 by hand; touch drag on lists; the Credits roll; the
  endings list.
- Real audio levels and the Bell Stair 2 s silence by ear (the probe gives channel names and volumes only).
