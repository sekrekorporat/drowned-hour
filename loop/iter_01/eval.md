SCORE: 28/50 (delta +0, first round) — the writing already reads like a real mystery VN; the picture does not: pawn sprites, modern photos as a gaslit city, and a collection screen that crashes.

Judged: origin/main d308db9 (game content = b22acc9, the shipped M1) in a clean worktree `/work/vn-wt/lead01`.
All 6 script files read in full. Reference sheets and gaps: `iter_01/ref_compare.md`, `iter_01/ref/*.jpg`.

Honesty note on evidence: the shared heavy queue was jammed for the whole run. My ticket `vn-lead01` (check.sh, then
the fixed shots and a probe of the three title-menu screens) was queued at 12:07 and had not started at 12:58,
behind PALE ATLAS and UNFIRED tickets, so I cancelled it at the time box. `iter_01/shots/eval/` is therefore empty.
Tests and shots used here are the build job's, made on the SAME game commit (check.sh "ALL OK" on b22acc9;
`/work/vn/shots/native` + `shots/web`); I re-ran the two light parts of check.sh by hand in the worktree (banned
terms: ok; clues 1-17 + 19: ok). The Lost & Found crash is confirmed from code + SDK source, not from a live run.
QA's file was still PRELIMINARY (code-level; its web play and its own check.sh are queued) and SOUND's `sound.md`
did not exist at minute 52: both carried over, see the end. LEAD 02: run your tests first thing and correct the
Tech line if they disagree.

## Rubric (10 x 0-5)
1. Prose: 4. Carries the game. Cold open, the voice under the pier and the Gates game are passages a reader
   remembers. Loses a point to a simile tic: 112 similes in 16,095 dialogue words = 7.0 per 1,000, "the way you…"
   x20, two images reused word for word.
2. Mystery & fair play: 3. 18 clues planted (1-17, 19), 5 of them twice, and the Gates game hides the answer in a
   children's rhyme, which is exactly fair play. But the record contradicts itself in 5 places (list below), and in
   a mystery the reader cannot tell a mistake from a clue.
3. Set-piece staging: 2. The toolbox exists and SP2 uses it (11 camera moves, 4 cut-ins, 11 flashes, 4 shakes,
   14 SFX, stems by layer, 1,417 words). SP1 has 0 shakes and 5 camera moves. 0 depth layers and 0 particles in
   either, and both peak frames are a face-on pawn (`iter_02/visual/cur_sp1_annotated.jpg`, `cur_sp2_annotated.jpg`).
   The forecast image, the hook of the whole prologue, is not readable (`cur_forecast_annotated.jpg`).
4. Characters: 4. Six voices you can tell apart with the names covered (Crane's manners, Tamsin's teasing, Ruth's
   soundings, Wren, Pell, Abena). Ione has presence in ~1,400 words only; that is M1 scope, not a flaw.
5. Bad ends & Lost & Found: 2. 4 bad ends, each with a Wren skit that is funny AND gives a real hint (731 words).
   But the Lost & Found list crashes on open, so the collection cannot be seen at all, and the skit text sends the
   player to an "Extras" menu that does not exist.
6. Music & sound: 3 (provisional). 7 music-room cues, 18 SFX, fight stems that enter by layer. Parvez's ear decides
   and he has not said keep/redo yet; SOUND's file is missing this round, so no measured seams/loudness here.
7. Visual presentation: 1. Title card is good. Everything else is the biggest gap to the benchmark: 11 pawn
   sprites with 0 poses, 7 of 10 backgrounds with modern objects or the wrong time of day (office chair, traffic
   lights and cars, steel tug with radar, daytime cranes, modern skyline), placeholder labels on screen.
8. UI / systems: 2. Save/load/history/skip/auto, a running clock and a ticket-stub name plate work. Lost & Found
   crashes (S1), three texts overlap in the ADV box, an empty text box sits under every choice, and in phone
   portrait the dialogue is 5-6 px tall. No flowchart, no skip-to-next-choice, no accessibility toggles yet.
9. Tech: 3. Lint + 6 autoplay paths + banned-term check passed on this commit in the build job; web build is live.
   Minus: no test opens the three title-menu screens (so the crash shipped), 2 of 7 choice branches are never
   played, and one QA process from the build hung for 1 h 53 min on the "ending" mark until I killed it.
10. Originality: 4. The hour-drinking dead, ticket/ledger magic, tidewardens and the Gates rhyme are our own; no
   banned term or borrowed name in my full read. One point held back: the vampire side of the ask (bites, blood)
   is two lines about long teeth so far, and the OFL font licence texts are not shipped.

Total 4+3+2+4+2+3+1+2+3+4 = 28. No hard fail: the game starts, the build job's tests passed on this commit, every
asset has a CREDITS line with a CC0 / CC-BY / own licence, no reference names or art, no file over the cap.

