SCORE: 32/50 (delta +4) — the picture now belongs to the story (period world, 26 drawn figures, composed peaks) and 5 of 6 continuity breaks are closed, but phones crash on 5 menu screens, figures are still small mannequins, and the game still ends after Night 1.

# THE DROWNED HOUR — round 2 evaluation (LEAD 02, restart of 6 Dec 2026 16:05)

Judged: pushed commit **b6b7660** (game code bd07bb8, web build on gh-pages from the same code), in a clean
worktree `/work/vn-wt/lead02`. This run replaces LEAD 02 job 835b, which died on the usage limit without output.
Own evidence: `iter_02/check_lead.log` (ALL OK), `iter_02/shots/eval/` (13 native views, all "ok"),
`iter_02/ref/*.jpg` + `iter_02/ref_compare.md`, a full read of the 6 script files (1,596 lines), licence records
re-queried at the museums' APIs. Folded in: `qa.md` (QA 02), `sound.md` (SOUND 02 = 35/50), `dev.md`, `side_a.md`.

**Hard fails: none.** Build + tests green on two clean worktrees (QA's and mine: lint, banned terms, clues 1-17 + 19,
8/8 autoplay paths, 3 title-menu screens, 0 exceptions). The game starts on native and web. Every asset group has a
CREDITS line with CC0 / CC-BY / OFL / own. No reference names or art (banned-term check + my read). Largest file
< 5 MB (game/ = 25 MB). The phone crash (QA S1) is not one of the listed hard-fail conditions (the build is not
broken and the game starts); it costs rubric 8 and 9 and is MUST 1.

