SOUND: 41/50 (delta +1) — all of SOUND 03's package landed (room tone + chandler's bell, whoosh -16.9, chase opens on drums, Music Room -16.3, bite off the booth loop) and "Try again" now brings the sound back, but Night 3 adds no music of its own (the gala "band, strings and a harp" plays the title theme, 5 of Night 3's 7 music starts are main_theme), and 5 effect files peak at -0.4…-0.8 dBTP so heartbeat/impact over a bed reach 0 dBFS

SOUND 04 (Opus/high, 7 Dec 01:26–02:05). Judged: origin/main 5e2e42e (game content = gh-pages 8efd5f6 + 30e8f10, which
changes only the retry clock; no audio change after 8efd5f6), clean worktree /work/vn-wt/meval04. Static measurement
plus offline mixes at the script's volumes (no in-engine capture: the heavy queue had LEAD/QA 04 and LANEBREAK in it).
Tools: ffmpeg ebur128 (integrated LUFS, true peak), `sound_work/seams.py`, **new `sound_work/walk.py`** (label-graph
walk: follows jumps, menu branches, `call badend` → skit; replaces the file-order silence.py and its artefacts),
`tools/sound/hits.py`, `sound_work/audition.py` (clips). Audio changed since round 3 (`git diff 4030a9e HEAD --
game/audio`): new amb_room, amb_gala, bell_far_089/075/067; whoosh re-levelled. The other 30 files are unchanged.
Music verdict: Parvez's keep/redo on the M1 set (msg 38405, board a5db) and on track 4 r3 (msg 38656, board 5264) are
still open and beat this score. No music file changed this round, so nothing was posted for him.

## Package 3 (round 4) check
| item | result |
|---|---|
| 1 room tone + bell | 🟩 amb_room -30.0 LUFS / -17.6 dBTP, 30.0 s, seam 0.0001 ≤ p99.9 0.0025; ch1d.rpy:43/59, ch2a.rpy:20/24 (bell 0.6). The graph walk finds 0 silent lines in ch1_day and Night 2's wake-up (were 17). Builder deviation (loudnorm TP=-12 out of range → numpy loop) is fine |
| 2 whoosh | 🟩 -16.9 LUFS / -6.5 dBTP, 0.80 s (was -11.3 / -0.9). Now 16 uses, sits with the other hits |
| 3 chase + Music Room | 🟩 ch2c.rpy:60 `stem("perc", 0.6, 0.3)` right after fight_start (:59): the chase opens on drums. Music Room stems 0.85: -16.3 LUFS (dev.md), in line with the cues |
| 4 bite music | 🟨 fallback done: ch2b.rpy:142-143 booth_night out, echo_layer 0.4 in, stopped at :232. Not the "Fresh" cue (PLAN §8); the bite is now quiet and strange instead of "booth chat", which is right, but Ione still has no theme |
| extra | 🟩 retry restores music/amb/echo/stems: check.sh `RETRY BE01…BE11 OK`, 11/11 (check_reship.log). 🟩 amb_gala -28.0 / -17.5 dBTP, seam 0.005 ≤ 0.0078. 🟩 Bell Stair: 4 descending bells (1.0/0.89/0.75/0.67) as separate files, 4.0 s each, tails faded to -45…-49 dB (no cut), then 2.0 s of silence and the soft bell at 0.3 |

## Top 3 problems
1. **Night 3 has no music of its own, and the gala contradicts its own text.** Night 3's 7 music starts: main_theme 5
   (chapter card ch3a.rpy:16, gala entrance ch3b.rpy:109, "the band starts" ch3b.rpy:144, split ch3c.rpy:308, end card
   ch3c.rpy:362), noodle_barge 1 (ch3a.rpy:86), booth_night 1 (ch3c.rpy:27). Whole build: main_theme 9 starts,
   booth_night 9, noodle_barge 4. ch3b.rpy:146 says "the band starts a slow set, strings and a harp, and the two
   currents of the crowd fall into step with it", and what plays is the title theme (piano + low strings) restarted
   from bar 1, 35 lines after it last started at :109 and was faded out at :133. PLAN §8 lists `gala_quadrille`
   (Exchange) for exactly this; dev.md says it is not written. Also ch3c.rpy:360-362 fades main_theme out and
   restarts the same file 0 s later for the end card (an audible restart).
2. **Effect peaks: 5 files at -0.4…-0.8 dBTP, so hits over a bed touch 0 dBFS.** heartbeat -0.4, splash -0.5,
   steps_boards -0.6, impact -0.8, drawer -0.8 dBTP (unchanged files: round 3's "28/28 ≤ -0.9 dBTP" was wrong; the
   true-peak column was misread). heartbeat plays at volume 1.0 in 10 of 14 calls, impact in 15 of 15. Offline
   mix of the bite (rain 1.0 + echo_layer 0.4 + heartbeat 1.0): sample peak -0.2 dBFS; round 3's version of the same
   moment (booth_night 0.55) +0.2 dBFS, i.e. clipped. Ren'Py sums channels with no limiter.
3. **Small mix/silence leftovers.** (a) ch2a.rpy:340-346 (ch2_baker_settled, 5 lines) are silent: the amb was stopped
   at :322 and echo_layer fades at :339, while the text says "nothing on the towpath but rain and the lamp". These
   are the only unintended silent lines left: graph walk 11 silent of 1,833 say-lines reached, the other 6 are the
   be01 coda (by design). (b) The clock bell at ch3b.rpy:178 plays bell_far at 1.0 (peak -3.0 dBTP, first 0.5 s
   -11 dB RMS) over main_theme 0.5 + amb_gala 0.6 (about -22 LUFS): ~11 dB over the bed (clip E). It is a
   strike, so loud is fine, but 0.7 keeps it from jumping out of the speakers on phones.

## Measurements (integrated LUFS / true peak dBTP)
New/changed: amb_room -30.0 / -17.6 (30.0 s) · amb_gala -28.0 / -17.5 (30.0 s) · whoosh -16.9 / -6.5 (0.80 s) ·
bell_far_089 -15.2 / -3.0 · bell_far_075 -14.7 / -3.1 · bell_far_067 -14.4 / -3.2 (4.0 s each; bell_far -16.6 / -3.0 over 10.5 s).
Unchanged: full cues -15.9…-16.0; pier_fight lead -17.3 / str -21.0 / perc -21.9; amb_rain -24.3, amb_water -21.2;
SFX -13.5 (coin) … -24.5 (kettle). All in `sound_work/loudness.txt`.
Hottest true peaks: heartbeat -0.4 · splash -0.5 · steps_boards -0.6 · impact -0.8 · drawer -0.8 · boom -0.9 · door -1.0.
Effect use (play sound lines): bell_far 17 (+3 pitched), whoosh 16, impact 15, heartbeat 14, drawer 12, steps 10,
paper 10 (+UI), door 9, clang 9, line 7, splash 6, oars 5, glass 5, coin 4, boom 4, kettle 3 → all 18 + 3 used.
staged hits 62 / unsounded 0 (check.sh). Stem moves: 20 (`stem(` calls) + fight_start/stop; RETRY OK 11/11.
Silence (walk.py): 11 of 1,833 say-lines silent on some path (be01 6 by design, ch2_baker_settled 5).

## Rubric (10 x 0-5)
1. Cue coverage vs PLAN §8: 3 (-1). Night 3 (≈10.7k words) adds amb_gala but no music cue; the gala runs on the title theme.
2. Composition / arrangement: 3 (provisional; Parvez's ear decides; no music changed).
3. Adaptive music: 5 (+1). Retry restores all 6 channels (11/11), chase opens on drums, Bell Stair bells + silence.
4. Loop seams: 4. New loops clean (0.0001, 0.005); booth_night re-strike / echo_layer dip stay; main_theme restart at ch3c:360-362.
5. Loudness consistency: 5. Cues -15.9…-16.0, Music Room -16.3, effects -14…-18 except kettle/ambiences by design.
6. Peaks / clipping: 3 (-2, correction). 5 effect files above -0.9 dBTP; bed + heartbeat reaches 0 dBFS.
7. SFX palette: 4 (+1). Room tone, gala crowd bed, pitched bells; booth and canal still have no own tone.
8. Sound timed to staging: 5. 62/62 staged hits sounded (check.sh).
9. Mix balance: 4. whoosh fixed; clock bell ~11 dB over the gala bed; heartbeat/impact at 1.0 everywhere.
10. No silent scenes: 5 (+2). 5 unintended silent lines left of 1,833 (was 17 of 1,342).

## Package for round 5 (ready to paste; MAIN, ~45 min with item 1, ~15 min without)
Files: `music_src/render_m1.py` (new `gala_quadrille()`), new `game/audio/music/gala_quadrille.ogg`,
`game/script/ch3b.rpy` (~109, ~144, ~178), `game/script/ch3c.rpy` (~360-362), `game/script/ch2a.rpy` (~339),
`game/audio/sfx/{heartbeat,impact,splash,steps_boards,drawer}.ogg`, `CREDITS.md` (+ file index), Music Room list.
1. **gala_quadrille (PLAN §8, Exchange).** Add `def gala_quadrille()` to music_src/render_m1.py in the style of
   `noodle_barge()`: 6/8 at 112 BPM (dotted-quarter pulse), F major / D minor, 16 bars x 2 = ~51 s loop;
   accompaniment "harp" (arpeggio per bar) + "celli_pizz" bass on beats 1 and 4; tune on "vln_spic" (first 16 bars)
   then "clar" an octave down (second 16), built on the tide figure's notes turned upward in F major (F–G–A–C–D–F, against the
   title's falling D–C–A–G–F–D), so the gala is the city's theme dressed for a ball; no piano (the title owns
   the piano). `write("gala_quadrille", x, L=L)`: -16 ±1 LUFS, ≤ -1 dBTP, seams.py seam_jump ≤ p999_step.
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
   Measured here on copies (/tmp): heartbeat -18.4 LUFS / -3.9 dBTP (was -17.3 / -0.4), impact -16.1 / -3.7
   (-17.2 / -0.8), splash -17.1 / -3.3 (-17.2 / -0.5), steps_boards -18.6 / -3.5 (-17.9 / -0.6), drawer -14.0 / -3.8
   (-14.7 / -0.8); same lengths. Check: ebur128 on each, every file within ±1.5 LU of the old and ≤ -3.0 dBTP;
   `ffmpeg … -af ebur128=peak=true` on every sfx/*.ogg shows none above -1.0 dBTP.
3. **Small ones.** ch3c.rpy:360-362: drop `stop music fadeout 3.0` at :360 and turn the :362 `play music main_theme`
   into `$ renpy.music.set_volume(0.6, 2.0, "music")` (no restart under the end card; keep it on the music
   channel so retry/skip still behave). ch2a.rpy after :339 (`stop echo fadeout 4.0`):
   `play amb "audio/sfx/amb_rain_harbour.ogg" fadein 3.0 volume 0.35` (the text says rain; ch2_shift then replaces
   the amb). ch3b.rpy:178: clock bell `volume 0.7`.
Acceptance: tools/check.sh ALL OK (staged hits 0 unsounded, credits index 0 missing, RETRY OK x11); checks 1-2
pass; `python3 /work/vn/loop/iter_04/sound_work/walk.py <worktree>/game` shows ch2_baker_settled 0 and only be01 left;
`grep -c 'play music "audio/music/main_theme' game/script/ch3b.rpy` = 0 if item 1 landed.

## Audition (STANDARD §8 / §13.5) — `iter_04/audition.md`, 5 clips in `iter_04/audition/`
Rendered, not posted: LOOP CHECKS says cue clips go to Parvez only through the open M1 ask (board a5db), and no
music changed this round. If he answers that ask, the clips are ready to attach.

## For SOUND 05
Use walk.py (not silence.py) for silence; re-measure only changed files. If gala_quadrille lands: loudness, seam,
the gala mix (quadrille 0.45/0.7 + amb_gala 0.6 + glass), and post status. Night 4 / routes will need ione_fresh
(the bite still borrows echo_layer). dh_retry_check compares channel volume only; the relative `volume` clause is
restored (`relative_volume=rv`) but not asserted, so a retry at the wrong level would still print OK; ask the
builder to add `abs(a[1]-b[1]) > 0.01` to the check. Try an in-engine capture of the gala and SP3 when the heavy
queue is free (still not done in rounds 1-4).