## Benchmark check (ours vs target, PLAN §7 / research §8)
- Words: 16,095 built vs 17,000 M1 target (95 %) vs ~240,000 full target (6.7 %) vs benchmark ~330-460k.
- Routes: 0 of 3 (+ hidden night). Main endings: 0 of 6 (+1 secret); M1 ends on an end card.
- Bad ends: 4 of 21, all with skits. Set pieces: 2 of 12. Choices: 7. Clues: 18 planted.
- Cast on screen: 10 named (target 15), 0 with poses or faces (benchmark: every character fully painted).
- Music: 7 cues of ~40. SFX 18. Almanac Pages: 0 of 7.
- Backgrounds: 10, of which 3 fit the world (canal_night, high_water, quay_day) + 1 procedural booth.
- Reading: the craft gap is the picture, not the text. At 6 rounds the full length is out of reach; the plan is
  round 2 look + staging, rounds 3-4 Night 2 and Night 3, round 5 gap lists + QA, round 6 final report.

## Check of Parvez's asks
- Original vampire VN (hour-drinking Unclocked, ledger/reckoning magic): YES in the text. "ledger" x21, minutes
  drained "Not blood. Minutes." (prologue.rpy:230), warm coins, Crane's grey coat. The word "Unclocked" is never
  used in M1 (0 hits), fine for a Night 1 that hides it.
- "Still bites and blood": THIN. 3 lines about Ione's two long teeth (ch1c.rpy:86, 165, 283), "blood" x2, no bite
  on the page. PLAN puts the first bite in Night 2; it should not slip later than round 3.
- Craft comparable to the benchmark: prose yes for its length; picture no (rubric 7 = 1). This is round 2's job.
- FREE art only: YES. 10 backgrounds confirmed CC0 at source (4 via Wikimedia Commons API, 6 via Openverse API),
  sprites/cut-ins/UI own procedural, S$0 spent, no AI art, no paid asset.
- Music provisional until Parvez says keep/redo: no answer yet (ask is open on the waiting board; not asked again).
- Originality / banned list: clean in the build job's check and in my read.

## Prose: 3 strongest
1. prologue.rpy:33-34, the cold open: the water "walked into the lower wards like guests who had been invited and
   were only a little early". Sets tone, rule and menace in one image.
2. ch1b.rpy:283-285, the voice under the pier: "The fourth time it says Sorin a little wrong… The fifth time it
   doesn't bother with her voice at all. / Pity." Horror by subtraction, and it plants the mimic rule.
3. ch1d.rpy:19-25, the children's game Gates: "Everybody shouts at eleven… that's how it really went." A clue the
   reader can solve, hidden in play. Also ch1d.rpy:53-54 "Not the hour. The lying afterward."

## Prose: 3 weakest
1. ch1c.rpy:196, "finding the light-switch" in a city lit by oil and gas: an anachronism that breaks the world.
2. ch1c.rpy:190, "That's the strange thing about fights: they're over so fast…": generic narrator comment right at
   the peak, where the reference stays inside the body. Same family: "like a coat slipping off a hook" used twice
   (prologue pro_let_go and ch1c.rpy:409), "short and surprised" laugh twice, Ione described nearly word for word
   twice (prologue vs ch1c.rpy:47-50).
3. ch1d.rpy:75-78 + ch1c.rpy:398, the statement and the Gazette say THREE men went into the canal; the fight
   (ch1c.rpy:153, 188) puts ONE in the water and has the other two walk away past the wardens, who take their names.

Other contradictions to fix (rubric 2): ch1b.rpy:67 "Twelve days in the cold room" vs ch1a.rpy:74 "FOURTH DROWNING
IN SIX NIGHTS"; ch1a.rpy:30 "a quarter past three" vs 03:12 everywhere else; Ruth's bell order (ch1a.rpy:123 ring
three times and stay, prologue "keep pulling", ch1d.rpy:86 "ring until your arm falls off") and ch1a.rpy:122 "From
tonight there'll be wardens" vs wardens already on the stairs in the prologue; boathook "bracket" (ch1d.rpy:75) vs
"corner by the door"; not-hungry branch (ch1b.rpy:201-226) pushes the pot away, then "chopsticks stop halfway to
the pot" and "takes the empty pot".

## Measured text (390x844, web)
Portrait letterboxes the 1280x720 stage to 390 px wide (scale 0.305). Dialogue glyph rows 5-6 px tall (line pitch
11 px), contrast ~7.0:1 (text 163 vs box 24). Quick menu ~3 px tall, contrast ~4.7:1. Smallest text: 3 px. Not
readable; the only help is a "turn your phone sideways" hint. Landscape (844x390) would give scale 0.54: dialogue
29 px → 15.7 px, quick menu 14 px → 7.6 px (still too small).

