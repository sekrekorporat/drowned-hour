SCORE: 35/50 (delta -1) — Night 3 is written and good (10.4k words, 4 new bad ends, the Bell Stair and the Gala, the funnel answered), retry sound and the timed choice are fixed; but the drowning list the whole mystery stands on is told three different ways across Nights 1-3, the story stops with no route night behind the split, and four peaks still fall back to the small mannequin or an empty frame
PLATEAU: no (plateau.py: last scores [28, 32, 36], 1 round inside a 3-point band). No hard fail.

LEAD 04, 7 Dec 2026 02:12-03:10. Judged: origin/main 50e8967 in a clean worktree (game content = shipped 8efd5f6 +
30e8f10, the retry-clock fix that is NOT on the web build yet). Requester: no `iter_04/haenemn_*.md`, nothing from
Parvez in thread 38063 since msg 38310; his look pick (1-4) and scope A/B from msg 38708 are still open (not re-asked).

How it was checked: `tools/check.sh quick` on the worktree = ALL OK (lint 0 errors, 36,908 words, banned terms clean,
clues 1-19). The full check.sh could not run in my window: the heavy queue was held by other projects from 01:26
(my ticket vn-lead04 was 4th and never started; withdrawn at the end), so the 25-path result is the builder's
`check_reship.log` (ALL OK on 8efd5f6), not mine. My 26 native shots (`shots/eval/`, 24-46 s per view,
`timing.txt`) ran directly at nice 19, outside the queue, because of that jam.

## Rubric (PLAN §14)
1. **Prose 4** (=). Night 3 holds the level over 10,433 new words and is the tightest file set so far: similes
   3.08 / 3.67 / 2.97 per 1,000 words in ch3a/b/c (target <= 4.0), "the way a" 2 times in all of Night 3 (was 11 in
   Night 2). Best page: ch3a.rpy:267-289. Not a 5: six older files are still over 4.0 (ch1c 6.11, ch2c 5.33) and
   the continuity slips below are prose slips too.
2. **Mystery & fair play 3** (-1). Inside Nights 2-3 the answer is fair: clue 10 (the line of pins) is planted
   three times (ch2a.rpy:46-52, ch3a.rpy:69-74, ch3b.rpy:294) before Hester says it (ch3b.rpy:298-311) and Joss's
   echo shows it from inside (ch3c.rpy:236); clue grep 1-19 passes. But read from the start, the list itself changes:
   Night 1 morning has a FOURTH drowning with crosses at Rook's, Tallow, Lampwick and Cooper's and four names
   (ch1a.rpy:73-76, ch1b.rpy:55-66); Night 1 dawn has two men (ch1d.rpy:87); Night 2 has a THIRD at Cooper's with
   Tallow "next" (ch2a.rpy:42-52); Night 3 has the FOURTH at Tallow (ch3a.rpy:43). Cooper's Stair is 300 yards from
   the booth in ch1b.rpy:62 and ch3c.rpy:147 and 120 yards in ch2a.rpy:51 and ch3a.rpy:74. The chart picture
   (`shots/eval/chart.png`) puts pier 9 half a step past the last pin where the text needs two steps. A player who
   keeps notes, which is who this genre is for, is misled. The earlier rounds' 4 missed this; the fault is from
   round 1. It is round 5's MUST 1 and the point comes back when it is gone.
3. **Set-piece staging 3** (=). Real gains: 5 set pieces now; the bite is a 4-frame insert sequence
   (`shots/dev/bite_strip.jpg`, QA sheet_bite); the Bell Stair has its own device, ledger lines of light, and a
   drawn bell close-up (`shots/eval/bell6.png`); one Crane on the bridge. Held at 3 by faults at the peaks: ledger
   line 1 runs through Tamsin's eyes (`shots/eval/bell2.png`) and line 4 lands under the quick-menu row (QA,
   `qa_work/z_bell_paid.png`); SP3's peak is a 300 px mannequin with the hat cut off by the top edge
   (`shots/eval/sp3.png`); the lighterman's echo, the night's key ghost, is a half-transparent 250 px mannequin
   (`shots/eval/lighter.png`); the timed frame has no boat and no Ione while the text has both (QA); the gala peak is
   three busts standing face-on (`shots/eval/gala7.png`). This is the item closest to a 4.
4. **Characters 4** (=). Night 3 gives Pell, Hester and Joss something they want on screen: Pell on the cat lie
   (ch3b.rpy:256), Joss looking at the stool (ch3c.rpy:207-209), Tamsin paying a birthday (ch3a.rpy:285). Voices stay
   distinct. Not a 5: 7 of 15 have a face; Abena speaks 9 lines in ch3a with no figure at all, Linus is still the
   round-2 far sprite (ch3b.rpy:16), `ione_trust` is not read once in Night 3.