## Rubric (0-5 each)
1. **Prose 4** (=). Still the strongest part: 16,143 words, voice consistent, the best lines are images that carry
   a rule. Not improved by the numbers: similes 98 (6.1 per 1,000 by my count: "like" 75, "as if" 22, "as though" 1;
   the builder's own count says 5.0; target <= 5.0), total words 16,143 vs target 17,000 (prologue not lengthened).
   "the way you" 20 -> 8 (met). One order given twice (prologue.rpy:114/117), one visible branch hedge
   (ch1b.rpy:206).
2. **Mystery & fair play 4** (+1). Clues 1-17 + 19 planted and checked. 5 of 6 continuity breaks from round 1 are
   closed on the page: one man in the canal in fight, statement and Gazette (ch1c.rpy:164-169, ch1d.rpy:75,
   ch1c.rpy:422); "Six days in the cold room" (ch1b.rpy:66); 03:12 (ch1a.rpy:29); Ruth's order identical in 3
   places; gas-tap for light-switch. Left: the tidewarden's two different orders (prologue.rpy:114 vs :117),
   "a quarter to three" under a 02:44 clock (prologue.rpy:100), forecast 2 text in the booth while the picture is
   the pier (ch1c.rpy:392-403).
3. **Set-piece staging 3** (+1). SP1, SP2 and the forecast are composed shots with >= 3 moving layers each
   (SP1: lamps, water line + reflection, punt bob, glow, 2 rain planes, fg bollards; 11 camera ops in
   prologue.rpy:266-288). SP2 has the diagonal lance, a falling Tallied, girders in front. Against: both peaks are
   wide tableaux of small figures where the reference cuts close; `crane_far` stands behind Ione's coat in SP2 and
   reads as a ghost stuck to her; in the forecast the lance reads as a rope from the top edge, the body floats
   above the boards and Bollard Nine reads as a top hat; 16 of 34 staged hits are silent (SOUND 02).
4. **Characters 4** (=). On the page they are distinct in one line each (Ione's hunger scene, Tamsin's Gates game,
   Ruth's notebook). On screen each now has a nameable outline, but no face; Tamsin on the dawn harbour is the
   best figure shot. The tidewarden speaks 11 lines with no figure at all.
5. **Bad ends & Lost & Found 3** (+1). 4 bad ends, each with a rule and a Wren skit; the list opens on desktop and
   native with an honest count. Against: the list crashes on phones; "Try again from the last choice" loses the
   clock; the 02:51 clock stays over BE01's dawn (QA 02).
6. **Music & sound 3** (=). SOUND 02 = 35/50 (+5): fight drums fixed, all cues -16 LUFS, 0 loop clicks. Open:
   rain bed 8.4 dB too loud and on the music mixer, 16 of 34 hits silent, fight strings 13 dB under the lead,
   2 loop seams for the ear. Cues stay provisional until Parvez says keep/redo (asks open on the waiting board,
   not repeated here). The score does not move to 4 before that verdict and the hit sounds.
7. **Visual presentation 2** (+1). Real gain: 8 pre-1910 museum pictures in one night palette, a title card that
   looks finished, ticket name plates, lamps, rain, 4 foreground layers, no placeholder labels. Held at 2 by the
   side-by-side: reference characters are painted at bust size (head 30-45 % of frame height, a face); ours are
   full-length cut-outs with a head about 60 px of 720 (8 %), dot eyes, rectangular torsos, stick arms. The text
   box is an opaque 188 px slab (26 % of the frame). Close-ups exist only as 7 cut-in strips (1280x240,
   about 1 s each); 0 full-frame inserts under NVL text.
8. **UI/systems 2** (=). Desktop: clean (one text per place, no say window under menus, menu text 26 px, Lost &
   Found / Music Room / Credits open, save/load/rollback/skip work on web). Phone (touch 844x390): Lost & Found,
   Music Room, Credits, History and Preferences crash; game-menu titles overlap ("History" over "Save"), slot text
   about 6 px; quick menu 8 px ink on the box's gold rule. Music Room track 4 keeps playing on the title after
   Return. The rotate card also blocks 820x1180 tablets and narrow desktop windows.
9. **Tech 3** (=). Lint, banned-term, clue and autoplay checks plus 3 menu-screen marks all green on two clean
   worktrees; web build live; no test process left hanging. Against: a phone-only crash on 5 screens shipped
   because no check opens a menu on a touch viewport; Night 1 past the prologue is still untested on web.
10. **Originality 4** (=). Own world, rules and names; hour-drinking instead of blood as the economy; no terms,
    names or art from the reference (check + read). Paper-cut look is its own, which is also why it is far from
    the benchmark.

Total 4+4+3+4+3+3+2+2+3+4 = **32** (round 1: 28).

## Benchmark check (ours vs target, PLAN §7)
- Words 16,143 of 17,000 M1 target (95 %), of ~240,000 full target (6.7 %). Nights 1 of 7+.
- Routes 0 of 3; main endings 0 of 6; bad ends 4 of 21 (all with skits); set pieces 2 of 12; choices 8 menus.
- Cast drawn 10 of 15 (26 sprites, >= 2 poses each, 0 faces); tidewarden, Calloway, Dace, Mother Kell not drawn.
- Music 7 cues of ~40, SFX 18 (boom.ogg never played; my grep); Almanac pages 0 of 7.
- Backgrounds 11, 0 modern objects, 8 from museum open-access records.
- Reading: round 2 closed the "placeholder" gap. What separates this from the benchmark now is (a) length: one
  night, (b) camera distance and faces, (c) phone robustness. Round 3 takes all three; rounds 4-5 Night 3 and
  polish; round 6 final report.

## Check of Parvez's asks (msg 38310: more complex, refine, comparable to the benchmark)
- "More complex": NOT YET in play. Stats exist (ione_trust, tamsin_bond, drowned, hunger, forecast) but Night 1
  spends them only on 4 bad ends. Night 2 is where they must start to gate things (BE07 on tamsin_bond < 3, BE08 on
  drowned >= 5, the timed choice in the chase). In round 3.
- "Comparable to the benchmark": text yes for its length; picture improved from 1 to 2 and still far (see
  ref_compare.md); length 6.7 % of plan.
- "Still bites and blood": still THIN. Teeth x3, the hunger scene (ch1c.rpy:300-312), "Not blood. Minutes."
  (prologue.rpy:235-236). No bite on the page. It must be in Night 2 = round 3 (MUST 2); LEAD 01 set the same limit.
- Free art only: YES. S$0 spent. Re-checked at source today: Cleveland Museum of Art API `share_license_status` =
  CC0 for 2015.586, 2025.182, 1935.6, 1986.73, 1921.231, 1921.143; Met API `isPublicDomain` = true for 439343 and
  343038. Fonts OFL with licence texts in game/fonts/. No AI art, no paid asset, no GPU service.
- Music provisional: unchanged; his keep/redo for the cues and for track 4 is still open on the waiting board.
- No directive file `iter_02/haenemn_*.md`; nothing new from him in the thread since msg 38310.

## Prose: 3 strongest
1. ch1c.rpy:300-312, Ione's hunger on the gantry: "Like a clock somebody's wound too tight. Like the minute before
   a bell." then "Put your cuff down." Desire, danger and the rule of the world in 12 lines, no explaining.
2. prologue.rpy:378-381, the log entry: "Rain. Nothing to report." called "the most honest lie on the harbour".
   Character through paperwork; it also plants the theme of ledgers that lie.
3. ch1d.rpy:19-25, Tamsin's Gates game: "Everybody shouts at eleven." A whole childhood and the city's fear in a
   street game. Runner-up: prologue.rpy:37 (the flood "like guests who had been invited and were only a little
   early").

## Prose: 3 weakest
1. prologue.rpy:114 and :117: the tidewarden reports "Deputy Calloway's orders" twice within 4 lines with two
   different orders (ring three times and stay in the booth / pull that rope and keep pulling). The round 2 fix
   added the new line and left the old one. Keep :117's wording once, fold "stay in the booth" into it.
2. ch1b.rpy:206: "When the pot is done (or shoved aside)". The branch join shows through the narration. Write the
   two versions as two lines under the existing `if noodles_skipped`.
3. ch1c.rpy:392-403, forecast 2: "I go back to the booth... I stand at the window" while the scene stays on
   `bg pier_nine`, and "Ione standing over me with the lance" while only the body layer is shown (no
   `forecast_far`). Text and picture disagree at the chapter's last beat.
Minor: prologue.rpy:100 "a quarter to three" under clock 02:44; ch1d.rpy:81 Ruth's "in six nights" on Night 1 vs
Linus "seven nights ago" (ch1b.rpy:55): say which count is whose.

## Measured text
- Desktop / native 1280x720 (my shots): dialogue 29 px Cormorant (gui.text_size), quick menu 16 px, clock 26 px,
  title menu 26 px, choice 30 px. Text box 188 px tall (y=532-720).
- Phone landscape, touch 844x390, live web build (my shot `shots/eval/web/dialogue_844x390.png`, reached in Night 1,
  Chapter 1): stage 693 px wide (scale 0.541); dialogue source 30 px = 16.2 px em rendered, ink height (ascender to
  baseline) 11 px; quick menu source 24 px = 13 px em, ink 8 px; smallest text 13 px em. Matches the builder's and
  QA's numbers. This shot also shows Night 1 past the prologue running on web (QA 02 had not reached it).
- Phone portrait 390x844: a full-screen rotate card instead of the game (card text 30/20/18 px, builder's
  measurement; QA 02 confirms the card and that it also catches 820x1180 tablets).
- Contrast (builder's measurement, colours confirmed in gui.rpy): dialogue #e8dcc0 on the box 14.7:1, quick menu
  7.8:1.

## Fixed views (my shots, `shots/eval/`)
title: finished card, flat menu panel · dialogue: figure small, box heavy · NVL: one line on an empty wide shot ·
choice: clean, can cover heads · SP1: composed, Crane a pale block · SP2: reads as a fight, ghost Crane behind
Ione · skit: Wren low and half behind the box · ending list: plain text list, works on desktop.

## QA 02 folded in (qa.md)
Confirmed by me in code: S1 (phone.rpy forces the small variant; `game/gui/phone/` has no scrollbar/, slider/,
bar/, button/check_*, button/radio_* images; styles at screens.rpy ~1562-1642 ask for them). Taken as reported
with QA's shots: S2 game-menu overlap on phone, S3 list (track 4 stems on the title after Return; clock over the
board header and over BE01's dawn; clock lost on retry; choices over faces; Crane's hat cut on web; quick menu on
the gold rule; rotate card catching tablets; unseen tidewarden). Not tested by QA and now in the round 3 QA brief:
Night 1 on web past the prologue (SP2, forecast), sound by ear.

## SOUND 02 folded in (sound.md, 35/50)
Its "Package for round 3" goes into `iter_03/spec.md` as written (rain bed to -24 LUFS on its own ambience
channel, fight strings to -21 LUFS, 16 silent hits sounded with SFX already in the game, voice slider off, choice click).

## MUST (max 3) for round 3
1. **Phone menus never crash.** Files: `game/gui/phone/` (add scrollbar/, slider/, bar/, button/check_*,
   button/radio_*), `game/screens.rpy` ~1562-1642, `game/systems/phone.rpy`, `tools/check.sh`, `tools/webqa/`.
   Acceptance: a web check at 844x390 touch opens lostfound, musicroom, credits, preferences, history, save and
   load: 7/7 without "An exception"; it is part of the ship script; game-menu title and nav do not overlap
   (0 px intersection), smallest text >= 13 px rendered.
2. **Night 2 "Settling" on the page.** Files: new `game/script/ch2*.rpy`, skits, AUTOPATHS, lostfound entries.
   Acceptance: >= 7,000 new words; the first bite happens on the page; set piece 3 (canal chase) with a timed
   choice; BE05, BE06, BE07 each with a rule and a skit; clues 4, 8, 10, 15, 19 re-planted; Almanac pages 1-2;
   >= 12 autoplay paths green; M1 end card replaced by an end-of-Night-2 card.
3. **Come closer: faces and close cuts.** Files: `tools/art/*`, `game/images/**` (SIDE A), wiring in
   `game/systems/core.rpy` + scripts (MAIN). Acceptance: bust figures for Ione, Tamsin, Crane, Ruth with head
   >= 150 px (chin to crown at 1280x720) and 2 expressions each; >= 8 close-up inserts used >= 10 times; 2 close
   cuts in SP2 and 1 in SP1; `crane_far` no longer overlaps Ione (0 px overlap of the two masks at `sp2`).

## SHOULD (max 5)
1. Sound package of SOUND 02 as written (16 hits sounded, rain -24 LUFS on an ambience channel, strings -21 LUFS,
   voice slider off, choice click) + Music Room stops its stems on Return (`lostfound.rpy`, screen music_room
   `on "hide"`). Acceptance in the package.
2. Prose/continuity: prologue.rpy:114/117 one order; ch1b.rpy:206 no hedge; ch1c.rpy:392-403 picture = text
   (booth scene or pier wording, `forecast_far` shown); prologue.rpy:100 time = clock. Similes <= 5.0 per 1,000 by
   `grep -ow "like\|as if\|as though"` over all script files.
3. Choice band and clock: 0 choice buttons over a head in all menus; clock hidden on bad-end/dawn scenes and
   restored on retry; clock not over the board header (`core.rpy` clock screen, `label badend`, `screens.rpy`
   choice).
4. Text box <= 150 px with a 40 px top fade; quick menu >= 12 px clear of the rule on phone; rotate card only
   below 600 px width (`tools/web/rotate_hint.html`).
5. Forecast picture redrawn (body lying on the boards, lance reads as a lance with its barb, bollard reads as a
   bollard) and a tidewarden figure (SIDE A).
