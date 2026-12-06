# THE DROWNED HOUR — round 5 spec (LEAD 04, 7 Dec 2026)

Round 4 scored **35/50 (-1)**: `loop/iter_04/eval.md`. Night 3 is good and the round-3 MUSTs are closed; the point
was lost on a fault the earlier judges missed: the list of drownings that the whole first mystery stands on is told
three different ways. Round 5 fixes that first, then starts Route A, then removes the last placeholder peaks.

Requester: Parvez (@haenemn). No directive file; his look pick (1-4) and scope A/B (msg 38708) are still open and
are NOT re-asked. Until he picks: **look 1 (paper-cut) stays, nobody is redrawn cast-wide**, new art is drawn in the
current kit. Route A Night 4 is written now because both scope answers need it next. If a `loop/iter_05/haenemn_*.md`
file or a message from him in thread 38063 appears, it beats this spec (STANDARD rule 3.3).

Hard rules, unchanged: spend S$0; art only CC0 / CC-BY / OFL / own drawing (no paid, no AI art without William's OK);
reference frames (`refs/`, `loop/iter_*/ref/`) never in the repo or the build; nothing posted in #General; one
music post for Parvez per new cue, nothing else posted by builders; banned-term grep stays clean.

Read first, MAIN: `loop/iter_04/qa.md`. At LEAD time it was a preliminary file (02:31). If a final version is there,
its S1/S2 items go to the top of Package 3; say in dev.md which ones you took.

Order for MAIN if time runs short: Package 1, then 2, then 3 (wiring), then 4. A package that is not finished is
listed in dev.md under "Not done" with the reason; no claim without its proof (STANDARD §13.1).

File ownership (no overlap): SIDE A owns `tools/art/*` except `tools/art/make_ui.py`, and `game/images/**`,
`art_src/**`. MAIN owns everything else: all `.rpy` files, `SPEC.md`, `CREDITS.md`, `tools/*.sh`, `tools/*.py`,
`tools/webqa/*`, `game/audio/**`, `music_src/**`, `game/gui/**`. MAIN does not regenerate or edit images under
`game/images/`; SIDE A does not edit `.rpy` files or CREDITS.md. MAIN merges `side/05a` before its final check and
pastes `art_src/CREDITS_art5.md` into CREDITS.md (+ file index). File names below are fixed so MAIN can write
`image` / `show` lines before the art lands; if a file is missing at merge, MAIN falls back to the current picture
and lists it in dev.md.

---

## Package 1 (MAIN) — One drowning ledger, told the same way everywhere  [MUST 1]  (~35 min, first)
Files: `SPEC.md`, `game/script/ch1a.rpy`, `ch1b.rpy`, `ch1d.rpy`, `ch2a.rpy`, `ch3a.rpy`, `ch3c.rpy`,
`game/script/skits.rpy` (only if a skit names a drowning), new `tools/ledgercheck.py`, `tools/check.sh` (one step).

**Canon (plot v6 says "Ch2: third drowning"; Nights 2-3 already follow this; Night 1 morning is the outlier).**
Paste this table into SPEC.md under a new heading "The drowning ledger (canon)":

| # | Who | Went in | Found | Night | Yards from the Pier Nine booth |
|---|---|---|---|---|---|
| 1 | Tobias Wend, 20, bonded courier, Marrow & Sons | Lampwick Bridge, 02:58 | Lampwick landing | 7 nights before Night 1 | 200 |
| 2 | Albert, 44, lighterman, liked eels | off the Stockade, about 03:00 | Stockade steps | the Tuesday before Night 1 | 160 |
| 3 | Joss, lighterman, tall soft hat | off Pier Nine, 02:02 | foot of Cooper's Stair, standing upright | Night 1 (found 09:00 on Night 2's morning) | 120 |
| 4 | Peter, 52, sailmaker, widower, two girls | Tallow stair, 03:40 | Tallow stair | Night 2 (read on Night 3's morning) | 80 |

Order of stairs going down the Cut toward the pier: Lampwick, Stockade, Cooper's, Tallow, Pier Nine. Spacing 40 yards.
Counts by morning: Night 1 = 2 dead, Night 2 = 3, Night 3 = 4. No drowning is found on Night 4's morning (Package 2).

Rewrite to the table (keep the voice, change the facts):
1. ch1a.rpy:73: headline → `SECOND DROWNING IN SIX NIGHTS` / "Body of a lighterman recovered from the Stockade steps."
   ch1a.rpy:75-76: two pencil crosses, the Lampwick landing and the Stockade steps (no Rook's Stair, no Tallow, no
   Cooper's). ch1a.rpy:86 Abena: "Nobody slips on the Stockade steps. They've got a rail."
2. ch1b.rpy:55-72 (Linus): two names on his list, Tobias Wend and Albert. "All of them just before three" → "Both
   just before three". ch1b.rpy:62: "The Stockade steps are a hundred and sixty yards from this window." The chain
   and the warden (:72) go on the Stockade steps. **Keep the rope-walk girl** (the pencilled question mark is the best
   thing in the scene) as an older case that is NOT on his list: she drowned last winter, nobody claimed her, he
   still goes and stands in the cold room at Tallow; he says in one line that she is not one of these. The
   lamplighter, 31, is cut.
3. ch1d.rpy:87 (Ruth): already canon; check the weekday only.
4. ch2a.rpy:42-52 and :99-100: already canon (third, Cooper's, 200/160/120). Leave.
5. ch3a.rpy:43-74: already canon. ch3c.rpy:147: "three hundred yards away" → "a hundred and twenty yards away".
6. Anything else `tools/ledgercheck.py` finds.

`tools/ledgercheck.py <game dir>`: fails (exit 1) on any of: `FOURTH DROWNING`, `Rook's Stair`, `lamplighter recovered`,
`three hundred yards`; on a Gazette headline whose ordinal does not match its night (ch1 second, ch2 third, ch3
fourth); on a yard figure next to a stair name that differs from the table. Prints `ledger OK (N lines checked)`.
Add it to check.sh after the clue step (also in `quick`).

Also in this package (2 lines each, same files):
- ch3c.rpy:277 `label ch3_holder`: add `scene bg booth at bgc` + the booth amb before the first line ("We go back
  into the booth"); busts as now. Retry into this label must still log RETRY OK.
- ch3a.rpy:98: Tamsin sees the line but does not say the word: cut "It's a funnel" (she says what she sees: the
  rule touches the nine). The word "funnel" is first spoken by Hester at ch3b.rpy:298-311. Sorin's ch3a.rpy:74 may
  keep "walking the drownings toward the place where I sit".

Acceptance: `python3 tools/ledgercheck.py game` → `ledger OK`, >= 12 lines checked; `grep -rn "funnel" game/script/ch3a.rpy`
= 0 spoken lines before ch3b; `tools/check.sh` ALL OK with the ledger step; clue grep 1-19 still passes; word count of
ch1a + ch1b within +-150 words of now (a rewrite, not a cut).

---

## Package 2 (MAIN) — Route A "Undertow", Night 4: "Low Water"  [MUST 2]
Files: new `game/script/ch4a.rpy`, `ch4b.rpy`, `ch4c.rpy`; `game/script/ch3c.rpy` (the end of Night 3 only:
lines ~335-366); `game/script/skits.rpy` (+2); `game/systems/lostfound.rpy` (BE12, BE14 rows; Almanac page 4 text
lives where pages 1-3 live, `kit3.rpy`); `game/systems/core.rpy` (AUTOPATHS, new defaults, QA marks);
`tools/check.sh` (paths, expected endings); `SPEC.md` (content, choices, variables); `game/options.rpy`
(`config.version = "0.4"`).

Target: **>= 9,000 new words** (aim 10,000), similes <= 4.0 per 1,000 words per file, "the way a" <= 3 in all of
ch4, >= 7 menus, set piece 6, 2 bad ends with skits, Almanac page 4, 2 new clues planted twice each.
Canon to obey: PLAN §3 world rules and `plot_iterations.md` Iteration 6 (lines 183-300). The facts below are fixed;
the wording is yours. Nothing in Night 4 reveals the contract, who hired Ione, or whose debt it is (L2-L4 stay
closed; Route A ends on the blotted contract on Night 7).

**Join.** The padlock card at 03:00 stays. After it the Undertow crossing goes on into `label ch4_start` instead of
the "Thank you for playing" card. The milestone card moves to the end of Night 4: "END OF NIGHT FOUR / Next: Night
Five" + "Thank you for playing." `persistent.endings` gets `M4`, not counted as an ending (as M1-M3).

**New variables** (`default`, in core.rpy): `worn = 0` (echoes Ione has worn in front of him, 0-3),
`knows_wet = False`. `hunger` (Ione's, 0-5, exists): at `ch4_start` set `hunger = max(hunger, 3)`.
One economy, three ways to die: a **wearing** = `worn += 1`, `hunger -= 1`; a **bite** = `hunger -= 2`,
`drowned += 1` (a bite takes an hour of his memory, same currency as a step-in: BE08 still fires at
`drowned >= 5`); **neither** = `hunger += 1`. BE12 at a refusal with `hunger >= 5`; BE14 at `worn >= 3`.

**ch4a.rpy, "Low Water" (day, 03:00 to dusk; >= 2,800 words; 3 menus)**
1. 03:00, the pier. Ione takes him off the boards before Crane's answer to the gala can arrive. Tamsin stays;
   one exchange between the two women that is not about him. Menu 1: tell Tamsin where you are going
   (`tamsin_bond += 1`) / don't (`ione_trust += 1`). If `ch1_choice == "tamsin"`: one line where Tamsin names that
   night ("You came and found me once").
2. Morning, the noodle barge without Tamsin; Abena (bust `babena`, SIDE A). The Gazette: **no body this morning**,
   the first clean morning in nine. Linus's column asks why (2 lines, Plex Mono as before). Abena: the tide tables
   say tonight is the lowest water of the year; the Tallow basin will drain to the mud; "the market comes up when
   the water goes down".
3. Afternoon, the lamp room of the dead lighthouse on the sea-wall (bg `lighthouse_lamp`, SIDE A), where Ione sleeps
   out the day. She is at hunger 3 or more and shows it (bust `bione hungry`). She tells him her one warm memory:
   a lamp room, a woman's hands trimming a wick, counting the ships in by their lights. **Clue 20 (first
   planting):** in the memory she has kept this lamp "thirty winters"; Ione died at twenty-two. Menu 2: ask whose
   hands they are (`ione_trust -= 1`; she shuts the memory away) / let her finish (`ione_trust += 1`).
   Gate: `ione_trust >= 3` → she adds the wick rhyme (4 short lines, your own, counting lights). Else she doesn't.
4. Dusk. She tells him what the market is and the price of going in. Menu 3 (how they get in, at the gate in
   ch4b; set here): he pays with a memory (`drowned += 1`) / she pays (`hunger += 1`) / only if `took_warm_coin`:
   he shows Pim's half-crown (free, but Crane knows where he is: sets `crane_knows = True`, read in ch4b beat 5).

**ch4b.rpy, "The Market of Last Hours" (night, 23:30 to 01:40; >= 3,800 words; 3-4 menus; SET PIECE 6)**
The drained floor of the Tallow basin at the year's lowest tide: stalls on the mud between stranded barges,
lanterns on poles, the sellers are Sodden, the goods are last hours in stoppered lamp-glasses (an echo you can
carry). Staging list (12 shots, PLAN §9 ★5; kit: `parallax3`, `ghost_offset`, `cutin`, `flash_white`, `shake_small`):
1. Wide: the basin floor, lantern rows in 3 depths (bg `market_low_water` + fg `market_lanterns`, slow push 1.00→1.08, 9 s).
2. Crowd planes crossing (sprites `echo_sellers_a`, `_b`, opposite drift 12 px/s). Sound: amb_water low + a new
   market bed if SOUND's time allows, else `amb_gala` at 0.25 with the high end rolled off; no main_theme.
3. A stall close-up (insert `lamp_glasses`): each glass has a paper tag with a time on it. NVL page, 4 lines.
4. Mother Kell at the last stall (far sprite; she does not speak). The Sodden bow as Sorin passes (clue 15, third
   time). Menu 4: bow back (`settled += 0`, sets `bowed_to_kell = True`) / look away. **Clue 20 (second
   planting):** Kell is trimming a lamp wick and humming; if he heard the rhyme in ch4a he knows it, else he only
   notes that Ione stops walking.
5. Two of Crane's Tallied (dockers, `sprites/thrall_a`, `_b`) close from both ends of the row. If `crane_knows`:
   they were waiting at the gate and the row behind is shut too (one retreat option fewer in menu 6).
6. **Wearing 1 (no menu, the rule shown):** Ione breaks a glass tagged 04:10, a fencing-master's last hour.
   `ghost_offset` double of her figure at alpha 0.4 lagging 0.1 s; cut-in on her eyes (insert `ione_eyes_1`: amber,
   one shade paler); `worn = 1`, `hunger -= 1`. She fences with the lance like a foil for 6 lines; a flash per
   hit (3), whoosh + clang by hand. One thrall down.
7. The cost said out loud, by her, in one line: every hour she wears is gone for good, and takes a little of her
   own colour with it.
8. Menu 5 (the second thrall, the row blocked): let her wear the rigger's hour to climb out (`worn += 1`,
   `hunger -= 1`, insert `ione_eyes_2`) / offer your wrist (bite: `hunger -= 2`, `drowned += 1`, reuse insert
   `bite`; `ione_trust += 1`) / tell her to do neither and run (`hunger += 1`; they get out by Sorin's boathook
   if `has_hook`, else he takes a blow: `forecast += 1`).
9. Fog on the mud; the tide turns; the bell from the sea-wall (bell_far). Timed menu 6 (6 s, default = "Stand
   still and listen", safe): find the way with a dead pilot's hour (`worn += 1`; at `worn >= 3` → **BE14**) /
   wrist again (bite; at `drowned >= 5` → BE08 as in Night 3) / stand still and listen (`hunger += 1`; Kell's
   lantern shows the way if `bowed_to_kell`, else they wade: `forecast += 1`).
10. **BE12 check** after 9: if `hunger >= 5`, menu 7 (untimed): offer your wrist now / "Not tonight" → **BE12**.
11. Up the Tallow stair with the water at their heels (camera shake_small, splash). **Clue 21 (first planting):**
    the tag from the fencing-master's glass is in his pocket; the hand on it is the hand on the gala RSVP card (he only half notices here).
12. Peak frame for QA mark `market6`: the double-image Ione mid-lunge over the lantern rows (not a bust).

**ch4c.rpy, "Undertow" (01:40 to dawn; >= 2,800 words; 2 menus)**
1. The booth, 02:00. Joss's echo comes along the boards at 02:02 as every night. Ione is still hungry if
   `hunger >= 3`. Menu 8: let her take Joss's hour (`hunger -= 2`, `worn` unchanged: it is not wearing, it is
   eating; `ione_trust -= 1`; the echo is gone for good and can never be settled) / keep it for settling
   (`ione_trust += 1` if `hunger <= 3`, else she goes out into the rain without a word).
2. 03:00, the last boat. The wet/dry rule, told by her as three spoken lines, not a paragraph: the wet drowned in
   the High Water and end when the account closes; the dry were made later and go on, on stored hours; Crane is
   dry, she is wet. `knows_wet = True`; **Almanac page 4 "Wet and Dry"** unlocks (5 bullet lines in the style of
   pages 1-3). Gate `ione_trust >= 5`: Sorin does the sum aloud ("then if the hour closes, you...") and she says
   "Yes." Else he does the sum alone, in narration, on the walk home.
3. Menu 9 (dawn toll, 05:40): pay her dawn hour from your own (`drowned += 1`, `ione_trust += 2`) / let her salt
   until dusk (`hunger += 1`; a white crust on her cuff, described, no picture needed).
4. **Clue 21 (second planting):** he lays the glass tag beside the gala RSVP card from Night 3: same hand, same
   flourish under the name. He does not know whose. (Route A's question, "who wrote the contract?", starts here.)
5. Hook, 05:55: Pim at the booth window with a punched ticket nobody sold him and a message: Mr Crane has called
   in Mr Faro's account. (Linus Tallied = Night 5.) End card.

**BE12 "Thirst"** (rule: starving Unclocked don't choose; feed her before five. Lore for the skit: wearing echoes
is all that kept her). `retry_label` = the menu-7 beat. **BE14 "Strangers"** (rule: wearing burns the self; three
in a night and nobody comes back. Lore for the skit: the lighthouse memory is Kell's). `retry_label` = the menu-6
beat. Skits in Wren's voice, 12-18 lines each, one line of new lore, one joke that is not about noodles. Both
restore `hunger` / `worn` / `drowned` to their values before the fatal choice (as BE08/BE10 do).
Lost & Found: rows BE12 and BE14 named; header count becomes "/ 13 in this build" on the end card.

Autoplay paths (core.rpy AUTOPATHS + check.sh): `n4s` (safe: reaches M4), `n4_bites` (two bites, M4), `be12`,
`be14`, `n4_coin` (took_warm_coin), `n4_timeout` (menu 6 runs out → "Stand still"); start stats `_N3_IONE` (trust
4, bond 3, drowned 2, hunger 3) and `_N3_LOW` (trust 1, bond 1, drowned 3, hunger 4). QA marks: `lamp4`
(lighthouse), `market1`, `market6`, `tag4`, `ending4`.

Acceptance: lint 0 errors; `tools/check.sh` ALL OK with >= 31 paths (25 + 6), RETRY OK x13, doubles 0; lint word
count >= 45,900; `grep -c "ione_trust" game/script/ch4*.rpy` >= 8 with >= 3 `if` gates; clue check extended to
20 and 21 (2 plantings each); simile rate per ch4 file <= 4.0 (dev.md gives the 3 numbers); native shots of the 5
marks in `iter_05/shots/dev/`, each opened by the builder; `market6` shows 2 figures at >= 400 px tall or an
insert, not a 250 px mannequin.

---

## Package 3 (MAIN wiring + SIDE A art) — No peak falls back to a placeholder; a phone player reaches a choice  [MUST 3]
MAIN files: `game/script/ch2c.rpy`, `ch3a.rpy`, `ch3c.rpy` (show lines only), `game/screens.rpy` (quick menu),
`game/systems/kit4.rpy`, `tools/webqa/dh_smoke.py`, `tools/check.sh`, `tools/wrapcheck.py`.
1. **Quick menu out of set-piece frames.** A store flag `dh_setpiece` (default False): when True the quick-menu
   row is hidden (it comes back on hover at y >= 700 on desktop; on touch the game-menu button stays). Set it True
   for: Bell Stair ch3a.rpy ~244-290, gala trio ch3b.rpy ~155-170, the bite ch2b.rpy inserts, SP2 and SP3 peaks, the
   market set piece, every full-frame insert. Acceptance: in QA's Bell Stair zoom 0 px of "Back History Skip" over
   the ledger art; Skip and Back still work by key (smoke step added).
2. **Bell Stair lines clear of the face and the box.** With SIDE A's redrawn `fx/ledger_line_1..4.png` (ink only
   inside x 500-1240, y 90-520) and Tamsin's bust at `bust_left`; drop or shorten the `cam_push(1.1, 9.0)` at
   ch3a.rpy:250 so no line moves below y 540. The art's line 4 reads "Paid: the next birthday" before she pays:
   show line 4 only at ch3a.rpy:285, with her line. Acceptance: shot `bell2` + a 4-frame strip, 0 lines across the
   eyes, 0 under the box.
3. **Wire the four peaks** (file names fixed, SIDE A draws them):
   - ch2c.rpy SP3 peak (~line 179, "Mr Hale! A single to the Tallow stair"): `inserts/sp3_crane_low.jpg` full frame
     for the 2 lines of his speech, then back to the bridge. The far `crane_bridge` sprite stays only in the wide.
   - ch2c.rpy timed frame (~120-135): `fx/constance_bow_ione.png` (the bow rail with Ione on it) over the arch
     for the lines that name her.
   - ch3c.rpy:143-153 the lighterman: `inserts/joss_echo.jpg` for "A man comes along the boards" to "turns his
     head"; the far sprite only before it.
   - ch3c.rpy:277: booth scene (Package 1).
4. **Crane's bust**: SIDE A re-renders `bust/crane*.png` (no band, rim like the others). MAIN: nothing but a look
   at `sp1` and `gala7`.
5. **Phone smoke passes.** Find out why 844x390 touch needs > 600 s to reach the first choice (60 lines in 600 s
   = 10 s per tap: is `dh_smoke.py` waiting a fixed time per line, is the tap landing on the textbox, is CTC
   or a `pause` eating taps?). Fix the game if a player would feel it, the tool if only the tool is slow, and say
   which in dev.md with the per-line timing before and after. Acceptance: `iter_05/smoke_phone.txt` 12/12 PASS,
   first choice reached in <= 240 s, on the SHIPPED build.
6. **Ship what is on main.** The web build must equal main's head when you finish (30e8f10 retry clock included);
   re-run rig and both smokes AFTER the last ship; `iter_05/rig.txt` 60 lines, 0 EXCEPTION, 0 OVERLAP.
7. **check.sh is safe to run beside other jobs** [SHOULD 2]: replace `pkill -f "$SDK/lib"` (line 128) and
   `pkill -f "renpy.sh $ROOT"` with a kill of the PIDs this run started; output under `/tmp/dhcheck.$$` (or
   `$DHCHECK_OUT`); add `tools/wrapcheck.py` as a step (0 ADV lines over 3 lines; fix ch2c.rpy:287 by splitting the
   line). Acceptance: two `tools/check.sh quick` runs started 2 s apart both print ALL OK; a Ren'Py process started
   by hand before check.sh is still alive after it.

---

## Package 4 (MAIN) — Sound package of SOUND 04, as written  [SHOULD 1]
(Pasted from `loop/iter_04/sound.md`; ~45 min with item 1, ~15 min without.)
Files: `music_src/render_m1.py` (new `gala_quadrille()`), new `game/audio/music/gala_quadrille.ogg`,
`game/script/ch3b.rpy` (~109, ~144, ~178), `game/script/ch3c.rpy` (~360-362), `game/script/ch2a.rpy` (~339),
`game/audio/sfx/{heartbeat,impact,splash,steps_boards,drawer}.ogg`, `CREDITS.md` (+ file index), Music Room list.
1. **gala_quadrille (PLAN §8, Exchange).** Add `def gala_quadrille()` to music_src/render_m1.py in the style of
   `noodle_barge()`: 6/8 at 112 BPM (dotted-quarter pulse), F major / D minor, 16 bars x 2 = ~51 s loop;
   accompaniment "harp" (arpeggio per bar) + "celli_pizz" bass on beats 1 and 4; tune on "vln_spic" (first 16 bars)
   then "clar" an octave down (second 16), built on the tide figure's notes turned upward in F major (F–G–A–C–D–F,
   against the title's falling D–C–A–G–F–D), so the gala is the city's theme dressed for a ball; no piano (the title
   owns the piano). `write("gala_quadrille", x, L=L)`: -16 ±1 LUFS, ≤ -1 dBTP, seams.py seam_jump ≤ p999_step.
   Wire: ch3b.rpy:109 → `play music "audio/music/gala_quadrille.ogg" fadein 3.0 volume 0.45` (entrance, under the
   crowd); ch3b.rpy:144 → replace the restart with `$ renpy.music.set_volume(0.7, 2.0, "music")` (the band "starts"
   = the music comes up, no restart); keep `stop music fadeout 1.5` at :133 only if :144 then plays the quadrille
   again with `fadein 1.0 volume 0.7` (either is fine; no main_theme in ch3b). Add it to the Music Room list and
   CREDITS ("own composition, rendered with VSCO2 CE (CC0) / VCSL (CC0)"). **Post the Music Room version once in
   thread 38063 for Parvez** (`board.py add haenemn review <msg> "gala_quadrille: keep or redo?"`); it stays
   provisional until he answers. **If item 1 does not fit**, write in dev.md that the gala still plays main_theme and
   do only the restart fix at :144 (set_volume instead of a second `play`).
2. **Effect peaks to ≤ -3.5 dBTP, same loudness.** For f in heartbeat impact splash steps_boards drawer:
   `ffmpeg -i $f.ogg -af "alimiter=limit=0.5:attack=1:release=50:level=disabled,volume=2dB" -c:a libvorbis -q:a 5 new/$f.ogg`
   Measured by SOUND on copies: heartbeat -18.4 LUFS / -3.9 dBTP (was -17.3 / -0.4), impact -16.1 / -3.7
   (-17.2 / -0.8), splash -17.1 / -3.3 (-17.2 / -0.5), steps_boards -18.6 / -3.5 (-17.9 / -0.6), drawer -14.0 / -3.8
   (-14.7 / -0.8); same lengths. Check: ebur128 on each, every file within ±1.5 LU of the old and ≤ -3.0 dBTP;
   `ffmpeg … -af ebur128=peak=true` on every sfx/*.ogg shows none above -1.0 dBTP.
3. **Small ones.** ch3c.rpy:360-362: drop `stop music fadeout 3.0` at :360 and turn the :362 `play music main_theme`
   into `$ renpy.music.set_volume(0.6, 2.0, "music")` (no restart under the end card; keep it on the music
   channel so retry/skip still behave). ch2a.rpy after :339 (`stop echo fadeout 4.0`):
   `play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35` (the text says rain; ch2_shift then replaces
   the amb). ch3b.rpy:178: clock bell `volume 0.7`.
Acceptance: tools/check.sh ALL OK (staged hits 0 unsounded, credits index 0 missing, RETRY OK x11, now x13); checks
1-2 pass; `python3 /work/vn/loop/iter_04/sound_work/walk.py <worktree>/game` shows ch2_baker_settled 0 and only be01
left; `grep -c 'play music "audio/music/main_theme' game/script/ch3b.rpy` = 0 if item 1 landed.
LEAD notes (not SOUND's text): line numbers in ch3c move after Packages 1-2, so find the lines by content. Night 4
plays no main_theme either: lighthouse = `booth_night` at 0.4 or silence + wind; market = see Package 2 shot 2;
the duel = the three `pier_fight` stems. If the quadrille lands, the ending of Night 3 at the split keeps main_theme
(that is where the theme belongs). SOUND's note for its own round 5: `dh_retry_check` should also compare relative
volume.

---

## Package 5 (SIDE A) — Peaks, the market, two more faces  [MUST 3 art half; SHOULD 3]
Files (SIDE A only): `tools/art/*` (not `make_ui.py`), `game/images/**`, `art_src/**` (+ `art_src/CREDITS_art5.md`).
Branch `side/05a`. Current paper-cut kit, same palette and rim (#e8b45a, 4-6 px) as the round-4 busts; no new look.
Visual briefs with the current shots marked up: `loop/iter_05/visual/` (read `README.md` there first).
Order (stop where time ends, report in side_a.md):
1. `inserts/map_pins.jpg` redrawn to the canon: stairs labelled in small caps along the Cut (LAMPWICK, STOCKADE,
   COOPER'S, TALLOW), 4 pins **equally spaced** (centre to centre d, any d between 150 and 190 px), the ringed 9 at
   **2 d (±10 %)** past the last pin on the same straight line; all 4 pins and the 9 inside y 60-520 (above the
   text box) and x 80-1200. Same file name.
2. `bust/crane.png`, `crane_cold.png`, `crane_smile.png`: no dark band anywhere on the face (the grey skin is one
   flat tone + the same shading steps as Pell's), rim on the lit side like the other busts. Check: mean luminance of
   the rows through the eyes within ±8 % of the rows through the mouth.
3. `fx/ledger_line_1..4.png`: all ink inside x 500-1240, y 90-520; line 4's text unchanged. Same names.
4. `inserts/sp3_crane_low.jpg` 1280x720: seen from the boat, low angle: boots on the coping at y ~520, the coat
   rising, **the whole top hat inside the frame** (crown top at y >= 40), the bridge lamp behind his shoulder, rain;
   the figure >= 560 px tall. `inserts/joss_echo.jpg`: the lighterman close, from the booth: tall soft hat, jacket
   collar, head turned toward us, see-through at the edges (he is an echo: 2 px sea-green edge light #7fe0a0 at
   alpha 0.5), figure >= 520 px tall. `fx/constance_bow_ione.png` 1280x720 transparent: the bow rail of the
   ferry low in frame (y 470-720) with Ione's figure holding it, soot on her face, >= 300 px tall.
5. Night 4 rooms and props: `bg/lighthouse_lamp.jpg` (+ `_wide`): a lamp room with the lens dark, one window to
   the sea (a CC0 / public-domain painting or print graded like the others, or own drawing; mean luminance 30-45);
   `bg/market_low_water.jpg` (+ `_wide`): a drained harbour basin at night with stranded hulls (CC0 print or own),
   mean 25-40; `fg/market_lanterns.png` 1920x720 transparent: 3 rows of lanterns on poles for parallax;
   `sprites/echo_sellers_a.png`, `_b.png`: crowd strips of 6-8 stall-keepers each, no two the same silhouette, at
   two scales; `sprites/thrall_a.png`, `thrall_b.png`: two dockers, 620 px tall, eyes shut, one hand out;
   `inserts/lamp_glasses.jpg`: a row of stoppered lamp-glasses on a plank, each with a paper tag and a time
   (04:10, 02:58, 23:15, 01:01), one faintly lit; `inserts/ione_eyes_1.jpg`, `ione_eyes_2.jpg`: her eyes close,
   amber #d98a3a one shade paler each (#cfa06a, #c4b49a).
6. Faces [SHOULD 3]: `bust/abena.png`, `abena_worried.png` (orange apron, headwrap, flour or steam on the hands),
   `bust/linus.png`, `linus_keen.png` (brown coat, pencil behind the ear, notebook at the chest). 800x900, bottom
   fade as the others.
7. If time is left: `gala1` front row: 3 of the 6 front shapes replaced by pairs turned toward each other, uneven
   spacing (so the room reads as dancing); skit props (a ticket on the counter that changes).
Checks SIDE A runs itself: `tools/art/bust_check.py` on the new busts; the chart check (pin spacing printed);
every new picture opened in a contact sheet at 1280x720 next to `shots/eval/gala7.png` for a style match; no file
> 1 MB; every third-party source re-queried for its licence today and listed in `art_src/CREDITS_art5.md`.

---

## SHOULD list (from eval.md), where it lives
1. SOUND 04 package → Package 4. 2. check.sh safe to run in parallel + wrapcheck → Package 3 item 7.
3. Abena and Linus busts → Package 5 item 6 (MAIN: `babena` on her lines in ch3a and ch4a, `blinus` in ch3b:16).
4. Hester reveals → Package 1; simile rate <= 4.0 in ch1c.rpy and ch2c.rpy (cut or turn 6-8 similes per file into
   plain statement; dev.md gives before/after).
5. `config.version` 0.4; Almanac count on the Lost & Found header ("Almanac pages: n / 7"); locked rows colour
   >= 4.5:1 on the panel (now 3.3:1; e.g. #7d8a89); the route ticket at the split at y >= 400.

## What the builders hand back
`iter_05/dev.md` (first line `READY` or `NOT READY`, the shipped commit, check.sh result, the proofs: each claim →
log line or shot), `iter_05/side_a.md`, `iter_05/rig.txt`, `iter_05/smoke.txt`, `iter_05/smoke_phone.txt`,
`iter_05/shots/dev/` with a contact sheet the builder has opened, and the list "Not done".