5. **Bad ends & Lost & Found 4** (=). 11 bad ends, each with a rule and a Wren skit that is funny and plants lore
   ("Some of those smooth places in you were there before your first step-in", skits.rpy:176; Pell's tower room,
   :188). "Try again" now restores sound on 11/11 (check.sh RETRY lines; QA on the web build for BE06/08/09/10/11).
   Not a 5: same room and pose in all 11 skits; BE09's tower room is `scene black`; the shipped build still shows
   the wrong clock after a retry (fixed in 30e8f10, not shipped).
6. **Music & sound 3** (=). SOUND 04 = 41/50 (+1): package 3 landed, 0 silent staged hits, retry sound 11/11. But
   no new cue for two rounds, Night 3 has no music of its own, and at the gala the text says "strings and a harp"
   (ch3b.rpy:146) while the Night 1 theme plays. Parvez's ear decides this item and he has not said keep or redo.
7. **Visual presentation 3** (=). Better: title finished (`shots/eval/title.png`), forecast redrawn (body on the
   boards, bollard at scale), 22 inserts, a readable chart, a full ballroom. Same ceiling as round 3: action figures
   are round-2 mannequins (waiting on the look pick), Crane's bust has a dark band and no rim next to Pell and
   Hester, flat fills take no light from the scene.
8. **UI / systems 3** (=). Rig: 20 screens x 3 viewports, 0 exceptions, 0 overlaps, cap height >= 10.2 px on all
   20 screens at 844x390 (`rig.txt`); the timed choice takes "Hold her straight" when it runs out (code
   ch2c.rpy:127, QA on the web build). Held at 3: the phone smoke (844x390, real taps) has not reached the first
   choice in two runs (47 lines in 300 s, 60 lines in 600 s; `smoke_phone.txt`), so "a phone player can play" is
   still unproven; the quick-menu row covers drawn content in two set-piece frames; `config.version` still says
   0.3; the Lost & Found header has no Almanac count (round-4 SHOULD 5, half done).
