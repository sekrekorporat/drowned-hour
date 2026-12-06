SOUND: 40/50 (delta +5) — all of SOUND 02's package landed (rain at -24.3 on its own Ambience slider, strings audible, 52/52 staged hits sounded, UI clicks, no Voice slider), but Sorin's room is silent in both nights, the first bite plays under the same booth piano loop as four earlier scenes, and the whoosh (now 13 uses) is 5 dB louder than everything else

SOUND 03 (Opus/high, 6 Dec 18:25–18:45). Judged: origin/main 4030a9e (game code = gh-pages 40bb7b3 + test/timeout
commits; no audio change after 40bb7b3), clean worktree /work/vn-wt/meval03. Static measurement only (the launcher run
93a0 queued at 18:09 and this run started 18:25; no in-engine capture of SP2/SP3 again, see "For SOUND 04").
Tools: ffmpeg ebur128 (integrated LUFS, true peak), `sound_work/seams.py` → `seams.json`, `sound_work/silence.py`
(linear scan, now incl. ch2a-c; artefacts checked by hand below), `tools/sound/hits.py` (in check.sh), `mix.txt`
(3-stem mixes at in-game volumes). Only 2 audio files changed since round 2 (`git diff 10ca92a origin/main -- game/audio`):
pier_fight_str.ogg and amb_rain_harbour.ogg; the other 26 files keep round 2's numbers.
Music verdict: Parvez's keep/redo on the M1 set (msg 38405, board a5db) and on track 4 (msg 38505, board d358) are
still open and beat this score. Track 4 CHANGED again this round (strings stem +8.4 dB), so the Music Room version was
posted once for him, replacing the msg 38505 version (see state.json meval03). Night 2 brings no new music cue.

## Package 3 (round 3) check
| item | result |
|---|---|
| 1 rain + slider | 🟩 amb_rain_harbour -24.3 LUFS / -13.5 dBTP (target -24 ±1), 992,250 frames, seam 0.017 ≤ p99.9 0.097; `register_channel("amb", "ambience")` (core.rpy:218); Preferences "Ambience" bar (screens.rpy:849-852); no Voice slider (`config.has_voice = False`, options.rpy:52) |
| 2 strings up | 🟩 pier_fight_str -21.0 LUFS / -5.3 dBTP, 2,565,818 frames (= perc/lead), seam 0.017 ≤ 0.049. At SP2 volumes (0.85/0.8/0.9) str is 4.7 dB under the lead (was 13; need ≤ 8). Mix -16.2 LUFS / -1.7 dBTP; chase peak mix (0.9/1.0/0.85) -15.9 / -1.4 |
| 3 staged hits | 🟩 `tools/sound/hits.py` on the build: staged hits 52, unsounded 0 (Night 2 included); boom.ogg used 4x |
| 4 UI + voice | 🟩 `activate_sound "audio/sfx/paper.ogg"` on choice and menu buttons (screens.rpy:243, :372); has_voice False |

## Top 3 problems
1. **Sorin's room is silent in both nights.** ch1d.rpy:41-62 ("his room", 13 NVL lines) runs after `stop music`
   (ch1a.rpy:173, play order ch1a → ch1_day) and `stop amb` (ch1d.rpy:43): no music, no ambience, no effect. Night 2
   opens the same way: ch2a.rpy:19 `stop music` after the chapter card, then 4 silent NVL lines (:22-25). Both texts
   name a sound that never plays: "the chandler rings a bell, one clean note" (ch1d.rpy:59), "the chandler testing
   bells under the floor" (ch2a.rpy:22). (SOUND 02's scan missed ch1d because it read the files in file order; it is
   not new in round 3.) Real silent say-lines: 23 of 1,342 = be01 coda 6 (by design) + room 13 + Night 2 wake 4.
   Scan artefacts, checked by hand: pro_let_go 2 and ch2_baker_settled 11 (echo_layer from ch2a.rpy:209 is still
   playing on the step-in path and stops at :334).
2. **The first bite has no music of its own.** ch2_bite / ch2_bite_give (ch2b.rpy:136-212) play under booth_night
   started at ch2b.rpy:41, the same sparse-piano loop as prologue :71, :380, ch1a :108, ch1b :44, :177, :301 and
   ch1c :235 (8 starts in the build). It loops every 68.6 s with the +20 dB re-strike noted in round 2, so the bite
   (Parvez's "still bites and blood") sounds like any booth chat. PLAN §8 gives Ione her own "Fresh" theme (cello +
   natural harmonics) and lists `canal_chase`, `gazette_morning`, `amb_booth`, `amb_canal`; Night 2 reuses M1 only.
