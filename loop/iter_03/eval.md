SCORE: 36/50 (delta +4) — a second night with a real bite, 3 new bad ends, an Almanac and faces at dialogue distance; phones open every menu; but the action peaks still show round-2 mannequins (Crane twice in one frame), the picture contradicts the text in 4 Night 2 scenes, and "Try again" does not bring the sound back.

# THE DROWNED HOUR — round 3 evaluation (LEAD 03, second restart, 6 Dec 2026 21:16)

Judged: pushed commit **1bb84b4** (game code identical to shipped **40bb7b3**; later commits touch only
`tools/webqa/dh_menus.py` and `loop/`), web build on gh-pages from 40bb7b3, in a clean worktree `/work/vn-wt/lead03`.
This run replaces LEAD 03 jobs b236 / 2e22 (dropped 19:22 on the usage limit) and the watchdog restart 0fbd (died
without output). Their partial work is reused, not redone:
`iter_03/check_lead.log` (their check.sh on the clean worktree, 18:27-18:57: **ALL OK, exit 0**),
`iter_03/shots/eval/` (18 native 1280x720 views, all QA_READY), `shots/web_menus_sheet.jpg`, `measure_rows.py`,
`ref_sheets.py` and the six round-4 briefs in `iter_04/visual/`. New from this run: the 12 side-by-side sheets
(`iter_03/ref/*.jpg`, local only), a full read of the three Night 2 script files (934 lines) and the BE06 skit,
the licence records re-queried at the museum API, two proofs re-opened, `ref_compare.md`, this file, the round-4 spec.
Folded in: `qa.md` (QA 03), `sound.md` (SOUND 03 = 40/50), `dev.md`, `side_a.md`.

**Hard fails: none.** Tests ALL OK on two clean worktrees (LEAD's 18:27-18:57 and QA's 19:22-19:51): lint
1,312 blocks / 25,984 words; banned terms ok; clues 1-17 + 19; 15/15 autoplay paths; staged hits 52, unsounded 0;
credits index 215 assets, 0 missing; 3 title-menu screens; 8 phone-layout screens with no stems after the Music Room;
0 exceptions. The game starts on native and web. Every asset has a CREDITS line (CC0 / CC-BY / OFL / own) and the
index is enforced by check.sh. No reference names or art (check + my read). Largest file 1.63 MB (`main_theme.ogg`),
game/ = 30 MB in 257 files. `plateau.py drowned-hour` → **PLATEAU no** (last scores 28, 32).

## Rubric (0-5 each)
1. **Prose 4** (=). Night 2 holds the level of Night 1 over 9,519 new words and is tighter on the old tic: similes
   3.7 per 1,000 in Night 2 (35) against 4.7 in Night 1 (78) (`like` / `as if` / `as though`, my grep). The bite
   scene and the baker's minute are the best pages in the game so far. Not a 5: a new tic took the old one's place
   ("the way a ..." 11 times in Night 2, "the way" 35 times), two lines carry a wrong clock (ch2b.rpy:171, :205) and
   Ione's rules arrive as one paragraph of summary (ch2b.rpy:98-102).