9. **Tech 4** (=). Lint clean, 25 scripted paths, 62 staged sound hits resolve, 253 credited assets / 0 missing,
   8 phone menu screens (builder's log). Not a 5: main is one commit ahead of the web build; the rig was not re-run
   after the re-ship; `tools/check.sh:128` ends with `pkill -f "$SDK/lib"`, which kills every Ren'Py run on the
   shared SDK (other agents' shots and rigs) and writes to one fixed `/tmp/dhcheck`; wrapcheck is not in check.sh.
10. **Originality 4** (=). Own world, rules, names and devices (hours as currency, ledger lines of light, the
   funnel of stairs, the claim-ticket corner). Banned-term grep clean. Nothing reads as a copy of the benchmark.

Total 4+3+3+4+4+3+3+3+4+4 = **35**.

## Proofs re-opened (dev.md claims)
1. "Try again restores sound (11/11)" → `core.rpy:121-132` `dh_retry_check` compares the stored channel snapshot with
   the live one and logs `RETRY <id> OK|MISMATCH`; `check_reship.log` has 11 OK lines; QA saw the same on the web
   build for 5 bad ends. **Holds** (channel state; nobody has listened with real clicks yet: QA says so).
2. "Timed choice default = Hold her straight" → `ch2c.rpy:127` `$ dh_timed_default = 1`, screens.rpy:218-227 reads
   it, bar text "hold her straight in 2..." in `shots/eval/timed.png`; QA let it run out on the web build.
   **Holds** (round 3's false claim is fixed).
3. "Bite: one Ione, inserts" and "one Crane on the bridge" → `shots/dev/bite_strip.jpg`, `sp3_strip.jpg`, my
   `bite.png`, `sp3.png`. **Hold.**
4. Not proven by the builder and said so in dev.md: phone smoke (FAIL twice), rig after the re-ship (not re-run).

## Originality + licence audit
Queried today: Met 391693 and Met 423433 `isPublicDomain: true`; Cleveland 1980.218 `share_license_status: CC0`.
Credits index 253 assets, 0 missing. Largest file 1.63 MB; game/ 36 MB, 304 files. Busts, inserts, chart and bell
are own procedural drawings. Music is own (sfizz from CC0 / CC-BY samples). Spend S$0. No paid or AI art.
Reference frames stay in gitignored `ref/` folders.

## Benchmark check (ours vs target, PLAN §7)
- Words 36,908 of ~240,000 (15.4 %; was 10.8 %); nights 3 of 7+ plus prologue; Night 3 = 10,433 words, 9 menus.
- Routes 0 of 3; main endings 0 of 6; bad ends 11 of 21 (all with skits); set pieces 5 of 12; menus 25 + 1 timed.
- Stat gates in Night 3: 5 (`noodles_skipped` x2, `drowned` x2, `tamsin_bond`); `ione_trust` and `ch1_choice`: 0.
- Cast with a face: 7 of 15 (20 bust files). No figure at all: Abena up close, runner, book clerk, relief clerk.
- Music 10 files (7 cues + 3 stems) of ~40 cues, 0 new for two rounds (M2 planned +8); Almanac pages 3 of 7;
  backgrounds 17; inserts 22.
- Reading: the common route is done, which is the plan's M2 in text. What separates this from the benchmark now:
  (a) no route night and no ending after 37k words; (b) a mystery whose own ledger disagrees with itself;
  (c) peaks that drop to placeholders; (d) one piece of music carrying three nights.

## Check of Parvez's asks (msg 38310: more complex, refine, comparable to the benchmark)
- "More complex": YES for the common route. 25 menus, a timed choice, the Almanac, a route lock with a ticket,
  and bad ends you earn over several nights (BE08 by stepping in 5 times, BE10 by skipping 3 bowls).
- "Refine": PARTLY. Round 3's three MUSTs are closed (Night 3; picture = text in the 4 named scenes; retry sound).
  New disagreements found this round: the drowning ledger, the chart, ch3c.rpy:277-281 (booth text over the pier
  picture), the timed frame.
- "Comparable to the benchmark": text yes for its length; dialogue picture 3, action picture 2; length 15.4 %.
- Bites and blood: on the page and staged (the 4-frame bite sequence).
- Free art only: YES, S$0 (audit above).
- Music provisional: unchanged; his keep/redo is open on the waiting board (not re-asked). SOUND 04 rendered 5
  audition clips (`iter_04/audition/`) and did not post them, since that ask is open.
- Look pick 1-4 and scope A/B (msg 38708): no answer. Round 5 keeps look 1, redraws nobody cast-wide, and writes
  Route A Night 4, which both scope answers need next (A: the route goes on; B: the short ending sits on this route).

## Prose: 3 strongest
1. ch3a.rpy:267-289, the Bell Stair: "Owed: one bell... Wanted: twenty." / "Paid: my next birthday." and the white
   strand, "a fuse burning the wrong way". Magic with a price the reader can count, in six short lines.
2. ch3c.rpy:207-209 and :284-297: Joss's echo looks at the stool ("An hour, sitting on my stool, waiting") and,
   back in the booth, "Nobody says I'm wrong." The answer to L1 lands as a feeling before it is explained.
3. ch3b.rpy:256: Pell on the cat lie ("the worst lie I have heard in thirty years at sea... a hundredweight of rum
   had evaporated") with the watch at eleven past three (:270-273). A threat delivered as a joke, in his voice.
   Also ch3c.rpy:409, BE08: "It's a nice word. I don't know what it means."

## Prose: 3 weakest
1. **The drowning ledger** (lines under item 2): three counts, two lists of stairs, two distances for the same
   stair. Fix = one canon table in SPEC.md and every line rewritten to it (round 5 MUST 1 gives the table).
2. ch3c.rpy:277-281, `label ch3_holder`: "We go back into the booth, the three of us" with no `scene` line; the
   picture stays the pier. The key scene of the night is read over the wrong room.
3. The funnel is said three times before Hester explains it (Sorin ch3a.rpy:74, Tamsin "It's a funnel"
   ch3a.rpy:98, Hester ch3b.rpy:298-311), so her scene confirms instead of revealing; and ch3b.rpy:146 "strings and
   a harp" names music the build does not play.

## Measured text
- Native 1280x720 (my shots): dialogue 29 px Cormorant #e8dcc0 on the box 14.7:1; quick menu 16 px, grey
  (165,166,165) on the box = 7.5:1; clock 26 px. Lost & Found locked rows (91,101,100) on (13,12,9) = 3.3:1
  (dim by design, but under 4.5:1); unlocked rows 12.7:1.
- Phone landscape 844x390, web build (`rig.txt`): smallest cap height 10.2 px (dialogue, choice, skit, timed),
  10.6 px on lists; 0 of 20 screens under the 10 px floor (round 3: about 7 px on lists).
- Phone portrait 390x844: the rotate card by design (the game under it would be 5.7-5.9 px). Tablet 820x1180 and a
  700 px window show the game (QA).

## Fixed views (my shots `shots/eval/`, sheets `ref/`, table in `ref_compare.md`)
26 of 26 views drawn, none missing, 24-46 s each (title 40, choice 46, sp1 34, sp2 39, skit 43, lostfound 35;
no view slower than round 3). The three biggest gaps against the reference are in `ref_compare.md` and are the
three MUSTs below. Reference blocker unchanged: no frames for title menu, choice, bad-end corner, ending list.

## QA 04 and SOUND 04 folded in
- **QA 04: preliminary file only** (02:31; QA was still playing at my minute 35, slowed by the jammed queue: about
  45 s per screenshot). Used: retry OK on the web build for 5 bad ends; timed default PASS; gala trio fits on
  desktop and phone; tablet and 700 px window PASS; **S2 candidate: Bell Stair ledger line 4 under the quick-menu
  row**, line 1 through Tamsin's eyes; S3: Crane's band reads as a blindfold, clock drawn over the PIER NINE board
  header in the bite's first frame, hard edge on the old_bridge strip, timed frame without boat or Ione.
  **Missing and carried to round 5:** a real-click phone play to the first choice, a listening check of retry, Night 1
  on web, the full Night 3 from Start, QA's own check.sh run. QA's final file, if it lands, is read by BUILD 05
  first (spec says so).
- **SOUND 04: 41/50 (+1).** Top 3: Night 3 has no own music and the gala contradicts its text; 5 effect files peak
  at -0.4 to -0.8 dBTP; ch2a.rpy:340-346 is 5 silent lines and the clock bell (ch3b.rpy:178) is ~11 dB over its
  bed. Its "Package for round 5" is in `iter_05/spec.md` as written.

## MUST (max 3) for round 5
1. **One drowning ledger, told the same way everywhere.** Files: `SPEC.md` (canon table), `game/script/ch1a.rpy`,
   `ch1b.rpy`, `ch1d.rpy`, `ch2a.rpy`, `ch3a.rpy`, `ch3c.rpy`, `tools/art/` chart insert, `tools/check.sh` (a ledger
   grep). Acceptance: 0 hits for `FOURTH DROWNING`, `Rook's Stair`, `three hundred yards` in `game/script`; every
   count, stair and distance matches the table in spec package 1; on the chart the 4 pins are equally spaced and
   pier 9 is 2 spacings (+-10 %) past the last pin; a new check.sh step prints `ledger OK`.
2. **Route A "Undertow", Night 4, on the page.** Files: new `game/script/ch4a.rpy`, `ch4b.rpy`, `ch4c.rpy`,
   `skits.rpy`, `lostfound.rpy` lists. Acceptance: >= 9,000 new words at simile rate <= 4.0 per 1,000; >= 7 menus;
   set piece 6 (Market of Last Hours); BE12 + BE14 with skits and working retry; Almanac page 4; `ione_trust` read
   in >= 3 gates and `ch1_choice` in >= 1; the padlock card leads into Night 4 instead of "Thank you for playing";
   >= 4 new autoplay paths in check.sh, ALL OK.
3. **No peak falls back to a placeholder, and a phone player gets to the first choice.** Files: `tools/art/`
   inserts, `game/systems/kit4.rpy`, `screens.rpy` (quick menu), `ch2c.rpy`, `ch3a.rpy`, `ch3c.rpy` (show lines
   only), `tools/webqa/dh_smoke.py`. Acceptance: 4 new inserts on screen (SP3 low-angle Crane with the whole hat in
   frame; lighterman's echo close; the *Constance* bow with Ione on the timed frame; ch3_holder in the booth);
   Bell Stair lines start at x >= 500 and end above y 540 with the quick menu hidden in set-piece frames (0 px of
   overlap in QA's zoom); Crane's bust has no band and has the rim; phone smoke 844x390 PASS 12/12 with real taps,
   first choice reached in <= 240 s, on the shipped build; 30e8f10 shipped (web build = main head).

## SHOULD (max 5)
1. SOUND 04 package as written (gala_quadrille cue, 5 effect peaks <= -3.5 dBTP, ch3c.rpy:360-362 no restart,
   rain bed after ch2a.rpy:339, bell at ch3b.rpy:178 volume 0.7). Acceptance: its own list in the spec.
2. `tools/check.sh`: kill only its own child processes (no `pkill -f "$SDK/lib"`), output dir per run
   (`/tmp/dhcheck.$$`), wrapcheck as a step (0 ADV lines over 3 lines; ch2c.rpy:287 fixed). Acceptance: two
   check.sh runs at once both end ALL OK.
3. Abena bust (2 expressions) and a Linus bust (2), in the current paper-cut kit; `babena` on her 9 lines in
   ch3a and in Night 1. Acceptance: cast with a face 9 of 15.
4. Hester's map-room scene reveals instead of confirming: cut "It's a funnel" from ch3a.rpy:98 (Tamsin sees the
   line, not the word) so the word is first said at ch3b.rpy:298-311. Simile rate <= 4.0 in ch1c.rpy and ch2c.rpy.
5. `config.version` 0.4; Almanac count on the Lost & Found header; locked rows >= 4.5:1; the route ticket at
   y >= 400 so it does not cover the two faces at the split.
