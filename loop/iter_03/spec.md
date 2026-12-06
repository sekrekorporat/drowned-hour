# THE DROWNED HOUR — round 3 spec (written by LEAD 02, 6 Dec 2026)

Round 2 score 32/50 (`iter_02/eval.md`, delta +4, no hard fail). Theme of round 3: **a second night, seen from
close up, that opens on a phone.** Free routes only (CC0 / CC-BY / OFL / own procedural), S$0, no AI art, no GPU,
no paid service. Requester first: a `iter_03/haenemn_*.md` file or a new message from Parvez in the thread beats
this spec. Music cues stay provisional until he says keep/redo; his two asks are already on the waiting board: do
not ask again.

Read first: `iter_02/eval.md` (MUST/SHOULD), `iter_02/ref_compare.md` (what "finished" looks like and the 3 biggest
gaps), `iter_02/qa.md` (QA 02, the phone crash and 9 smaller finds), `iter_02/sound.md`.
Visual briefs: `iter_03/visual/`
- `pair_dialogue_bust.jpg`: the dialogue shot now (left) and the target framing (right). The right half is a
  diagram of SIZE and PLACEMENT, not the art bar: the bar is the numbers in Package 5.
- `cur_sp2_annotated.jpg`, `cur_forecast_annotated.jpg`, `cur_nvl_annotated.jpg`, `cur_skit_annotated.jpg`: what
  is wrong in those views today.
- Reference side-by-sides (local, never committed): `iter_02/ref/*.jpg`.

Story canon for Night 2: `plot_iterations.md` line 255 (plot v6) and `PLAN.md` §3 (rules), §6 row 2, §9 ★3, the
clue map and the bad-end table. Where PLAN.md §9 and plot v6 disagree on bad-end numbers, plot v6 wins:
**BE05 After Two, BE06 Punched, BE07 Too Early** (BE08 Waterlogged is not due this round).

Order for MAIN if time runs short: Package 1, then 2, then 3, then 4. A package that is not finished is listed in
`dev.md` with what is left; nothing half-wired is shipped (lint and every autoplay path stay green).

File ownership (no overlap): SIDE A owns `tools/art/*` except `tools/art/make_ui.py`, and `game/images/**`,
`art_src/**`. MAIN owns everything else, including `game/gui/**`, `tools/art/make_ui.py`, `CREDITS.md`, all
`.rpy` files and `tools/*.sh`. MAIN does not regenerate or edit images under `game/images/`; SIDE A does not edit
`.rpy` files or CREDITS.md. MAIN merges `side/03a` before its final check and pastes `art_src/CREDITS_art3.md`
into CREDITS.md. File names below are fixed so MAIN can write `image`/`show` lines before the art lands; if a file
is missing at merge, MAIN falls back to the round 2 sprite or background for that line and says so in dev.md.

---

## Package 1 (MAIN) — Phone menus never crash  [MUST 1]
Files: `game/gui/phone/**` (add `scrollbar/`, `slider/`, `bar/`, `button/check_*`, `button/radio_*`: copy from
`game/gui/` or point the small-variant styles at `gui/`), `game/screens.rpy` (~1562-1642 and the game-menu
frame/nav for the small variant), `game/systems/phone.rpy`, `game/systems/lostfound.rpy` (screen music_room),
`tools/web/rotate_hint.html`, `tools/check.sh`, `tools/release_web.sh`, `tools/webqa/*`.
- Cause (QA 02 S1, confirmed in code): phone.rpy forces the `small`/phone variants on touch, and `game/gui/phone/`
  only has textbox.png, nvl.png, overlay/ and button/choice_*. Any screen with a scrollbar, slider, bar, check or
  radio button raises "could not find image gui/phone/...". Screens hit: Lost & Found, Music Room, Credits,
  History, Preferences.
- QA 02 S2: on the phone game menu the screen title and the nav column overlap ("History" over "Save", "About"
  over "Return"), "empty slot" text about 6 px.
- New web check `tools/webqa/dh_menus.py` (or an option of dh_web.py): touch context 844x390, opens each of
  lostfound, musicroom, credits, preferences, history, save, load from the running game (qa marks or clicks), saves
  one shot each, exits 1 if the page shows "An exception" or the console logs EXCEPTION. `tools/release_web.sh`
  runs it against the local web build before publishing; check.sh keeps the native marks.
