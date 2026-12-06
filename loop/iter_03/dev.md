# BUILDER 03 — dev report (job d994, 6 Dec 2026 16:25–18:05 SGT)

Game code head: **40bb7b3** on main (pushed; later commits c56b16d, fda6156 touch only check.sh timeouts, tools/webqa and loop/ files). Build: https://sekrekorporat.github.io/drowned-hour/ (gh-pages, built from the
same head by `tools/release_web.sh`, phone menu check run on the local build first; result line at the end).
Tests: `tools/check.sh` on 40bb7b3: result at the end (15 autoplay paths, hits check, credits check, 3 title-menu
screens, 8 phone-layout screens). Shots: `loop/iter_03/shots/dev/` (18 native fixed views + `contact_sheet.jpg`),
`loop/iter_03/shots/dev/web/` (8 phone menu shots at 844x390 from the 40bb7b3 web build, taken with the fixed dh_menus.py).

## Packages (MUST order)

| # | package | done? | commit |
|---|---|---|---|
| P1 | Phone menus never crash | **done** | 9fcec53 (+ 91645cf stems cut at once on leaving the Music Room) |
| P2 | Night 2 "Settling" | **done** | 3c63649 |
| P3 | Sound package | **done** | ebd01d7 |
| P4 | Closer camera wired, staging and text fixes | **done**, items 5-6 partly (see known issues) | c9f8396, 693bd29 |
| merge | side/03a (READY at 17:20, head acbefd2) | **merged** | 76b9289 + a2ab63c (credits) |
| fix | Wren invisible in every skit (found in the QA shot) | **fixed** | 40bb7b3 |

### P1 phone menus
- `game/gui/phone/` now has scrollbar/, slider/, bar/, button/check_*, button/radio_* (the art the small variant asked
  for and crashed on). Small-variant game menu: nav spacing so title, nav and Return do not overlap; save slots 2x2
  with 24 px slot text.
- Music Room: `on "hide"` and `on "replaced"` stop the 3 fight stems (now with no fade, so the web build also reports
  them stopped on the next screen) and bring the title music back.
- Rotate card only for portrait <= 600 px (`tools/web/rotate_hint.html`), so 820x1180 shows the game.
- `tools/webqa/dh_menus.py`: touch context 844x390, opens preferences, history, save, load, Lost & Found, Music Room,
  Credits and Almanac from the running web build, one shot each, exits 1 on an exception screen or an EXCEPTION log
  line. `tools/release_web.sh` runs it before publishing and stops the release if it fails. check.sh opens the same
  8 screens natively on the forced phone layout (`DH_QA=menus`).

### P2 Night 2 "Settling" (`game/script/ch2a.rpy`, `ch2b.rpy`, `ch2c.rpy`)
- Words: **9,519** new spoken/narrated words in ch2*.rpy (lint total 25,984 words, 1,312 blocks).
- Similes in the new text: **36** by `grep -ow "like\|as if\|as though"` = **3.78 per 1,000** (limit 5.0);
  "the way you" **3** (limit 3). Night 1 trimmed from 94 to 78.
- Menus in Night 2: **8** (ch2_morning, ch2_tell, ch2_baker, ch2_bite, ch2_oars, ch2_follow, ch2_timed, ch2_punch).
- Stat gates (variable → both outcomes):
  1. `tamsin_bond >= 3` at ch2_tell ("Tell her everything"): **told** — Tamsin hears the forecast and the date,
     "Five nights", warns Sorin off Pell, writes the count on the ledger cover (245 words, tamsin_bond +1);
     **< 3** → **BE07 Too Early** (rash reckoning, 245 words + Wren skit). Keeping it back is ch2_kept (134 words).
  2. `ione_trust >= 1` at the bite (set by asking first, or by banking the ferry in the timed choice of a replay):
     **gentle** bite text (90 words, hunger −2) and "You asked first. I won't forget that." vs **hard** bite text
     (93 words, hunger −3) and "Next time, clerk, you ask me what it costs". ~110 words differ in all.
  3. `ch1_choice` (Night 1 ending choice) changes Ione's opening at the booth (73 vs 58 words).
