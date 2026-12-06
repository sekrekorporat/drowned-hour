# THE DROWNED HOUR — round 4 spec (written by LEAD 03, 6 Dec 2026)

Round 3 score 36/50 (`iter_03/eval.md`, delta +4, no hard fail, PLATEAU no). Theme of round 4: **Night 3 to the
split, with the picture telling the same story as the text.** Free routes only (CC0 / CC-BY / OFL / own
procedural), S$0, no AI art, no GPU, no paid service. Requester first: a `iter_04/haenemn_*.md` file or a new message
from Parvez in the thread beats this spec. Open asks to him (do not ask again): music keep/redo (board, msgs 38405
and 38656) and the character-look sheet + scope A/B (msg 38708, board 2214). **Until he picks a look, everything
new is drawn in the current paper-cut kit and no full-cast redraw is started.** If he picks scope B (one complete
ending first), that changes round 5, not this round: Night 3 is needed either way.

Read first: `iter_03/eval.md` (MUST/SHOULD, proofs re-opened, weakest prose), `iter_03/ref_compare.md`,
`iter_03/qa.md` (QA 03: 3 S2, 8 S3), `iter_03/sound.md`. Visual briefs: `iter_04/visual/README.md` + six
`cur_*_annotated.jpg`. Reference side-by-sides (local, never committed): `iter_03/ref/*.jpg`.