- Music Room: `on "hide"` (and Return) stops the 3 fight stems and resumes the title music (QA 02 S3).
- Rotate card: only when `orientation: portrait` and `max-width: 600px` (now 900 px: it also blocks 820x1180
  tablets and narrow desktop windows).
Acceptance (numbers): the menu check passes 7/7 on the shipped web build, 7 shots in `iter_03/shots/dev/web/`;
0 px overlap between the game-menu title and nav texts at 844x390; smallest rendered text on those 7 screens
>= 13 px; after Music Room -> play track 4 -> Return, 0 fight stems audible on the title (channel check in a qa
mark or log line); at 820x1180 the game shows, not the card.

## Package 2 (MAIN) — Night 2, "Settling"  [MUST 2]
Files: new `game/script/ch2a.rpy`, `ch2b.rpy`, `ch2c.rpy` (split as you like, prefix `ch2`), `game/script/skits.rpy`
(3 new skits), `game/systems/lostfound.rpy` (BADENDS + a small Almanac screen), `game/systems/core.rpy`
(AUTOPATHS, qa marks, timed-choice helper, new transforms, image statements), the end of `game/script/ch1c.rpy`
(the "END OF M1" card), `game/screens.rpy` (choice screen with an optional countdown bar), `tools/check.sh`,
`tools/qa_native.sh`.
Content, in play order (canon decides details; these are the beats that must be on the page):
1. Morning after. Third drowning in the Gazette with the map (clue 10 again). Tamsin. The choice to tell her about
   the forecast: with `tamsin_bond < 3` it is **BE07 Too Early** (rule: rash reckoning kills); with >= 3 a scene
   variant of >= 80 words.
