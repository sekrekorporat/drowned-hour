# THE DROWNED HOUR — round 2 spec (written by LEAD 01, 6 Dec 2026)

Round 1 score 28/50 (`iter_01/eval.md`). Theme of round 2: **make the picture worthy of the text.** No new story
content this round except the fixes listed. Free routes only (CC0 / own procedural), S$0, no AI art, no GPU.
Requester first: a `iter_02/haenemn_*.md` file or a new message from Parvez in the thread beats this spec.

Visual briefs (read before touching art): `iter_02/visual/`
- `pair_dialogue.jpg`: current dialogue shot with notes (left) and the direction sketch (right).
- `target_dialogue_mock.jpg`: direction sketch only. It is a 10-minute sketch, not the quality bar: the bar is the
  numbers below. What it fixes: dark paper-cut figure, warm rim light on the lamp side, cool rim on the other,
  brass accents, a blurred foreground lamp post, night-graded period background, one name plate, no stray labels.
- `cur_sp1_annotated.jpg`, `cur_sp2_annotated.jpg`, `cur_forecast_annotated.jpg`: what is wrong at the peaks.
- Reference side-by-sides (what "finished" looks like): `iter_01/ref/*.jpg`, gaps in `iter_01/ref_compare.md`.

Art direction in one paragraph (both builders follow it): **lamplit paper-cut.** Characters are near-black
blue silhouettes (#0d141c ± 10) cut with real anatomy and costume outlines, lit by a 3-6 px warm rim (#eeb25a) on
the side of the nearest lamp and a 2-3 px cool rim (#5a96aa at 45 %) on the other, with at most 3 brass or colour
accents per character (eyes, buttons, the thing that identifies them). No faces drawn beyond eyes and, for
expressions, a brow or mouth line. Backgrounds are period paintings or prints graded to night blue-green with warm
lamps. Foreground props are black shapes, blurred 2 px, that slide faster than the background.

---

## Package 1 (MAIN) — Figures: every character is a drawn figure with poses  [MUST 1]
Files: `tools/art/make_fig.py` (new; do not extend `silhouette()` in make_proc.py, replace its use),
`game/images/sprites/*`, `game/images/cutins/*`, image/sprite definitions and layered-image code in
`game/systems/core.rpy`, the `show <character>` lines in `game/script/*.rpy`.
- Source size 900 px tall minimum (figure, not canvas), drawn at 3x and downsampled (no jagged edges).
- Each character has a silhouette you can name with the label covered: Ione (long ferry coat, bob, whaler's lance
  with a readable barb, 8 ft = taller than she is), Tamsin (scarf, satchel, cap), Crane (grey greatcoat, hat,
  cane or gloves, the only GREY figure in the game), Ruth (sou'wester, notebook), Wren (lantern, oversized coat),
  Pell (watch chain), Abena (apron, ladle), Pim (child proportions: head 1/5 of height), Linus (hat as advertised).
- Poses: Ione >= 3 (idle, guard with lance levelled, lunge/landing), Tamsin >= 3 (idle, leaning in, arms crossed),
  Crane >= 3 (idle, hand extended palm up, hat tipped), Ruth, Wren, Pell, Abena >= 2 each. Wren's 2 are
  expressions for the skits (deadpan, delighted).
- The 3 Tallied are 3 different figures (courier with satchel, cabman with whip, constable with cape/helmet), each
  with the wrist mark as the only accent.
- Cut-ins (7 existing) redrawn in the same style at 1280x240 minimum, no text labels inside them.
- Remove every "PLACEHOLDER" label from sprites and the "art: PLACEHOLDER" corner label. Credit line for art goes
  in CREDITS.md and the About screen only.
Acceptance (numbers):
- `grep -rn "PLACEHOLDER" game/ tools/art/make_fig.py` = 0 hits; 0 such strings visible in the 13 eval shots.
- Pose count per character as above (`ls game/images/sprites | wc -l` >= 26).
- A script `tools/art/fig_check.py` prints, for every pair of characters (idle pose, aligned at the feet, same
  height), mask IoU; all pairs < 0.75; and for every sprite the count of connected interior detail shapes >= 8.
- Dialogue shot: figure 60-90 % of frame height, >= 20 px clear above the head, feet hidden by the text box only.

## Package 2 (MAIN) — Depth and composed peaks  [MUST 2, staging half]
Files: `game/images/fg/*` (new, MAIN draws them in make_fig.py), SP1 + forecast in `game/script/prologue.rpy`,
SP2 in `game/script/ch1c.rpy`, transforms in `game/systems/core.rpy`, `game/images/fx/*`.
- >= 4 foreground prop layers, transparent PNG 2560x720: `fg_lamp_rail` (lamp post + quay railing), `fg_bollards`,
  `fg_gantry_iron` (diagonal girders), `fg_booth_window` (window frame with rain), drawn black, blurred 2 px.
  Used in >= 6 scenes with a pan speed 1.5-2.5x the background's (new transform `fgpan`).
- Rain in front of the figure and behind it (2 layers) in every outdoor night scene; lamp glow as an additive layer.
- SP1 peak (prologue.rpy around line 267, mark `sp1`): Crane on a punt under his own lamp, three-quarter view, hand
  extended pose, low camera (figure top at <= 15 % of frame height), water line + reflection layer, fg bollards.
  Name plate readable (ticket plate like every other speaker). Add >= 2 shakes or pulses and 1 slow push in SP1.
- SP2 peak (ch1c.rpy around line 167, mark `sp2`): Ione in lunge/guard pose, lance crossing the frame on a diagonal
  >= 600 px long and >= 6 px thick, one Tallied mid-fall, gantry iron in the foreground, on the pier/gantry night
  background. Her head is inside the frame.
- Forecast (mark `forecast`): one composed image: the body by Bollard Nine (lying figure, Sorin's coat = the
  ferry-clerk silhouette), the woman with the lance standing over it in the far plane, desaturated with one red
  accent. No ghost rectangle. A reader names "a body" and "a figure with a lance" in 5 seconds.
- Planned shots from PLAN §9 still missing: add at least 2 of (ferry lamps parallax, diagonal split screen, water
  spray particles, stems collapsing to solo cello after the fight).
Acceptance: shots `sp1`, `sp2`, `forecast` each show >= 3 separately moving layers (list them in the build notes with
their speeds); 0 face-on idle sprites in those 3 shots; SP1 camera/shake ops >= 9 (now 5 + 0); `sp2` head fully in
frame; lint and all autoplay paths green.

## Package 3 (MAIN) — Nothing crashes, nothing overlaps, phones can read it  [MUST 3]
Files: `game/systems/lostfound.rpy`, `game/screens.rpy`, `game/gui.rpy`, `game/options.rpy`,
`game/systems/core.rpy` (qa harness), `tools/check.sh`, `tools/qa_native.sh`, web shell/JS if the rotate card lives
there.
- Lost & Found: 29 entries in a `grid 2 14` raises "Grid overfull" (lostfound.rpy:82). Use a vbox/viewport or
  `grid 2 15` with `allow_underfull True`; header counts what the list shows; "M1" is not an ending (move it out or
  count it honestly). Scrolls with wheel, drag and keys.
- New qa marks that open and shoot `lostfound`, `musicroom`, `credits` from the title (with 2 endings unlocked in
  the test persistent) and are part of check.sh, so a crash in any menu screen fails the build.
- ADV box: one text per place. The ticket strip "PIER NINE · NIGHT FERRY · ADMIT ONE" either gets contrast >= 3:1
  as decoration clear of other text or goes; no label under the box.
- No say window while a choice menu is up. Choice buttons >= 64 px tall, >= 600 px wide, text >= 30 px.
- Phone: confirm whether the `small` variant is active in the web build on a touch device (it looks inactive:
  quick menu renders ~3 px at 390 wide). Force it on touch/narrow screens. Landscape 844x390: dialogue >= 16 px
  rendered (source >= 30 px), every other text >= 12 px rendered (source >= 23 px), contrast >= 4.5:1. Portrait
  390x844: a full-screen rotate card, text >= 16 px, instead of a 219 px-high unreadable stage.
- `$ fight_stop(0.5)` at `label start`. Remove "Extras →" wording (`lostfound.rpy:61`, `options.rpy:34`). Title
  menu text >= 26 px at contrast >= 7:1 (now 22 px #888, ~5:1); departure board on the title not cropped.
- Every Ren'Py test launch in check.sh / qa_native.sh runs under `timeout 180` (a QA process hung 1 h 53 min on the
  `ending` mark in the M1 build).
Acceptance: check.sh green including the 3 new marks, 0 "EXCEPTION" lines in any log; web shots at 844x390 and
390x844 added to the shot set, measured text heights written in the build notes; `grep -rn "Extras" game/` = 0;
`pgrep -f renpy` empty after check.sh.

## Package 4 (MAIN) — Continuity and prose fixes  [SHOULD 1, 3, 4]
Files: `game/script/prologue.rpy`, `ch1a.rpy`, `ch1b.rpy`, `ch1c.rpy`, `ch1d.rpy`, AUTOPATHS in
`game/systems/core.rpy`.
- One truth for the fight's aftermath: either three men go into the canal on the page (ch1c.rpy:153-188) or the
  statement (ch1d.rpy:75-78) and the Gazette (ch1c.rpy:398) say one. If Sorin is lying to Ruth on purpose, the
  narration must say so in that line.
- ch1b.rpy:67 "Twelve days" vs ch1a.rpy:74 "SIX NIGHTS": one count. ch1a.rpy:30 "a quarter past three" → 03:12.
- Ruth's bell order identical in ch1a.rpy:123, the prologue and ch1d.rpy:86; ch1a.rpy:122 wardens "from tonight" vs
  already walking in the prologue. Boathook: bracket or corner, one of them.
- ch1b.rpy:201-226 not-hungry branch: no chopsticks, no empty pot.
- ch1c.rpy:196 "light-switch" → a period image. ch1c.rpy:190 generic line cut or made physical. Repeated images
  ("coat slipping off a hook" x2, "short and surprised" x2, Ione's description x2): keep the better one each.
- Similes from 7.0 to <= 5.0 per 1,000 words; "the way you" from 20 to <= 8. Do not pad: total words stay
  >= 16,000 and may grow to 17,000 only by a real scene in the prologue.
- AUTOPATHS + expectations for prologue "Stay in the booth." and ch1b option 3.
Acceptance: the greps in eval.md SHOULD 1 pass; `tools/wordcount` (or lint) >= 16,000; 8 autoplay paths green.

## Package 5 (SIDE A) — One gaslit city: period backgrounds  [MUST 2, world half] + font licences [SHOULD 5]
Files (SIDE A only; MAIN does not touch them): `game/images/bg/*.jpg` (same file names, drop-in),
`tools/art/bg_fetch2.py`, `tools/art/bg_grade.sh` (new; leave bg_paint.sh alone), `art_src/CREDITS_bg.md` (new),
`art_src/bg_sheet2.jpg`, `game/fonts/OFL-CormorantGaramond.txt`, `game/fonts/OFL-IBMPlex.txt`.
MAIN pastes `art_src/CREDITS_bg.md` into CREDITS.md at merge; SIDE A does not edit CREDITS.md, core.rpy or scripts.
- Replace these 7 (modern objects or wrong time of day today): `office` (office chair + table), `street_rain`
  (traffic lights, cars), `pier_nine` (steel tug with radar, dusk), `gantry` (daytime container cranes),
  `harbour_night` (modern skyline), `pier_blue` (modern pier), `barge_morning` (park with benches). Keep
  `canal_night`, `high_water`, `quay_day`, `booth` and regrade them only if the set needs it.
- Sources: paintings, prints or photographs made before 1910, from institutions that publish them as CC0 / open
  access in their own record (Rijksmuseum, Art Institute of Chicago API `is_public_domain`, Cleveland Museum of Art
  open access `cc0`, National Gallery of Art, Smithsonian Open Access, The Met Open Access). A Wikimedia "PD-Art"
  tag alone is not enough: the holding institution's record must say CC0/open access. Leads checked by LEAD today:
  AIC 56905 (Whistler, Nocturne: Blue and Gold, Southampton Water, 1872, public domain), AIC 81574 (Whistler, Grey
  and Silver: Old Battersea Reach), AIC 13137 (Whistler, Black Lion Wharf, etching, good for `office`/print
  inserts), CMA 140428 (Greaves, Gray and Silver: A Nocturne, CC0). Look for: Thames/Amsterdam/Venice nocturnes,
  wharves, warehouse interiors, rainy gaslit streets, coal staithes and gantries, moored barges at dawn.
- Each output: `<name>.jpg` 1280x720 and `<name>_wide.jpg` at the current wide size (check with `identify`), from a
  source >= 1920 px wide, graded by one script to one palette: night scenes mean luminance 18-60 of 255, hue
  centred blue-green, lamps kept warm; `barge_morning` and `quay_day` may be 70-140. Painterly grain is welcome;
  no visible JPEG blocks, no museum frame or signature in view.
- `art_src/CREDITS_bg.md`: a table per file: title, artist, year, institution, record URL, licence as stated there,
  and "modern objects: 0" after looking at the full-size image.
- Two OFL licence texts (from the font projects' own repositories) next to the fonts.
Acceptance: 10/10 backgrounds with 0 objects later than 1910 and the time of day the script uses them for; 7 new
rows in CREDITS_bg.md, each licence line CC0/open access with a working URL; `identify` sizes match the old files;
night luminance in range (print the 10 means in side_a.md); `art_src/bg_sheet2.jpg` contact sheet of all 10;
`ls game/fonts/OFL*` = 2. Tests: lint only (no script changes). First line of `iter_02/side_a.md` READY/NOT READY.

---

## Package 6 (MAIN, after Package 3) — Sound fixes from SOUND 01  [added by SOUND 01 at 13:00; ~20 min]
SOUND 01 measured the shipped files (`iter_01/sound.md`). This is a re-render + mix fix of EXISTING cues, not new music,
so the "no new music" line below still holds; the notes, melodies and instruments stay the same for Parvez's review.
Files (MAIN only): `music_src/render_m1.py`, `game/audio/music/*.ogg`, `game/audio/sfx/clang.ogg`, `game/audio/sfx/amb_water.ogg`.
1. **Fight percussion is silent.** `pier_fight()` sends frame-drum notes 48/52/55, but VCSL `Frame Drum.sfz` only maps
   keys 60-65 (transpose 0), so the "perc" stem is 4 timpani hits per 58 s loop (-39.1 LUFS, 24 of 32 bars below
   -68 dBFS, last 12.7 s silent). Remap to keys 60 (beats 1, 2.5), 64 (beat 3 accent), 62 (beats 4, 4.5), fill 65;
   keep the timpani, and raise the drum: `(perc,"frame_drum",6)` in the mix call (SOUND tested the remap: at gain 0
   the stem lands at -28.7 LUFS, 12 dB under the lead; prototype `iter_01/sound_work/proto_perc.py`).
   Check: re-rendered `pier_fight_perc.ogg` alone >= -24 LUFS and within 8 dB of `pier_fight_lead.ogg`; every one
   of the 32 bars has RMS > -45 dBFS.
2. **Loops restart audibly.** `write()` crossfades only 40 ms, and the cues end on a fade: last 0.5 s vs first 0.5 s =
   main_theme -33.1/-18.3 dB, booth_night -27.9/-13.5, echo_layer -18.0/-27.8. The 3 fight stems get no crossfade at all
   (lead stem: 0.096 sample jump at the seam vs 0.054 normal). Render one extra bar and fold that tail over the head with
   a 1.5 s equal-power crossfade for every cue that loops (all except bad_end, sting_count); stems get the same fold
   with identical lengths so they stay in sync. amb_water.ogg: 50 ms crossfade (seam jump 0.065 vs 0.021 normal).
   Check: `python3 /work/vn/loop/iter_01/sound_work/seams.py <files>` -> |last500 - first500| <= 3 dB and seam_jump
   <= p999_step for every looping file; the 3 stems keep identical frame counts.
3. **Levels.** Normalise every music file to -16 +-1 LUFS integrated, true peak <= -1.0 dBTP (now -13.3 to -17.4;
   sting_count -13.3, bad_end -14.5 are the loudest). clang.ogg peaks at +0.3 dBTP (clips): limit to -1.0 dBTP.
   amb_rain_harbour.ogg is -15.6 LUFS on the music mixer at volume 1.0, i.e. LOUDER than booth_night (-17.4) under
   it in the prologue: bring the file to -24 LUFS (amb_water -21.2 is fine at its 0.5-0.7 volumes).
   Check: `ffmpeg -i F -af ebur128=peak=true -f null -` on every music file, clang.ogg and amb_rain_harbour.ogg.
4. **Staged hits with no sound (only if time is left after 1-3).** 10 of 26 camera whips / cut-ins / flashes have no
   sound within 2 lines: whips prologue.rpy:141, :246, ch1d.rpy:17 -> `play sound "audio/sfx/whoosh.ogg"`; cut-ins
   prologue.rpy:226, :382, ch1b.rpy:109, ch1c.rpy:49, :64 -> `play sting "audio/music/sting_count.ogg"` is too long,
   so use `play sound "audio/sfx/line.ogg" volume 0.6`; flashes prologue.rpy:201, ch1b.rpy:272, ch1c.rpy:32 ->
   `impact.ogg`. `boom.ogg` ships but is never played: use it or delete it. Check: the ±2-line scan in
   `iter_01/sound.md` reports 0 unsounded beats.
Acceptance for the package: tools/check.sh ALL OK; Music Room track 4 plays drums audibly in the first 2 s.

## Order and merge
MAIN: Package 3 first (crash, 20 min), then 6 (sound, 20 min), then 1, 2, 4. MAIN merges `side/02a` when `side_a.md` says READY (file sets
do not overlap), pastes the credits table, re-runs check.sh, deploys. If SIDE A is NOT READY, MAIN ships its own
packages and says so; the old backgrounds stay one more round.

## Not this round
New story content (Night 2), flowchart, Almanac Pages, new music. Music cues stay provisional until Parvez answers
keep/redo (already asked; do not ask again). SOUND 01's file arrived after the LEAD's cut-off (`iter_01/sound.md`); its fix is Package 6. SOUND 02 re-measures
seams, loudness and silent scenes for the whole M1.

## Roadmap inside the 6-round cap
2 look + staging (this) · 3 Night 2 part 1 with the first bite on the page · 4 Night 2/3 + flowchart ·
5 gap lists, QA sweep, accessibility · 6 final report.