Story canon for Night 3: `plot_iterations.md` (plot v6: clue map rows 9, 10, 11, 16, 18; chapter outline "Ch3, Night
3 The Gala"; bad-end table rows 08-11) and `PLAN.md` §3 (rules), §5 (cast: Pell, Hester Vane), §9 ★4. Where PLAN
and plot v6 disagree, plot v6 wins.

Order for MAIN if time runs short: Package 1, then 2, then 4, then 3. A package that is not finished is listed in
`dev.md` with what is left; nothing half-wired ships (lint and every autoplay path stay green).
Every claim in dev.md carries its proof path (STANDARD §13.1): a shot the builder opened, or a log line.

File ownership (no overlap): SIDE A owns `tools/art/*` except `tools/art/make_ui.py`, and `game/images/**`,
`art_src/**`. MAIN owns everything else, including `game/gui/**`, `tools/art/make_ui.py`, `CREDITS.md`, all `.rpy`
files, `tools/*.sh`, `tools/webqa/*`, `game/audio/**`. MAIN does not regenerate or edit images under
`game/images/`; SIDE A does not edit `.rpy` files or CREDITS.md. MAIN merges `side/04a` before its final check and
pastes `art_src/CREDITS_art4.md` into CREDITS.md (+ file index). File names below are fixed so MAIN can write
`image` / `show` lines before the art lands; if a file is missing at merge, MAIN falls back (`dh_img(path,
fallback)`) to the nearest existing picture for that line and says so in dev.md.

---

## Package 1 (MAIN) — Retry and menus whole, and the rig that proves it  [MUST 3]  (~30 min, first)
Files: `game/systems/lostfound.rpy`, `game/systems/core.rpy`, `game/systems/kit3.rpy`, `game/screens.rpy`,
`game/gui.rpy`, `game/systems/phone.rpy`, `game/script/ch2c.rpy`, `tools/check.sh`, `tools/webqa/dh_menus.py`,
`tools/webqa/dh_web.py`.
1. **Retry restores sound.** Today `label badend` (lostfound.rpy ~50-82) stops music, amb, echo and the stems, and
   "Try again from the last choice" restores only `dh_last_clock`. In `dh_menu()` (or wherever `dh_last_clock` is
   stored before each menu) also store `dh_last_audio`: the playing file of the `music`, `amb` and `echo` channels
   (`renpy.music.get_playing(channel)`) and the three stem volumes. On retry: replay each with `fadein 1.0` and
   set the stems back. Test in check.sh: for every bad end (BE01-BE07 and this round's), autoplay to it, take
   retry, and assert that music / amb / echo files and stem volumes equal the values stored at that menu.
   Acceptance: the test prints one OK line per bad end; 0 mismatches.
2. **Timed choice.** ch2c.rpy:123 `$ dh_timed_default = 1` ("Hold her straight"); the countdown bar's label
   reads "hold her straight in 5… 4…" (the text of the default option, lower-case, then the seconds), not
   "decide". The safe/main rule of HANDOFF.md (index 0 = main option) stays for autoplay: the timeout is the
   exception and is tested by one new AUTOPATH that lets the bar run out and asserts `ione_trust` did not rise.
3. **Desktop game menu.** With the Almanac entry the nav column runs into the 48 px title (QA w20). Nav spacing
   or font so that at 1280x720 the last nav entry ends >= 24 px above the Return button and the first starts
   >= 24 px below the title's baseline: 0 px overlap, measured on a shot.
4. **Phone text.** Game-menu lists on the phone variant (Lost & Found rows, Almanac body, save-slot names and
   times, History): source size >= 32 px (ink >= 10 px at 844x390), colour #e8dcc0 or lighter on the dark panel
   (>= 7:1). Raise the `dh_tsz` floor (lostfound.rpy:2) accordingly. Lists must still scroll, not clip.
5. **History names.** Speaker names in History: #d9b26a (or the character's `who_color` lightened to >= 7:1 on
   the History background). No name under 7:1.
6. **Clock vs board.** The clock never covers the departure board's "PIER NINE" header (open since round 1): on
   the booth backgrounds move the clock to the top-right corner (xalign 1.0, 16 px margins) or shift the board
   layer; check on `dialogue.png` and the title-adjacent booth shots.
7. Credits header: the version from `config.version` (no "M1"). Release builds show no `renpy.notify` test overlays.
8. **Rig (STANDARD §13.3, LOOP.md CHECKS).** Extend `tools/webqa/dh_menus.py` so one run opens **every screen**
   (title: Start, Load, Preferences, About, Help, Lost & Found, Music Room, Credits; in game: History, Save, Load,
   Preferences, Almanac, the choice screen, the timed choice, a bad-end card, the skit, the end card) on the
   **shipped web build** at **1280x800, 844x390 (touch) and 390x844 (touch)** and writes `iter_04/rig.txt`:
   one line per screen x viewport = OK / EXCEPTION / OVERLAP (two text boxes intersecting) / SMALL (ink < 10 px),
   plus check.sh's sound-hit line (staged hits N, unsounded 0) and the wall-clock of each native fixed view
   (`qa_native.sh` start-to-shot seconds, as the regression number). Acceptance: 0 EXCEPTION, 0 OVERLAP; SMALL only
   on the 390x844 rotate card.
9. **Smoke play (§13.2)** on the shipped web build, real clicks, at 1280x800 and 844x390: title → Start → a choice →
   save → load → rollback → a bad end → Try again → Extras (Lost & Found, Music Room, Credits, each opened AND
   closed) → quit to title. `iter_04/smoke.txt` with PASS/FAIL per step. Acceptance: all PASS.
Run the heavy steps through `/work/pale-atlas-ops/heavyq vn-build04 -- ...`; if the queue is jammed for > 10 min,
run with `nice -n 19` directly and say so (as rounds 2-3 did).

---

## Package 2 (MAIN) — Night 3, "The Gala"  [MUST 1]
Files: new `game/script/ch3a.rpy`, `ch3b.rpy`, `ch3c.rpy`; `game/script/skits.rpy` (skit_BE08..BE11);
`game/script/ch2c.rpy` (the end card now leads into Night 3); `game/systems/core.rpy` (AUTOPATHS, stats, clue list);
`game/systems/lostfound.rpy` (tickets BE08-BE11, milestone N3); `game/systems/kit3.rpy` (Almanac page 3, new
transforms and `image` lines); `SPEC.md`, `STATUS.md`.
Size: **>= 9,000 new words** (lint total >= 35,000), >= 6 menus, playing time about 35-45 min.
Beats in order (the builder writes the prose; this is the content list, canon in plot v6):
**ch3a — day and dusk**
1. Morning Gazette: a fourth drowning, one stair nearer. Sorin pins the four places on the booth's harbour chart
   and the pins make a line that ends at Pier Nine (clue 10, third data point; `inserts/map_pins.jpg`). He does not
   yet know why.
2. Noodle barge: Abena, Tamsin, the noodles. Third chance to skip them: `noodles_skipped >= 3` → **BE10 Terminal
   Hunger** (rule: eat; comedy; lore: Abena's prices are a reckoning joke). Abena on Maren: they never found her to
   bury (clue 16 re-planted, one line, not underlined).
3. The invitation: a violet-edged card from the Exchange, "RSVP, signature in ink, please" (clue 18,
   `inserts/rsvp_card.jpg`). Menu: reach for the pen / send word by Linus. Either way Tamsin stops the pen
   ("Never in ink."): no bad end here, it loads the guest book.
4. **★4 The Bell Stair** (PLAN §9, 10 shots): Tamsin takes him up the stair at dusk and reckons in front of him.
   Shots: (1) wide `bg bell_stair`, two busts; (2) her hand draws the first ledger line: `fx/ledger_line_1.png`
   revealed left to right by an ATL crop in 1.2 s; (3-5) lines 2-4, each with a bell tone (`bell_far.ogg` at
   pitches 1.0 / 0.89 / 0.75 / 0.67 via separate short calls, `{w}` synced); (6) the falling bell:
   `inserts/bell_falling.jpg`, zoom 1.0 → 1.25 over 4 s, text at `{cps=8}`; (7) "Paid: my next birthday";
   (8) `inserts/white_strand.jpg`; (9) 2.0 s of silence (all channels faded); (10) the bell lands softly
   (`bell_far` volume 0.3). >= 3 moving layers in shots 2-6 (lines, dust or rain plane, a slow camera).
   Gate: `tamsin_bond >= 3` → she tells him the price and what she read at Bollard Nine ("reckoners read open
   accounts", clue 9 paid); below 3 she does the sum and hides the price; the white strand shows either way.
   Almanac page 3 "Reckoning" unlocks (3 short paragraphs, rule + cost + what it cannot do).
**ch3b — the Exchange gala (21:00-01:00)**
5. The door and the **guest book** (`inserts/guest_book.jpg`): menu sign / "my hands are wet" / let Tamsin sign
   for both (gated: only with `tamsin_bond >= 3`; she signs in pencil). Sign → **BE11 Guest Book** (rule: a
   signature is consent; Hester buys his hour on the spot).
6. **★5 The Gala Floor** (new shot list, 10 shots): (1) wide `bg exchange_hall`, chandelier glow layer + two crowd
   silhouette planes drifting at 12 and 24 px/s; (2) Hester Vane enters frame right (`bust/hester.png`), violet
   accent; (3) Pell at the far pillar (`bust/pell.png`), brass watch chain; (4) Crane crosses the floor between
   them: ONE Crane (bust only, no far sprite); (5) the quadrille starts: camera drift 40 px with the music;
   (6) `inserts/gala_gloves.jpg` (Crane's gloved hand offered); (7) the three in one frame for exactly one line
   (busts at x=0.2 / 0.5 / 0.8, the only 3-bust frame in the game); (8) Crane's line that pays clue 11: he knows
   what Sorin is and what comes due "on the seventh"; (9) every clock in the hall strikes; Ione seen once at a
   high window (`bust/ione_soft.png` at alpha 0.6, 1.5 s); (10) Sorin alone under the chandelier.
7. Pell takes him aside: menu tell Pell about Ione's contract / lie badly / say nothing. Tell → **BE09 Benefactor**
   (rule: Pell will cage you; lore: the Clock Tower has a room built for one). Gate: with `ione_trust >= 2` Sorin
   has a fourth option ("ask what the room in the tower is for") that gives a clue-12 echo and no bad end.
8. Hester's map room: the Exchange's tide-bond chart over the Gazette's drownings. **L1 answered: the funnel**:
   the drownings are being walked toward Pier Nine, one stair a night. The reader gets the how here and the who
   only as far as plot v6 allows for Ch3.
**ch3c — Pier Nine, 01:00-03:00**
9. Back at the booth: one optional step-in (an echo on the stair nearest the pier; `drowned += 1`). **BE08
   Waterlogged** fires in any night when `drowned >= 5` after a step-in (rule: step-ins cost memory; lore: his
   blank places are older than his step-ins). Check that 5 is reachable by Night 3 and avoidable.
10. Sorin learns he holds the hour, partly (plot v6 wording; nothing beyond it). Ione and Tamsin both at the
    pier for the first time in one scene (2 busts).
11. 03:00, the split: the choice exists on screen; on a first playthrough only Ione's side is open (PLAN route
    lock), the other option shown locked with a small padlock ticket. End card **END OF NIGHT THREE**, milestone
    `N3` in Lost & Found ("the story continues", not an ending).
Rules for the writing (from eval.md): similes <= 4.0 per 1,000 words; "the way a" <= 0.5 per 1,000; every clock
time spoken matches the HUD clock within the scene; no rule delivered as reported summary when its speaker is in
the room; no line describing a place or pose the picture does not show (see Package 4 for the picture side).
Night 2 text fixes in the same pass: ch2b.rpy:171 and :205 (the "ten-forty" at 00:51 → the boat that is due);
"the way a" <= 4 in ch2*.rpy; ch2b.rpy:98-102 as 3 spoken rules with one interruption.
Systems: each menu has `$ menu_key`, index 0 = safe/main; each bad end = `call badend("BEnn")` + `skit_BEnn` with
Wren teaching the rule in <= 25 lines and one joke; `$ clue(n)` for 9 (paid), 10, 11 (paid), 16, 18; >= 2 gates on
Night 1-2 stats (listed above: `tamsin_bond >= 3` twice, `ione_trust >= 2`); new AUTOPATHS: n3_main, n3_low_bond,
be08, be09, be10, be11, n3_timeout-free variants as needed (>= 6 new).
Sound for Night 3 uses what exists (booth_night, noodle_barge, echo_layer, sting_count, the stems, the 18 SFX):
gala = `noodle_barge` is NOT a waltz; use `wren_waltz` only in skits. For the gala floor use `main_theme` at 0.5
under an own-work crowd bed (`amb_gala.ogg`: brown-noise murmur as in Package 3 item 1, band 200-1,200 Hz, -28 LUFS)
and say in dev.md that `gala_quadrille` (PLAN §8) is not written yet. Any NEW music cue is posted once for Parvez
with a board item; none is required this round.
Acceptance: check.sh ALL OK with the clue check listing 1-19; every new path green; lint word count >= 35,000;
`grep -c "the way a" game/script/ch3*.rpy` <= 5; 4 new skits reachable; Almanac shows 3 pages; native shots of
shots 2, 6 (Bell Stair) and 1, 7 (Gala Floor) opened by the builder and listed in dev.md.

---

## Package 3 (MAIN) — Sound package of SOUND 03, as written  [SHOULD 1]
Files: new `game/audio/sfx/amb_room.ogg`, `game/audio/sfx/whoosh.ogg`, `game/script/ch1d.rpy` (~41-62),
`game/script/ch2a.rpy` (~19-27), `game/script/ch2b.rpy` (~136, ~219), `game/script/ch2c.rpy` (~59),
`game/systems/lostfound.rpy` (mr_fight ~125), `CREDITS.md` (+ file index), optional `music_src/` + new cue.
1. **Room tone + the chandler's bell.** Make an own-work loop:
   `ffmpeg -f lavfi -i "anoisesrc=color=brown:amplitude=0.6:duration=30:seed=7" -af "highpass=f=40,lowpass=f=350,loudnorm=I=-30:TP=-12" -ar 44100 -ac 2 -c:a libvorbis -q:a 4 game/audio/sfx/amb_room.ogg`
   (CREDITS: "own work, CC0, ffmpeg brown noise"). ch1d.rpy:43 → `play amb "audio/sfx/amb_room.ogg" fadein 3.0`
   (replaces the `stop amb`, the channel crossfades), `stop amb fadeout 3.0` before `jump ch1_shift`; at ch1d.rpy:59
   `play sound "audio/sfx/bell_far.ogg" volume 0.6`. Same at ch2a.rpy:20 (amb_room after the chapter card's
   `stop music`) with bell_far at :22, `stop amb fadeout 2.0` before `jump ch2_gazette` (ch2_gazette starts amb_water).
   Check: amb_room -30 ±1 LUFS, seams.py seam_jump ≤ p999_step; `python3 /work/vn/loop/iter_03/sound_work/silence.py`
   (edit the worktree path) shows no silent lines in ch1_day or ch2 (be01 stays by design).
2. **whoosh down.** `ffmpeg -i whoosh.ogg -af volume=-6dB` → -17.3 ±1 LUFS, ≤ -6 dBTP, same length (0.8 s).
   Check: ebur128 on the new file.
3. **Chase opens on drums; Music Room level.** ch2c.rpy after `$ fight_start()` (:59): `$ stem("perc", 0.6, 0.3)`
   (keep perc 0.9 at :117 as the swell). lostfound.rpy mr_fight: `stem(ch, 0.85, 0.5)`.
   Check: no say-line between ch2c.rpy:59 and :75 with all stems at 0; Music Room mix (0.85 x3) -16.3 ±1 LUFS,
   ≤ -1.5 dBTP (`ffmpeg ... amix=inputs=3:normalize=0` with volume=0.85 on each).
4. **The bite gets its own music (if time; else the fallback).** New cue `game/audio/music/ione_fresh.ogg` through the
   M1 route (music_src/render_m1.py, sfizz, VSCO2 CE cello + harmonics; tide figure D–C–A–G–F–D reharmonised),
   60-90 s loop, -16 ±1 LUFS, ≤ -1 dBTP, clean seam; ch2b.rpy:136 `play music "audio/music/ione_fresh.ogg" fadein 3.0
   volume 0.6` (booth_night out), the existing `stop music fadeout 4.0` at :219 ends it; CREDITS line; post it once
   in thread 38063 for Parvez + `board.py add haenemn review <msg> "..."`. **Fallback** (no new cue):
   ch2b.rpy:136 `stop music fadeout 3.0` + `play echo "audio/music/echo_layer.ogg" fadein 3.0 volume 0.4`,
   `stop echo fadeout 3.0` at :219, so the bite is not under the booth loop.
Acceptance: tools/check.sh ALL OK (hits 0 unsounded, credits index 0 missing); checks 1-3 pass; item 4 or its
fallback in dev.md.
(LEAD note: line numbers are those of commit 40bb7b3; Packages 1, 2 and 4 edit the same files, so do this
package's edits by the quoted statements, not by line number.)

---

## Package 4 (MAIN) — The picture tells the same story; one of each person on screen  [MUST 2, wiring half]
Files: `game/script/prologue.rpy`, `ch1c.rpy`, `ch2a.rpy`, `ch2b.rpy`, `ch2c.rpy`, `ch3*.rpy` (show / hide /
scene lines only, plus the text fixes named in Package 2), `game/systems/kit3.rpy`, `game/systems/core.rpy`,
`tools/check.sh`.
1. **Never the same person twice.** A check in the autoplay harness (core.rpy): at every say-line, for each pair
   (`ione`,`bione`), (`tamsin`,`btamsin`), (`crane`,`bcrane`), (`ruth`,`bruth`), (`wren`,`bwren`), (`pell`,`bpell`),
   fail when both tags are showing with alpha > 0.35. check.sh prints "doubles: 0". Fix the scripts until it does:
   known places are SP1 (prologue, Crane in the punt + bust), ch2c.rpy:162-167 (`crane at on_bridge` +
   `bcrane smile`) and the BE06 lead-in. Rule: when a bust speaks, the far figure of that person is hidden, or
   stays as a silhouette at alpha <= 0.35 (`transform far_dim`).
2. **Cabin.** ch2a.rpy:72 scene → `bg barge_cabin` (SIDE A) for the lines set under the deck; back to the
   harbour when they come up.
3. **The bite in the booth.** ch2b.rpy:136-200: `scene bg booth` → `inserts/ione_kneel.jpg` at "kneels" (or
   `bione` with a new `transform bust_low` that puts the head top at y >= 250) → `inserts/bite.jpg` on the bite
   line (hold >= 2.0 s before the next say) → `bione after` (`bust/ione_after.png`) for the tune passage.
4. **SP3 and the chase.** kit3.rpy: `chase_arcade` = `images/fx/chase_piers.png`, `ferry_bow` =
   `images/fx/ferry_bow.png`, the bridge peak = `bg old_bridge` + `images/fx/bridge_parapet.png` with Crane
   (`sprites/crane_bridge.png`) standing on it; `arch_wipe` only passes (0.35 s), it never rests on screen: the
   black band at the top of the peak frame is gone. 0 `Solid(` used as scenery in kit3.rpy's chase block
   (grep). Fallbacks via `dh_img` if a file is missing.
5. **Busts and choices.** SIDE A rebuilds every bust with a bottom fade; MAIN checks all 8 Night 2 menus + the new
   ones: no hard horizontal cut visible while the text box is hidden; no far mannequin behind a button band (hide
   it or move it to x <= 0.20 for the menu).
6. **Faces move.** Use the new expressions: >= 12 expression changes inside scenes across Nights 2-3 (count of
   `show b<name> <expr>` lines that change an already-showing bust; list the count in dev.md).
7. **SP2 peak.** Hold each of the two close inserts >= 1.2 s at the peak (no figure redraw this round).
8. **NVL over pictures** (SHOULD 4): in Nights 2-3 no NVL run of >= 3 lines over a plain wide background; put an
   existing or new insert under it. Count in dev.md.
9. Forecast: wire SIDE A's redraw if delivered (same file names).
Acceptance: check.sh "doubles: 0"; native fixed views `dialogue2`, `bite`, `timed`, `sp1`, `sp3` re-shot
(`tools/qa_native.sh iter_04/shots/dev`), opened by the builder and matching the numbers in
`iter_04/visual/README.md`; a 5-frame strip of the bite sequence and of SP3 in `iter_04/shots/dev/`.

---

## Package 5 (SIDE A) — Scenery for the peaks, rooms for Night 3, more faces  [MUST 2, art half; SHOULD 3]
Files (SIDE A only): `tools/art/*` (not `make_ui.py`), `game/images/bust/*`, `game/images/inserts/*`,
`game/images/bg/*` (new files only), `game/images/fx/*` (new files + the forecast files), `game/images/sprites/crane*.png`
and new sprite files, `art_src/CREDITS_art4.md`, `art_src/sheet4_*.jpg`. No `.rpy`, no CREDITS.md.
Look: the current paper-cut kit (curves, drawn eyes, warm rim / cool rim). No new look direction until Parvez
answers msg 38708; do not start a cast-wide redraw of the far figures.
Do them in this order; stop where the time box ends and say in `side_a.md` what is left:
1. **Busts, bottom fade** (all 10 existing + the new ones): the lowest 100 source px fade linearly to alpha 0, so no
   hard cut shows on choice screens. Same canvas 800x900, same file names.
2. **Chase and bridge scenery** (transparent PNG, own drawing, night palette #04070a-#1b2a33, one lamp colour
   #d9b26a):
   `fx/chase_piers.png` 2560x720: 3 different stone piers (width 110-150 px, coursed stone lines, a waterline
   stain, an arch springer leaving each pier to both sides at y=0-140), seamless when tiled at x=0/2560;
   `fx/ferry_bow.png` 1280x200: a pointed bow seen from the tiller (rail, a lamp on a post with glow, a bell, wet
   deck planks converging), no rectangle silhouettes;
   `fx/bridge_parapet.png` 1280x720: a stone parapet band at y=300-330 across the frame with one arch below it
   whose curve is unbroken for >= 700 px, sky above left transparent;
   `sprites/crane_bridge.png`: Crane standing, top hat (the bust's design), coat, cane or punch in hand, sprite
   height like `crane.png`; and the hat on `sprites/crane.png`, `crane_offer.png`, `crane_tip.png` redrawn to the
   same top hat (one Crane design everywhere).
3. **Rooms** (each `<name>.jpg` 1280x720 + `<name>_wide.jpg` like the existing wide files; a pre-1910 work whose
   holding institution states CC0 / open access in its own record, re-read from the API today, graded with
   `bg_grade.sh`; or own drawing; 0 objects later than 1910):
   `barge_cabin` (a ship's cabin or a low lamp-lit room: low ceiling, bunk or table, one lamp; mean luminance
   25-50), `bell_stair` (a stone stair, bell tower or belfry interior, dusk; 18-60), `exchange_hall` (a ballroom,
   exchange or great hall interior with chandeliers or tall windows, the warm exception of the game: 40-90).
4. **Night 3 and bite inserts** (1280x720 JPG q88, <= 300 KB, subject >= 40 % of frame height):
   `ione_kneel.jpg` (Ione low in the booth, eyes level with a wrist on the counter), `map_pins.jpg` (a harbour
   chart, 4 pins in a line ending at a pier marked 9), `rsvp_card.jpg` (violet-edged card, a pen, the words
   "RSVP, signature in ink, please" legible), `bell_falling.jpg` (a bell seen from below, mid-fall, motion lines),
   `white_strand.jpg` (dark hair, one white strand, an ear), `guest_book.jpg` (an open ledger, a column of
   signatures, a wet pen), `gala_gloves.jpg` (a gloved hand offered, chandelier bokeh behind).
   Overlays `fx/ledger_line_1.png` … `ledger_line_4.png` (1280x720 transparent, one hand-ruled glowing line each,
   #7fe0a0 core 3 px + 14 px glow, each line 600-900 px long at a different height and slight angle, a small
   figure or sum written along it).
5. **More faces** (bust kit, 800x900): `pell.png`, `pell_stern.png` (black greatcoat, brass buttons and chain,
   grey moustache, PLAN §5), `hester.png`, `hester_smile.png` (Master of the Rolls: violet accent, high collar,
   pince-nez or a pen behind the ear; smile never reaches the eyes); new expressions `ione_soft.png`,
   `ione_after.png` (colour back in the face, lips darker), `tamsin_tired.png`, `tamsin_reckon.png` (irises lit
   #7fe0a0), `crane_cold.png`, `wren_sad.png`.
6. **Forecast redraw** (carried from round 2, same file names and sizes): the body lies ON the boards (lowest
   point within 6 px of the board line), the lance has shaft and barb inside the frame, Bollard Nine is a squat
   post with a cross-pin and a painted 9.
Checks SIDE A runs itself: `tools/art/bust_check.py` (head >= 300 px, >= 5 face marks, pairwise IoU of the 6
neutral busts < 0.80, bottom row alpha = 0); `identify` sizes; pier strip seam: columns 0 and 2559 differ by
< 4/255 mean; mean luminance of each background in range; no file > 1 MB. SIDE A opens its contact sheets
(`art_src/sheet4_busts.jpg`, `sheet4_scenery.jpg`, `sheet4_rooms.jpg`, `sheet4_inserts.jpg`) with view_image before
saying READY and redraws anything that reads as a rectangle or a mannequin.
`art_src/CREDITS_art4.md`: one line for the own-drawn groups and one table row per sourced background (title,
artist, year, institution, record URL, licence as stated there, "modern objects: 0").
Acceptance: items 1-4 complete = READY (first line of `iter_04/side_a.md`: READY / NOT READY, then files delivered
and missing); bust_check output pasted; licence fields that answer today; lint only; branch `side/04a` pushed.

---

## What the judges will look at in round 4
- LEAD 04: Night 3 read in full (3 strongest / 3 weakest with file:line), the funnel answer for fairness against
  clues 9-11, the five re-shot views against `iter_04/visual/README.md`, "doubles: 0", `rig.txt`, `smoke.txt`,
  >= 2 dev.md proofs re-opened (the retry test and the timed default will be two of them).
- QA 04: `iter_04/qa_brief.md`.
- SOUND 04: sound.md "For SOUND 04" (Night 3 hits and silences, the gala bed, the Bell Stair's bell tones and the
  2 s silence).