2. The baker. Sorin settles his first echo (a drowned baker's last loaf): the first settling shown step by step,
   `settled` +1, its cost stated (`drowned` +1, one hour of his own memory named concretely).
3. Ione's rules. She explains the Unclocked (hours drunk through a bite, stopped watch, no footsteps, running
   water, a vessel only with a punched ticket, warm coins) and why she does not kill him now (the account would
   spill: a second High Water). **The first bite happens on the page here**: >= 150 words, before the chase, with
   the `bite` insert and a heartbeat; it changes `hunger` and costs Sorin something he can name.
   Almanac Page 1 "Echoes" and Page 2 "The Unclocked" unlock (each <= 120 words, readable from the game menu or
   the Lost & Found; the screen must open on a phone and is part of Package 1's check if it has a scrollbar).
4. 02:00. The oars. Looking at the water after two and following them is **BE05 After Two** (rule: don't look
   after two; the oarsman is Dace, not named yet).
5. Set piece 3, the canal chase (PLAN §9 ★3): >= 8 of the 12 planned shots. Ferry POV through the flooded arcades
   with 3 layers at different speeds (background >= 40 px/s, lamps >= 80 px/s, foreground arches >= 160 px/s);
   Crane leaps boat to boat (>= 2 arcs); Sorin steers the ferry as a moving bridge for Ione; **a timed choice,
   5 s, with a visible countdown bar** (timeout takes the stated default); an arch passes overhead as a black
   wipe; Crane lands on the old pre-flood bridge; the punch-ticket temptation: punching it is **BE06 Punched**
   (rule: the punch is an invitation). >= 10 camera ops in the set piece; every whip, cut-in, flash and shake has
   a sound within 2 lines (see Package 3). No new music cue is required: the chase may use the pier_fight stems in
   a new order. If you add a cue, post it once for Parvez in thread 38063 and add it to the waiting board.
6. End card "END OF NIGHT TWO · Next: Night Three, “The Gala”" replaces the M1 card as the last screen of the
   build. Night 1 still logs milestone "M1" where it does today so the 8 old paths keep their expectations.
Numbers:
- >= 7,000 new words in `ch2*.rpy` (lint total >= 23,000). No padding: every scene moves plot, a rule or a bond.
- >= 5 menus in Night 2; >= 2 of them read a stat set in Night 1 (`tamsin_bond`, `ione_trust`, `has_hook`,
  `took_warm_coin`, `hunger`) and change >= 80 words each. This is the "more complex" Parvez asked for: list each
  gate in dev.md with the variable and both outcomes.
- Clues 4, 8, 10, 15, 19 re-planted in Night 2 with `clue(n)` at the line; the clue check lists them.
- 3 bad ends with rule lines in BADENDS and a Wren skit each (>= 120 words, her voice, the rule stated once).
- Similes in the new text <= 5.0 per 1,000 words by `grep -ow "like\|as if\|as though"`; "the way you" <= 3.
- Pictures: the leads appear at bust size (Package 4/5) in every Night 2 ADV scene; >= 6 insert uses under NVL or
  narration in Night 2; the tidewarden, the baker and the oarsman have figures when they speak or act.
Tests: AUTOPATHS + check.sh expectations for `n2_main` (-> "N2"), `be05`, `be06`, `be07` (>= 12 paths in all);
qa marks `bite`, `sp3` (chase peak), `timed` (the countdown visible), `almanac`, `dialogue2` (a Night 2 bust
dialogue) added to `tools/qa_native.sh`. A `DH_START=ch2` switch in the QA harness that starts at Night 2 with
seeded stats is welcome (keeps the new paths under 60 s each).
Acceptance: lint green, 12/12 paths with their expected ending, 0 exceptions, the 5 new shots in
`iter_03/shots/dev/`, word and simile counts printed in dev.md, the web build plays from Start to the Night 2 end
card in one autoplay run.

## Package 3 (MAIN) — Sound package of SOUND 02, as written
Files: `game/audio/sfx/amb_rain_harbour.ogg`, `game/audio/music/pier_fight_str.ogg` (+ `music_src/render_m1.py`
gain), `game/systems/core.rpy` (channels, ~line 152), `game/screens.rpy` (Preferences sliders, ~line 819),
`game/options.rpy:52`, and the 16 script lines in problem 2.
1. **Rain level + own slider.** `ffmpeg -i amb_rain_harbour.ogg -af volume=-8.4dB` → -24 ±1 LUFS, keep 992,250 frames
   (loop). `renpy.music.register_channel("amb", "ambience", loop=True)`, add `bar value Preference("mixer ambience
   volume")` labelled "Ambience" under Sound in Preferences. Echo stays on "music".
   Check: amb_rain_harbour -24 ±1 LUFS; Preferences shows Music / Sound / Ambience and no Voice.
2. **Strings up.** Render (or `volume=+8dB` with a -1 dBTP limiter) pier_fight_str to -21 ±1 LUFS, frame count still
   2,565,818 (identical to perc/lead). Check: 3-stem mix at 0.85/0.8/0.9 has str within 8 dB of the lead; seams.py
   seam_jump ≤ p999_step on the new file.
3. **Sound every staged hit.** whips prologue.rpy:144, :252, ch1d.rpy:17 → `play sound "audio/sfx/whoosh.ogg"`;
   cut-ins prologue.rpy:232, :412, ch1b.rpy:108, ch1c.rpy:62 → `play sound "audio/sfx/line.ogg" volume 0.6`;
   flashes prologue.rpy:233, :277, ch1b.rpy:271, ch1c.rpy:41, :168 → `play sound "audio/sfx/impact.ogg"`
   (prologue:233 may share the cut-in's sound at :232); pulse prologue.rpy:288 → `play sound "audio/sfx/heartbeat.ogg"`;
   shakes ch1c.rpy:92, :204, :430 → `play sound "audio/sfx/boom.ogg" volume 0.5` (this puts boom.ogg to use).
   Every NEW whip/cut-in/flash/shake written for Night 2 gets a sound within 2 lines too.
   Check: `python3 /work/vn/loop/iter_02/sound_work/hits.py` (point D at the build checkout) → 0 unsounded apart
   from the 2 prose lines.
4. **UI + voice.** `define config.has_voice = False`; `style choice_button: activate_sound "audio/sfx/paper.ogg"`
   (and the title-menu buttons). Check: grep shows both; choosing an option plays paper.ogg once.
Acceptance: tools/check.sh ALL OK; the 3 checks above pass.
Added by LEAD 02 to this package: hits.py lives in `iter_02/sound_work/` (local, not in git); copy it to
`tools/sound/hits.py` so SOUND 03 and check.sh can run it on Night 2 as well. Target after Night 2 is written:
0 unsounded staged hits in `ch2*.rpy`.

## Package 4 (MAIN) — Closer camera wired in, staging and text fixes  [MUST 3, wiring half; SHOULD 2-4]
Files: `game/systems/core.rpy` (image statements, transforms, clock screen), `game/screens.rpy` (say window,
choice screen), `game/gui.rpy`, `game/gui/**` + `tools/art/make_ui.py` (text box art), `game/systems/lostfound.rpy`
(`label badend`), `game/script/prologue.rpy`, `ch1a-d.rpy`, `game/options.rpy` (title subtitle).
1. Bust figures: `image ione bust = "images/bust/ione.png"` and so on for the 10 files of Package 5; transforms
   `bust_left` (xalign 0.22) and `bust_right` (xalign 0.78), bottom edge on the top of the text box, zoom chosen
   so the head (chin to crown) is 150-230 px at 1280x720. Used for every ADV line of Ione, Tamsin, Crane, Ruth and
   Wren in Night 2 and the skits, and in Night 1 at least in: the barge breakfast (ch1b), the gantry hunger scene
   (ch1c.rpy:300-312), Ruth's statement (ch1d), SP1 at "Thank you. For waiting." (prologue). Full-length sprites
   stay for far shots and action.
2. Inserts: `image insert <name> = "images/inserts/<name>.jpg"`, shown full frame under NVL/narration with a
   darkening layer at 35-55 % and a 0.4 s dissolve. >= 10 uses in all (>= 6 in Night 2, >= 4 in Night 1: the warm
   coin, the stopped watch, the bell rope, the cuff marks).
3. Close cuts: SP2 shows `insert sp2_eyes_streak` and `insert sp2_barb_wrist` for 0.6-1.2 s each inside the fight
   (ch1c.rpy:152-186), each with a sound; SP1 shows `insert sp1_crane_close` once. `crane_far` (ch1c.rpy:80, :112)
   moves to x 0.10-0.18 or is hidden while `ione lunge` is on screen: 0 px overlap of the two figures at mark `sp2`.
4. Text box: height <= 150 px at 1280x720 with the top 40 px fading to alpha 0 (no hard rule through the figure);
   dialogue text size and contrast unchanged (>= 29 px source, >= 7:1). Phone: quick menu >= 12 px rendered and
   >= 6 px clear of any rule.
5. Choices and clock (QA 02 S3): when a menu opens with a figure on screen the buttons do not cover its head
   (move the band or the figure: 0 buttons over a head in all menus, old and new); the clock is hidden in bad-end
   and dawn scenes, shown again after "Try again from the last choice", and never over the departure board header.
6. Text and picture agree: prologue.rpy:114/117 one order, given once; prologue.rpy:100 the time the clock shows;
   ch1b.rpy:206 two branch lines instead of "(or shoved aside)"; ch1c.rpy:392-403 either the scene moves to the
   booth or the text stays on the pier, and `forecast_far` is on screen when the text names Ione with the lance.
   Night 1 similes from 98 to <= 80 (`grep -ow "like\|as if\|as though" game/script/prologue.rpy ch1*.rpy`), by
   cutting the weaker of two in a paragraph, not by rewording to "as".
7. Title subtitle "a Pier Nine story" (no build wording); the menu panel fades out to the right instead of
   ending in a hard line.
Acceptance: shots `dialogue`, `dialogue2`, `skit`, `sp1`, `sp2`, `nvl` retaken; head height measured on
`dialogue` and `dialogue2` >= 150 px (print it in dev.md); text box <= 150 px; the 4 greps for item 6 quoted in
dev.md; check.sh ALL OK.

## Package 5 (SIDE A) — Faces and close-ups: the art kit  [MUST 3, art half; SHOULD 5]
Files (SIDE A only): `tools/art/make_bust.py`, `tools/art/make_inserts.py` (new), `tools/art/make_fig.py`,
`tools/art/make_fig_scenes.py`, `tools/art/bg_fetch3.py` (new), `tools/art/bg_grade.sh`, `game/images/bust/*`,
`game/images/inserts/*`, `game/images/bg/*` (new files only), `game/images/sprites/*` (new files only),
`game/images/fx/forecast_comp.png`, `game/images/fx/forecast_far.png`, `art_src/CREDITS_art3.md`,
`art_src/sheet3_bust.jpg`, `art_src/sheet3_inserts.jpg`, `art_src/sheet3_bg.jpg`. No `.rpy`, no CREDITS.md.
Art direction stays lamplit paper-cut (round 2 spec, paragraph "Art direction"), but **closer and rounder**: the
round 2 figures read as rectangles with dot eyes. Outlines are built from curves (shoulders, hair, hat brims,
jaw), eyes are drawn like the round 2 cut-in `cutins/ione_eyes.png` (lid, iris, pupil, one light), plus a brow
and a mouth line per expression. Still own procedural drawing, no AI, no traced art.
Do them in this order; stop where the time box ends and say in `side_a.md` what is left:
1. **Busts** (transparent PNG, canvas 800x900, figure from the crown to the waist, cut flat at the bottom edge;
   head chin-to-crown >= 300 px in the source; warm rim on one side, cool on the other; <= 3 accents):
   `ione.png`, `ione_hungry.png` (teeth just visible, iris brighter), `tamsin.png`, `tamsin_grin.png`,
   `crane.png` (hat brim shadow over the eyes, lower face lit, grey), `crane_smile.png`, `ruth.png`,
   `ruth_stern.png`. Then `wren.png`, `wren_delight.png`.
2. **Night 2 inserts and close cuts** (1280x720, opaque JPG q88, <= 300 KB each; the subject fills >= 40 % of the
   frame height; same palette): `bite.jpg` (a wrist turned up, two marks, a mouth or two long teeth at the edge of
   the frame; no gore), `loaf.jpg` (the baker's last loaf on a peel, flour, water at the sill), `tiller.jpg` (two
   hands on the ferry tiller, rain), `almanac_page.jpg` (a ruled page, a column of tide times, an ink blot),
   `sp2_eyes_streak.jpg` (Ione's eyes, one lance-light streak across the full width), `sp2_barb_wrist.jpg`,
   `sp1_crane_close.jpg` (hat brim, lit jaw, a gloved hand holding the ticket punch).
3. **Night 2 backgrounds** (each `<name>.jpg` 1280x720 + `<name>_wide.jpg` at the size of the existing wide files;
   source made before 1910, CC0 / open access stated in the holding institution's own record, as in round 2;
   graded with bg_grade.sh to the night palette, mean luminance 18-60; 0 objects later than 1910):
   `bakery.jpg` (a shop or bakehouse interior, or a lower-ward street door), `arcades.jpg` (a canal under arches
   or a colonnade over water, night), `old_bridge.jpg` (a stone bridge over a canal, night).
4. **Night 1 inserts**: `coin_palm.jpg`, `watch_stopped.jpg`, `bell_rope.jpg`, `cuff_marks.jpg`, `punch.jpg`,
   `lance_barb.jpg`, `noodle_bowl.jpg`, `gazette.jpg`.
5. **Figures for far shots** (round 2 sprite format, height like `crane.png`): `tidewarden.png` (oilskin cape,
   lantern on a pole), `baker.png` (apron, peel; the echo), `dace.png` (tar-black oilskin, two oars),
   `crane_leap.png` (coat flying, one knee up).
6. **Forecast redraw** (same file names and sizes): the body lies ON the boards in the lower third, limbs at
   rest; the standing figure holds the lance at an angle with shaft and barb inside the frame (no line to the top
   edge); Bollard Nine is a squat iron post with a cross-pin and a painted 9. See `cur_forecast_annotated.jpg`.
Checks SIDE A runs itself: `tools/art/bust_check.py` prints per bust the head height (>= 300 px), the count of
separate face marks (>= 5: 2 eyes, 2 brows, 1 mouth) and the pairwise mask IoU of the neutral busts of the 4
leads (< 0.80); every insert's subject bounding box >= 40 % of frame height; `identify` sizes; no file > 1 MB.
SIDE A looks at its three contact sheets (`view_image`) before saying READY and redraws anything that reads as a
rectangle, a robot or a mannequin.
`art_src/CREDITS_art3.md`: one line for the own-drawn groups (busts, inserts, figures: own work, tools/art) and
a table row per new background (title, artist, year, institution, record URL, licence as stated there, "modern
objects: 0").
Acceptance: items 1-3 complete = READY (first line of `iter_03/side_a.md`: READY / NOT READY, then the list of
files delivered and missing); bust_check output pasted; 3 background rows with CC0/open-access records that
answer today; lint only (no script changes); branch `side/03a` pushed.

---

## What the judges will look at in round 3
- LEAD 03: the same 8 fixed views + `bite`, `sp3`, `timed`, `almanac`, `dialogue2`; head height on the two
  dialogue shots; the phone menu check on the pushed build; a full read of `ch2*.rpy`; word, simile and clue
  counts; licence records of the 3 new backgrounds.
- QA 03: `iter_03/qa_brief.md`.
- SOUND 03: `iter_02/sound.md`, section "For SOUND 03".
Score to beat: 32. The rubric lines with the most room: 7 Visual (2), 8 UI (2), 5 Bad ends (3), 3 Staging (3).