3. **whoosh is 5 dB too loud and now everywhere; the chase starts with no bed.** whoosh.ogg -11.3 LUFS / -0.9 dBTP at
   volume 1.0, used 13 times (was 3): every other hit is -17…-18 (impact -17.2, boom -17.1, clang -17.8, heartbeat
   -17.3) and the music sits at -16. The canal chase (ch2c.rpy:57) stops the rain at :58 and starts the stems at volume
   0 (:59); the first stem comes in at :75 (str, 1.5 s fade) and the drums only at :117, so the set piece opens on two
   say-lines with only a whoosh and a clang. Small: the Music Room plays track 4 with all stems at 1.0
   (lostfound.rpy:125): -14.9 LUFS / -0.4 dBTP, 1 LU over every other cue and too close to 0 dBTP.

## Measurements (integrated LUFS / true peak dBTP)
Changed: pier_fight_str -21.0 / -5.3 (58.18 s) · amb_rain_harbour -24.3 / -13.5 (22.5 s).
Unchanged from round 2: main_theme -15.9 · booth_night -16.0 · echo_layer -15.9 · noodle_barge -15.9 · wren_waltz -15.9
· pier_fight_lead -17.3 · pier_fight_perc -21.9 · sting_count -15.9 · bad_end -16.0 (full cues spread 0.1 dB);
amb_water -21.2; SFX -11.3 (whoosh) … -24.5 (kettle).
Mixes: SP2 0.85/0.8/0.9 -16.2 / -1.7 · chase peak 0.9/1.0/0.85 -15.9 / -1.4 · Music Room 1/1/1 -14.9 / -0.4.
Effect use (play sound lines): whoosh 13, impact 13, heartbeat 11, drawer 9, steps_boards 8, clang 8, door 7, bell_far 7,
line 7, paper 5 (+ UI), splash 4, oars 4, boom 4, coin 3, kettle 3, glass 2 → all 18 effects used.
Stem moves: 21 (SP1 prologue 6, SP2 ch1c 7, chase ch2c 5, Music Room 3) + fight_stop calls; the chase brings the stems in a new order
(strings → lead → drums → strings full → lead down).

## Rubric (10 x 0-5)
1. Cue coverage vs PLAN §8: 4. All M1 cues + both ambiences in use, boom now used; Night 2 adds no cue of its own.
2. Composition / arrangement: 3 (provisional; Parvez's ear decides). Strings now heard in the fight cue.
3. Adaptive music: 4. 21 stem moves, all three stems audible, chase re-orders them; chase opens with no bed.
4. Loop seams: 4. 0 clicks on 12 looping files incl. the 2 changed ones; booth_night re-strike / echo_layer dip stay.
5. Loudness consistency: 5. Full cues -15.9…-16.0; mixes -15.9…-16.2 (Music Room -14.9 is the one outlier).
6. Peaks / clipping: 5. 28/28 files ≤ -0.9 dBTP.
7. SFX palette: 3. 18 effects all used, UI click added; nothing new for Night 2 (bite = heartbeat only, no room tone).
8. Sound timed to staging: 5. 52/52 staged hits sounded, enforced by check.sh (was 18/34).
9. Mix balance: 4. Rain 8 dB under the music on its own slider, strings within 5 dB; whoosh 5-6 dB over everything.
10. No silent scenes: 3. 17 unintended silent lines in two stretches (Sorin's room, Night 2 wake-up) + 6 by design.

## Package for round 4 (ready to paste; MAIN, ~30 min, after the round's first MUST)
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

## For SOUND 04
Re-run loudness/peaks/seams.py on changed and new files, hits.py and silence.py on the new Night 3 script (fix the
scan's file-order artefact: ch1a jumps to ch1d, step-in paths keep echo_layer). Night 3 "The Gala" is where PLAN §8's
gala_quadrille / amb_gala would land; any new cue is posted once for Parvez. If Parvez answers on the M1 set
(msg 38405) or track 4, his verdict replaces rubric items 2 and 3. Try an in-engine capture of SP2/SP3 when the heavy
queue is free (not done in rounds 1-3).