2. **Mystery & fair play 4** (=). Clues 1-17 + 19 still planted and checked; Night 2 adds the Almanac (pages 1-2),
   Crane's offer and the punch as an invitation ("you may come aboard", ch2c.rpy:47), and the first rule that costs
   the reader something he saw given (Abena's ferry tune, ch2b.rpy:193-200). L1 (the funnel) is set up and not yet
   answered; that is Night 3. Against: "ten-forty" at 00:51 (see Prose weakest 1) is exactly the kind of clock slip a
   fair-play reader notices.
3. **Set-piece staging 3** (=). Gained: SP3 exists (camera tilt, timed choice with a countdown, drums), SP2's ghost
   Crane is gone, close cuts exist as 15 inserts, 52 staged hits all sounded. Lost again at the peaks: SP3's peak
   frame is a round-2 Crane mannequin floating over an etching nobody can read as a bridge, with a flat black band
   across the top; the chase pillars are plain rectangles 84 px wide; SP1 and the SP3/BE06 punch frames show Crane
   **twice** (far figure + bust, different hats); SP2's peak is still the round-2 mannequins. A reader sees the
   seams exactly where the game asks for awe.
4. **Characters 4** (=). On the page: Ione in the bite scene ("They *count* me."), Tamsin's reckoning talk and
   Crane's manners are each distinct in one line. On screen five of them now have a face at bust size, but one
   expression per scene (bust shows: Ione 16, Wren 14, Tamsin 7, Crane 4, Ruth 1; second expressions used rarely).
   Not a 5 until faces change with the line and Pell, Hester and the tidewarden exist as figures.
5. **Bad ends & Lost & Found 4** (+1). 7 bad ends, each with a rule and a Wren skit that is funny and teaches
   (BE06: the punch as consent). Wren is finally visible in the skits. The list opens everywhere, with an honest
   count (4 / 28 endings, 4 / 21 tickets in my shot) and the "Night 2 finished, not an ending" line. BE07 is gated
   by a stat (`tamsin_bond >= 3`, ch2a.rpy:120): the first bad end the player earns over two nights. Against (QA
   S2): "Try again from the last choice" restores clock and picture but not music, ambience, echo or stems, after
   every bad end.
6. **Music & sound 3** (=). SOUND 03 = 40/50 (+5): rain bed at level on its own channel, strings up, 0 silent
   staged hits, 0 loop clicks. Open: no room tone in the two day scenes, whoosh 6 dB hot, the chase opens with all
   stems at 0 for 16 lines, the bite plays under the booth loop, no new cue for Night 2. Cues stay provisional
   until Parvez says keep/redo (asks open on the waiting board, not repeated here); the score does not move to 4
   before that verdict.
7. **Visual presentation 3** (+1). Dialogue views earn it: a drawn face at bust size over period paintings, a
   150 px text box with a fade, inserts under the big beats, a finished title ("a Pier Nine story"). Held at 3 by
   the action views, which are still a 2: mannequins at SP2/SP3, rectangle scenery in the chase, the old forecast
   composite (body floating above the boards, the bollard reading as a top hat). And by four scenes where the
   picture says something else than the text (list under Prose weakest 3). Busts end in a hard horizontal cut at
   y=572 with the background visible below them on every choice screen (my `dialogue.png`, QA w02).
8. **UI/systems 3** (+1). The round-2 S1 is closed: 13 menu screens open on touch 844x390 without a crash (QA; the
   release check 8/8), stems stop when leaving the Music Room, Almanac page works. Against: phone list / slot /
   Almanac text is about 7 px ink and grey (QA); desktop game-menu nav now runs into the 48 px title since the
   Almanac entry was added (QA w20); History speaker names are dark brown on black (about 1.2:1); the clock still
   covers the board's "PIER NINE" header (open for 3 rounds); Credits says "M1" while About says 0.3.
9. **Tech 4** (+1). check.sh grew real teeth this round: 15 paths, sound-hit resolution (52/52), a per-file
   credits index, phone-layout menu screens, the stems check; green on two clean worktrees; web build live and
   menu-checked. Against: the timed choice does not do what dev.md says (see proofs), nothing in the checks tests
   audio state after a retry, and Night 1 past the prologue has now gone three rounds without a web play-through.
10. **Originality 4** (=). Own world, rules and names; hours instead of blood as the currency, with the bite
    costing a memory rather than a pint. The Wren teaching corner is the one structural homage and is its own
    character. No names, terms or art from the reference (check + read).

Total 4+4+3+4+4+3+3+3+4+4 = **36** (round 1: 28, round 2: 32).

## Proofs re-opened (STANDARD §13.1)
1. dev.md "phone menus open" → `shots/web_menus_sheet.jpg` + QA m02 / m16: **holds** (lists render, no exception).
2. dev.md "Wren visible in skits" → dev `contact_sheet.jpg` + my `shots/eval/skit.png`: **holds**.
3. dev.md "timed choice, default = hold straight" → **false in code**: `dh_timed_default = 0` (ch2c.rpy:123, read in
   kit3.rpy:139-143 and screens.rpy:217) and index 0 is "Throw the tiller over", the option that also gives
   `ione_trust +1`. Running the clock out is rewarded, and nothing on screen says what happens at zero. QA 03 found
   the same from the player's side. Carried into round 4, Package 1.

## Benchmark check (ours vs target, PLAN §7)
- Words 25,984 (lint) of ~240,000 full target (10.8 %); Nights 2 of 7+; Night 2 = 9,519 words vs the 7,000 asked.
- Routes 0 of 3; main endings 0 of 6; bad ends 7 of 21 (all with skits); set pieces 3 of 12; menus 15 + 1 timed.
- Stat gates that read earlier nights: 3 (`tamsin_bond >= 3`, `ione_trust >= 1` twice, plus the `ch1_choice` echo).
- Cast with a face: 5 of 15 (10 busts, 2 expressions each). Not drawn at all: tidewarden, Calloway, Dace, Mother Kell;
  Pell, Linus, Hester only as round-2 sprites or not at all.
- Music 10 files (7 cues + 3 stems) of ~40 cues, 0 new this round; SFX 18; Almanac pages 2 of 7; backgrounds 14;
  inserts 15.
- Reading: round 3 closed "one night" and "no faces". What separates this from the benchmark now is (a) the peaks:
  the reference's action frames are its best pictures, ours are our worst; (b) picture and text agreeing line by
  line; (c) still no ending of any kind after 26k words. Round 4 takes (a) and (b) and writes Night 3 to the
  split; whether rounds 5-6 widen or close one ending is Parvez's call (asked once, with the look sheet).

## Check of Parvez's asks (msg 38310: more complex, refine, comparable to the benchmark)
- "More complex": STARTED. Night 2 has 8 menus, a timed choice, 3 stat gates reading Night 1, the Almanac as a
  second system, and a bad end you earn by neglecting Tamsin for two nights. Still thin: `drowned`, `hunger` and
  `forecast` gate nothing yet (BE08 Waterlogged and BE10 Terminal Hunger are due with Night 3).
- "Comparable to the benchmark": text yes for its length; dialogue picture 3, action picture 2; length 10.8 %.
- "Still bites and blood": YES now. The bite is on the page (ch2b.rpy:136-200), has its own insert and costs
  something specific. The picture under it is wrong (a standing bust on the pier while the text kneels in the
  booth): MUST 2.
- Free art only: YES, S$0. Re-queried today at the Cleveland Museum of Art API: 1942.762 (1858), 1954.902 (1855)
  and 1920.1307 (1886) all `share_license_status = CC0`. Busts and inserts are own procedural work
  (`tools/art/make_bust.py`, `make_inserts.py`); CREDITS states no paid and no AI art.
- Music provisional: unchanged. His keep/redo on the M1 set and on track 4 is open on the waiting board (not re-asked).
- No directive file `iter_03/haenemn_*.md`; nothing from him in the thread since msg 38310.
- New for him this round: a 4-option character-look sheet and the scope question (one ending first, or keep
  widening), posted once in the thread with a board item (LOOP.md CHECKS).

## Prose: 3 strongest
1. ch2b.rpy:193-200, what the bite costs: he reaches for Abena's ferry tune and it is gone, and Ione hums it. "The
   notes have gone over to her side of the glass." The rule (a bite takes an hour with what was in it) lands as a
   loss the reader watched him have in Night 1, with no line of explanation.
2. ch2a.rpy:330-337, the baker's minute: the man stops, sets the loaf on the bollard, "And then not the loaf." and
   "the first time that minute has passed on Sluice Row without anyone drowning in it". The forecast pays off as
   an absence; the best use of the game's own mechanic so far.
3. ch2b.rpy:126-131: "They hurt you." / "They {i}count{/i} me." Six words that turn the hunters from monsters into
   auditors and Ione from a predator into a debtor. Runners-up: ch2c.rpy:47 (the punch as "you may come aboard"),
   ch2a.rpy:311-316 (Bet Penhallow), ch2b.rpy:24 (the Sodden bowing like a creditor's clerk).

## Prose: 3 weakest
1. ch2b.rpy:171 ("Before the ten-forty sees") and :205 ("only waiting for the ten-forty") at 00:51 on the clock:
   the ten-forty came in at 22:40 in the same file (ch2b.rpy:45). Name the boat that is actually due (the last
   ferry of the night, or the 01:10) in both lines.
2. The "the way a ..." tic: 11 times in Night 2 (35 "the way" in ch2*.rpy), e.g. ch2a.rpy:41, ch2b.rpy:24,
   ch2c.rpy:165, ch2c.rpy:202. Each one is fine; eleven make a mannerism, and it is the simile count coming back
   through another door. Target: "the way a" <= 4 in ch2*.rpy, and Night 3 <= 0.5 per 1,000 words.
3. ch2b.rpy:98-102: Ione's three rules are told as a paragraph of reported summary in the one scene where she
   would say them. Give her the lines (3 short spoken rules, one interruption). With it, the four places where
   the text and the picture disagree: ch2a.rpy:72 (cabin under the deck; the picture is open harbour),
   ch2b.rpy:175 (she kneels in the booth; a standing bust on the outdoor pier), ch2a.rpy:330-337 (loaf on the
   bollard; no bollard, no loaf until the insert), ch2c.rpy (the oarsman stand-in).
Minor: "Every sum balances" is said by Tamsin (ch2a.rpy:133) and by Crane (ch2c.rpy:26); if it is an echo, let
Sorin notice it once; if not, change one.

## Measured text
- Desktop / native 1280x720 (my shots; sizes from gui.rpy, unchanged from round 2): dialogue 29 px Cormorant, quick
  menu 16 px, clock 26 px, choice 30 px. Text box 150 px (y=570-720) with a fade at the top edge (was a 188 px slab).
- Phone landscape, touch 844x390, live web build (QA m11, measured with `measure_rows.py`): dialogue ink height
  10-15 px; quick menu ink 8 px. Game-menu lists (Lost & Found, Almanac, save slots): ink about 7 px, grey on dark
  (QA m02, m16): readable only with effort. Floor for round 4: ink >= 10 px at 844x390 (source >= 32 px on the
  phone variant) and contrast >= 7:1.
- History screen, desktop: speaker names dark brown on black, about 1.2:1 (QA w20). Dialogue #e8dcc0 on the box
  14.7:1 (unchanged).
- Phone portrait 390x844: rotate card (unchanged). Tablet 820x1180 and a 700 px window: not tested this round.

## Fixed views (my shots, `shots/eval/`; sheets in `ref/`)
title: finished · dialogue: bust with a face, hard cut at y=572 · dialogue2: cabin text over open harbour ·
NVL: one line over an empty wide shot · choice: round-2 mannequin behind the buttons · timed: countdown bar reads,
scenery is rectangles · SP1: two Cranes · SP2: round-2 mannequins, no ghost · SP3: unreadable bridge, black band,
floating Crane · bite: wrong place, wrong pose · skit: Wren visible · forecast: unchanged round-2 composite ·
Lost & Found, Music Room, Credits, Almanac: open, plain · ending: END OF NIGHT TWO card.
fps: not logged per view this round (2D Ren'Py, <= 9 layers per shot, no view known to be fps-bound); the round-4
rig logs it next to each shot.

## QA 03 folded in (qa.md; 0 S1)
- S2 #1 retry restores clock and picture but not sound (lostfound.rpy `label badend` stops music / amb / echo /
  stems; "Try again" restores only `dh_last_clock`) → MUST 3.
- S2 #2 Crane twice at the SP3 peak and in BE06 (also SP1 in my shot) → MUST 2.
- S2 #3 desktop game-menu nav runs into the title → MUST 3.
- S3: phone list text about 7 px; History names 1.2:1; timed timeout takes the rewarded option and the default is
  unstated; busts hard-cut on every choice screen; clock over the board header (3 rounds); picture/text
  disagreements in Night 2; SP3 black band + rectangles; "M1" in Credits.
- Not tested by QA (in the round-4 QA brief): tablet 820x1180, a 700 px window, Night 1 past the prologue on web
  (third round running), Night 2 from Start on web, rollback across choices, touch drag, Night 1 retries.

## SOUND 03 folded in (sound.md, 40/50)
Its "Package for round 4" is pasted into `iter_04/spec.md` as Package 3, as written (room tone + chandler's bell,
whoosh -6 dB, chase opens on drums + Music Room level, the bite's own cue or the echo fallback).

## MUST (max 3) for round 4
1. **Night 3, "The Gala", on the page to the 03:00 split.** Files: new `game/script/ch3a.rpy`, `ch3b.rpy`,
   `ch3c.rpy`, `game/script/skits.rpy`, `game/systems/core.rpy` (AUTOPATHS, stats), `game/systems/lostfound.rpy`
   (tickets), `game/systems/kit3.rpy` (Almanac page 3). Acceptance: >= 9,000 new words (lint); set pieces ★4 Bell
   Stair and ★5 Gala Floor each with >= 3 moving layers and >= 1 insert; BE09, BE10, BE11 reachable (+ BE08's
   `drowned >= 5` trigger live in all nights), each with a rule and a skit; clues 9, 10, 11, 16 paid or re-planted
   and clue 18 planted (clue check lists 1-19); >= 6 menus; >= 2 gates that read Night 1-2 stats; an end card
   "END OF NIGHT THREE"; >= 6 new AUTOPATHS, all green; "the way a" <= 0.5 per 1,000 words, similes <= 4.0 per 1,000.
2. **The picture tells the same story as the text; one of each person on screen.** Files: `game/script/ch2a.rpy`,
   `ch2b.rpy`, `ch2c.rpy`, `prologue.rpy` (show/hide lines), `game/systems/kit3.rpy` (transforms), art by SIDE A
   (`game/images/**`). Acceptance: 0 frames with the same character shown twice (a check in check.sh that fails
   when a bust and a far sprite of one character are both showing at a say-line); the cabin scene on a `barge_cabin`
   interior; the bite staged in the booth with Ione low in frame (head top y >= 250) → bite insert → her face;
   SP3 and the timed chase with drawn scenery (0 `Solid(` rectangles as scenery, no black band); every bust that
   shares a frame with choice buttons runs to the bottom edge or fades over >= 60 px (no hard cut); >= 12 expression
   changes inside scenes across Nights 2-3. Briefs: `iter_04/visual/cur_*_annotated.jpg`.
3. **Retry and menus are whole, and the v1.1 rig proves it.** Files: `game/systems/lostfound.rpy` (badend/retry),
   `game/screens.rpy`, `game/gui.rpy`, `game/systems/phone.rpy`, `game/script/ch2c.rpy:123`, `tools/check.sh`,
   `tools/webqa/*`. Acceptance: after "Try again" from each of the bad ends, music, ambience, echo and stems equal
   the state at that choice (a scripted test in check.sh for all 7 + the new ones); desktop nav 0 px overlap with
   the title at 1280x720; phone list / slot / Almanac text ink >= 10 px at 844x390 and >= 7:1; History names >= 7:1;
   timed choice timeout takes "Hold her straight" (index 1) and the bar says so; clock never over the board header;
   `iter_04/rig.txt` = every screen x 1280x800, 844x390, 390x844 on the shipped web build with 0 exceptions and
   0 overlaps; `iter_04/smoke.txt` = the real-click smoke play at 1280x800 and 844x390, all steps PASS.

## SHOULD (max 5)
1. SOUND 03 package as written (Package 3): amb_room -30 ±1 LUFS, whoosh -17.3 ±1 LUFS, drums from the first chase
   line, the bite off the booth loop.
2. Prose fixes in Night 2: the two "ten-forty" lines; "the way a" <= 4 in ch2*.rpy; ch2b.rpy:98-102 as 3 spoken
   rules.
3. Forecast redraw (body on the boards, bollard at bollard scale, no rope-like lance), carried from round 2;
   `game/images/forecast/*` (SIDE A), acceptance: body's lowest point within 6 px of the board line.
4. NVL pages: every NVL run of >= 3 lines sits over an insert or a darkened close shot, not an empty wide shot;
   count of NVL runs over a plain wide background = 0 in Nights 2-3.
5. Credits "M1" → the version string from `config.version`; an "Almanac" count on the Lost & Found header.

Far-figure redraw (the mannequins themselves) waits for Parvez's pick on the look sheet (STANDARD §13.4: until
then build nothing big in that direction). MUST 2 does not need it: it is about which figures are on screen, where,
and over what scenery.