- Clues re-planted with `clue(n)` at the line: 4 (the loaf), 8 (barge), 10 (Gazette map), 15 (the Sodden), 19
  (tidewarden bells). The clue check lists 1-17 and 19.
- Bad ends: BE05 After Two (follow the oars), BE06 Punched (punch Crane's ticket), BE07 Too Early (above); rule lines
  in BADENDS; Wren skit for each (>= 120 words, rule stated once, Ballast).
- Set piece 3, the canal chase (ch2c): 3 parallax layers (arcades bg, ferry lamps, arcade pillars at their own
  speeds), ferry bow bob, Crane's 2 leap arcs, Sorin at the tiller, arch passing overhead as a black wipe, Crane
  lands on the old bridge, the punch temptation (BE06). **Timed choice, 5 s, visible countdown bar** (default = hold
  straight). 13 camera ops in the chase; every staged hit has a sound (hits check).
- Insert uses in Night 2: 7 shown under narration (gazette, loaf, almanac_page, bite, punch twice, tiller), busts in
  every Night 2 ADV scene (bione 15, btamsin 5, bcrane 3).
- End card "END OF NIGHT TWO · Next: Night Three, “The Gala”" is the last screen; Night 1 still logs M1.
- Almanac (game menu): pages 1-2 unlock in Night 2.
- Tests: AUTOPATHS n2_main (→N2, 14 menus, Start to the Night 2 card in one run), n2s, n2_tamsin, n2_ask, be05, be06,
  be07: 15 paths in all. qa marks bite, sp3, timed, almanac, dialogue2 in `tools/qa_native.sh`. `DH_START=ch2`
  starts at Night 2 with seeded stats.

### P3 sound
- Rain `amb_rain_harbour.ogg` at **-24.3 LUFS** (992,250 frames kept), on its own `amb` channel with an **Ambience**
  slider in Preferences.
- `pier_fight_str.ogg` at **-21.0 LUFS, -5.3 dBTP**, 2,565,818 frames (same as the other stems), loop seam ok.
- A sound on every staged hit: `tools/sound/hits.py` (in check.sh) → staged hits 52, unsounded 0.
- `config.has_voice = False`; `paper.ogg` on choice and menu buttons.

### P4 staging
- Busts: `image b<name>` for the 10 SIDE A busts at zoom 0.63 (head 197-212 px on a 720 px screen); fallback crops of
  the round 2 sprites stay in the code for any missing file (none missing after the merge). Night 1 busts: barge,
  noodles, gantry, Ruth's office, SP1 Crane, all skits (Wren).
- Inserts: 15 `insert <name>` images with a 45 % dim layer and a 0.4 s dissolve; Night 1 uses bell_rope, coin_palm,
  cuff_marks, watch_stopped, gazette; SP2 close cuts sp2_eyes_streak and sp2_barb_wrist (0.8-0.9 s each); SP1
  sp1_crane_close. `INSERTS_MISSING` is empty.
- crane_far is out of the lunge and stands at the edge (sp_far 0.14 / 0.88).
- Text box 150 px at 1280x720 with the top 40 px fading (no rule); 28 long lines split to 3 lines max; quick menu
  moves to the top right of the box during ADV so it never sits on text.
- Choices: band at y 440 by default, `dh_choice_y` per menu (pro_step 610) so buttons stay off heads; the clock is
  hidden in bad ends and restored on retry.
- Text and picture agree: prologue clock time "two forty-four", one bell order given once, noodle branch lines, the
  03:12 forecast seen from the booth with Ione on screen.
- Title subtitle "a Pier Nine story", menu panel fades to the right.

### Credits
- `art_src/CREDITS_art3.md` pasted into CREDITS.md ("Round 3 art (SIDE A, iteration 3)": own-work busts and inserts,
  3 Cleveland CC0 backgrounds with record links).
- New `tools/credits_index.py`: a "File index" section in CREDITS.md with one line per shipped asset (215 files);
  `check.sh` now fails if any file under game/ has no line. In-game Extras → Credits names the bust/insert tools.

## What SIDE A delivered (side/03a, merged)
- Delivered: 10 busts (`game/images/bust/`), 15 inserts (7 Night 2 + 8 Night 1), 3 backgrounds bakery / arcades /
  old_bridge (+ _wide), bust_check / insert_check tools, CREDITS_art3.md.
- Not delivered: far-shot figures tidewarden, baker, dace, crane_leap → the game uses the round 2 fallbacks
  (constable, cabman, cabman, crane_tip), set in kit3.rpy; forecast redraw (fx/forecast_comp/far unchanged).

## Known issues
- Far-shot figures are round 2 stand-ins (above); the oarsman, the baker's echo and the tidewarden reuse other
  figures' silhouettes.
- The forecast body is still the round 2 composite (redraw not delivered).
- Departure-board header vs clock time was not re-checked this round.
- Phone variant text box keeps its round 2 height (240 px art); only the desktop box went to 150 px.
- Web menu shots: the first menu check (in release_web.sh) saved the last 4 shots one screen late (Lost & Found shot
  showed the dissolve to Music Room, and so on). Fixed in fda6156 (shots timed from the READY line, stale ones
  skipped); the 8 shots in shots/dev/web/ are from the fixed script and match their names. Screenshots under
  SwiftShader take 4-7 s on a loaded machine, so the game's 5.5 s hold per screen is tight; next round the hold
  could be longer on the web (screens.rpy DH_QA == "menus" timer).
- In fast-skip QA shots the "Almanac page 2 added" notify stays on screen into later shots (real play: 3 s).
- Music is still provisional (Parvez's keep/redo pending).

## Results

- **Lint:** 0 errors; 1,312 dialogue blocks, 25,984 words, 16 menus, 72 images, 34 screens.
- **check.sh on 40bb7b3** (log: `iter_03/check_dev.log`), run while 4 other heavy jobs shared the machine:
  lint ok, banned terms ok, clues ok (1-17, 19), **13 of 15 paths ok** (be01-be07, pro_booth, ch1_nothungry,
  n2_main 14 menus Start→END OF NIGHT TWO, n2s, n2_tamsin, n2_ask), hits 52 / unsounded 0, credits index 215 / 0
  missing, 3/3 title-menu screens, 8/8 phone-layout screens (stems after Music Room: none), 0 exceptions.
  main_ione and main_tamsin were killed by the old 180 s path timeout before reaching their card (no exception;
  the X server stopped with the timeout). Re-run alone right after with the new 300 s timeout (c56b16d):
  **main_ione → M1 in 56 s, main_tamsin → M1 in 152 s, 7 menus each, 0 exceptions.** So 15/15 paths reach their
  ending; a clean full run of check.sh with the new timeouts was not repeated before the hand-off (judges started 18:09).
- **Web:** `tools/release_web.sh` on 40bb7b3: web build 72 MB, phone menu check **8/8 opened**, QA_STEMS after Music
  Room `perc=-,str=-,lead=-`, pushed gh-pages (40bb7b3). https://sekrekorporat.github.io/drowned-hour/
- **Shots:** 18 native fixed views in `shots/dev/` (title, choice, nvl, sp1, forecast, dialogue, sp2, choice2, skit,
  lostfound, musicroom, credits, dialogue2, bite, almanac, timed, sp3, ending) + `contact_sheet.jpg`; the skit shot
  was retaken after the Wren fix (40bb7b3) and shows her bust.
- Hand-off: gate 18:02 FULL (LEAD fable high, QA and SOUND opus high); launchers 50e6 / 635d / e50f; state.json phase
  "judge"; the three judges started 18:09 (lead03 b236, qa03 9492, meval03 93a0).