## Originality + licence audit
- Backgrounds 10/10 CC0 confirmed at source today (Commons API: Osanbashi, Cromer pier, Regent's Canal,
  Rijksmuseum print; Openverse API: rawpixel 3302235, 3306183, 5922980, 3304236, 5938099, 18984530).
- Music samples: VSCO2 CE CC0, VCSL CC0, Salamander piano CC-BY 3.0, all credited. SFX, sprites, cut-ins, UI: own.
- Fonts: Cormorant Garamond + IBM Plex under OFL, credited, but `game/fonts/` ships no OFL licence text (the OFL
  asks for it to travel with the fonts). SHOULD 5.
- Names/art: no Type-Moon name, term or look-alike found in the text; reference screenshots stay in gitignored
  `refs/`.

## QA (preliminary file, 12:17) folded in
S1 Lost & Found "Grid overfull" → MUST 3. S3 "Extras →" wording → SHOULD 5. S3 two untested branches → SHOULD 4.
S3 not-hungry continuity → SHOULD 1. S3 suspected Music Room stems bleeding into a new game → SHOULD 2.
QA's web play and its check.sh were still queued; whatever the final qa.md adds goes to the round 2 QA/LEAD.

## SOUND
`iter_01/sound.md` did not exist at minute 52 of this run. No sound package this round; carried to round 2
(SOUND 02 should cover loop seams, LUFS per cue, scenes without sound). Cues stay provisional until Parvez answers.

## MUST (max 3)
1. **Characters are drawn figures, not pawns.** Files: `tools/art/make_fig.py` (new), `game/images/sprites/*`,
   `game/images/cutins/*`, sprite defs in `game/systems/core.rpy`. Check: 0 strings "PLACEHOLDER" in any of the 10
   eval shots; Ione, Tamsin, Crane have >= 3 poses each, Ruth, Wren, Pell, Abena >= 2; the 3 Tallied are 3 different
   sprites; aligned at the feet, the mask overlap (IoU) of any two characters is < 0.75; in the dialogue shot the
   figure is 60-90 % of frame height with >= 20 px above the head.
2. **One gaslit city, with depth, and composed peaks.** Files: `game/images/bg/*` (SIDE), `game/images/fg/*` (new),
   SP1 + forecast in `game/script/prologue.rpy`, SP2 in `game/script/ch1c.rpy`. Check: 10/10 backgrounds have 0
   objects later than 1910 and the time of day the script says (table in `art_src/CREDITS_bg.md`); night scenes
   mean luminance 18-60 of 255; >= 4 foreground prop layers, used with their own pan speed in >= 6 scenes; SP1
   peak, SP2 peak and the forecast each show >= 3 layers and no face-on idle sprite; in a 5-second blind look at
   `forecast.png` a reader can name "a body" and "a figure with a lance" (LEAD checks).
3. **Nothing crashes, nothing overlaps, phones can read it.** Files: `game/systems/lostfound.rpy`,
   `game/screens.rpy`, `game/gui.rpy`, `game/systems/qa.rpy` (or where the marks live), `tools/check.sh`. Check:
   new qa marks `lostfound`, `musicroom`, `credits` each save a PNG with exit 0 and 0 "EXCEPTION" lines; 0
   overlapping text boxes in the ADV shot; no say window while a menu is up; at 844x390 dialogue >= 16 px and every
   other text >= 12 px rendered, contrast >= 4.5:1; at 390x844 a full-screen rotate card with text >= 16 px.

## SHOULD (max 5)
1. Continuity: fix the 6 contradictions listed above (`game/script/ch1a.rpy`, `ch1b.rpy`, `ch1c.rpy`, `ch1d.rpy`).
   Check: one number for men in the canal across fight/statement/Gazette; one count of days/nights; 03:12 only;
   `grep -c "light-switch" game/script/*.rpy` = 0.
2. Sound hygiene until SOUND reports: `$ fight_stop(0.5)` at `label start` (`game/script/prologue.rpy:20`).
   Check: Music Room track 4 → Start: 0 stem channels playing at the first line.
3. Prose trim: similes <= 5.0 per 1,000 words (now 7.0), "the way you" <= 8 (now 20), 0 repeated images, total
   words >= 17,000 by adding to the prologue (now 3,804) rather than padding.
4. Tests: AUTOPATHS for the 2 unplayed branches (prologue "Stay in the booth", ch1b option 3); every Ren'Py test
   launch under `timeout 180` so a hung mark cannot sit for hours. Check: 8 paths green, 0 processes left after
   check.sh.
5. Hygiene: OFL licence text for both font families in `game/fonts/`; no "Extras →" wording anywhere
   (`lostfound.rpy:61`, `options.rpy:34`); title menu text >= 26 px at contrast >= 7:1 (now 22 px, ~5:1). Check: `ls game/fonts/OFL*` = 2 files;
   `grep -rn "Extras" game/` = 0.
