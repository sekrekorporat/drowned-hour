SOUND: 30/50 — every planned M1 cue ships and only 8 of 847 lines play in silence, but the fight cue's percussion stem is silent (frame-drum notes outside the sample's key range), 3 cues and 2 loops restart audibly, and the rain ambience is louder than the music under it

SOUND 01 (Opus/high, 6 Dec 12:47–13:10). Judged: origin/main d308db9 / game content b22acc9 (the shipped M1, same audio
as gh-pages). Static measurement only: ffmpeg ebur128 (integrated LUFS, true peak) on every file, numpy seam/silence
check (`sound_work/seams.py`, `seams.json`, `loudness.txt`), a code read of every play/stop/stem call, a linear
audio-state scan of the script (`sound_work/silence.py`) and a ±2-line scan of staged hits. No in-engine capture: the
shared heavy queue was jammed all round (LEAD 01 saw the same). Started late (launcher 12:07, run 12:47), so LEAD 01
closed without this file; its package was pasted into `iter_02/spec.md` as **Package 6 (MAIN)** at 13:00 (commits
d42cc71, 388743c), before the round 2 builders read the spec.
Music verdict: Parvez's keep/redo for the 7 Music Room cues (asked in msg 38405, open on the waiting board) beats this
score and is NOT asked again here. No track was changed this round, so nothing is posted for review.

## Top 3 problems
1. **The fight cue has no drums.** `music_src/render_m1.py` `pier_fight()` sends frame-drum notes 48/52/55; VCSL
   `Frame Drum.sfz` maps only keys 60–65 (transpose 0), so sfizz renders nothing. `pier_fight_perc.ogg` = 4 timpani
   hits per 58 s loop: -39.1 LUFS, 24 of 32 bars below -68 dBFS, last 12.7 s silent. Set pieces ① and ② and Music
   Room track 4 play strings + cello only. **Parvez is reviewing track 4 without its drums**; once it is re-rendered
   it counts as a changed track and SOUND 02 posts it once for him.
   Prototype (`sound_work/proto_perc.py`, `proto_mix.py`): keys 60/64/62/65 render fine (bars -26.6…-27.8 dB RMS);
   at gain 0 the stem lands at -28.7 LUFS (12 dB under the lead), so the drum needs about +6 dB in the mix call.
2. **Loops restart audibly.** `write()` folds only 40 ms of tail into the head while the cues end on a fade, and the
   fight stems skip `write()` entirely (no fold). Last 0.5 s vs first 0.5 s: main_theme -33.1 / -18.3 dB (title loop,
   81.8 s), booth_night -27.9 / -13.5 (the most-used cue, 8 plays, loops every 68.5 s), echo_layer -18.0 / -27.8.
   Clicks at the seam (sample jump vs the file's 99.9th-percentile step): pier_fight_lead 0.096 vs 0.054,
   amb_water 0.065 vs 0.021. Clean: noodle_barge, wren_waltz, amb_rain_harbour, heartbeat, pier_fight_str.
3. **Mix balance.** amb_rain_harbour.ogg is -15.6 LUFS and plays at volume 1.0 on the music mixer
   (core.rpy:134 `register_channel("amb", "music")`), under booth_night at -17.4 (prologue.rpy:31/58,
   ch1b.rpy:13/44): the rain is 1.8 dB louder than the music. Music spread is 4.1 dB (-13.3 sting_count … -17.4
   booth_night) against the -16 target. clang.ogg true peak +0.3 dBTP (clips).

## Measurements (integrated LUFS / true peak dBTP, seconds)
Music: main_theme -15.9/-1.2 (81.8) · booth_night -17.4/-1.0 (68.5) · echo_layer -15.1/-3.0 (32.0) ·
noodle_barge -15.5/-1.9 (40.0) · wren_waltz -15.7/-1.4 (26.5) · pier_fight_lead -16.4/-1.3 · _str -28.6/-12.8 ·
_perc -39.1/-22.8 (58.2 each, identical frame counts 2,565,818: in sync) · sting_count -13.3/-1.1 (5.0) ·
bad_end -14.5/-1.7 (14.0).
SFX (18 files, 17 used): -11.3 (whoosh) … -24.5 (kettle) LUFS; peaks -0.4 … -8.8 except clang +0.3. Ambience:
amb_rain_harbour -15.6, amb_water -21.2 (played at 0.5–0.7 → about -25…-27, fine). `boom.ogg` is never played.
Use counts: booth_night 8, sting_count 7, steps_boards 7, drawer 6, amb_rain 6, door 5; glass/line/oars once.

## Coverage
- Lines with no audio playing (linear scan, 847 say-lines): 8. Real: the 6-line dawn coda of BE01
  (prologue.rpy:300-310: echo stopped, one bell_far, then silence until bad_end.ogg), which reads as deliberate.
  The 2 in pro_let_go are a scan artefact (echo still plays when reached from pro_choice_hold).
- Staged hits (camera whip, cut-in, flash, shake: 26 in M1) with no sound within 2 lines: 10.
  Whips prologue.rpy:141, :246, ch1d.rpy:17; cut-ins prologue.rpy:226, :382, ch1b.rpy:109, ch1c.rpy:49, :64;
  flashes prologue.rpy:201, ch1b.rpy:272 (ch1c.rpy:32 has impact 4 lines earlier).
- No UI sounds at all (no hover/activate sound on menus, choices or the ticket box). `config.has_voice = True` with no
  voice files, so Preferences shows an unused Voice Volume slider (options.rpy:52).
- Web: Ren'Py's docs (sdk doc/web.html) say Safari does not support OGG in webaudio, so on iPhone/Mac Safari Ren'Py
  falls back to its own decoder (the docs call webaudio the faster mode, less prone to skipping). Not measured; QA should
  listen for skips and stem drift on Safari if anyone plays there.

## Rubric (10 x 0-5)
1. M1 cue coverage vs PLAN §8: 4. 7 music + stinger + 2 ambiences, all planned M1 cues present.
2. Composition / arrangement: 3 (provisional; Parvez's ear decides). Tide figure is in the theme and the fight lead;
   the fight cue is incomplete without drums.
3. Adaptive music: 2. Synced stems with per-beat volume moves exist (11 stem() calls), but 1 of 3 stems is empty.
4. Loop seams: 2. 3 cues restart 10-15 dB jumps, 2 files click; 5 clean.
5. Loudness consistency: 3. 4.1 dB spread, 2 files over -15 (sting -13.3, bad_end -14.5).
6. Peaks / clipping: 4. 27 of 28 files at or under -0.4 dBTP; clang +0.3.
7. SFX palette: 3. 18 effects, 17 used; one impact used 4 times, no UI sounds, no footstep variants.
8. Sound timed to staging: 3. 16 of 26 staged hits sounded; the fight beats (ch1c 56-189) are well covered.
9. Mix balance: 2. Rain louder than the music; ambience and echo share the music mixer, so the Music slider also
   kills the rain.
10. No silent scenes: 4. 839 of 847 lines under audio; the one silent stretch is by design.

## Package for round 2 (pasted into iter_02/spec.md as Package 6, MAIN, after Package 3)
Files: `music_src/render_m1.py`, `game/audio/music/*.ogg`, `game/audio/sfx/clang.ogg`, `amb_water.ogg`,
`amb_rain_harbour.ogg` (+ item 4: the script lines listed above).
1. Frame drum on keys 60 (beats 1, 2.5), 64 (beat 3), 62 (beats 4, 4.5), 65 fill; `(perc,"frame_drum",6)`.
   Check: pier_fight_perc.ogg >= -24 LUFS alone, within 8 dB of pier_fight_lead, all 32 bars RMS > -45 dBFS.
2. Render one extra bar per looping cue and fold its tail over the head with a 1.5 s equal-power crossfade (stems
   too, identical lengths); amb_water 50 ms crossfade.
   Check: `seams.py` → |last500 − first500| <= 3 dB and seam_jump <= p999_step on every looping file.
3. Every music file -16 ±1 LUFS, true peak <= -1.0 dBTP; clang.ogg <= -1.0 dBTP; amb_rain_harbour to -24 LUFS.
4. (If time) sound on the 10 unsounded staged hits; use or delete boom.ogg.
Acceptance: tools/check.sh ALL OK; Music Room track 4 has audible drums in the first 2 s.

## For SOUND 02
Re-run `seams.py` and the loudness loop on the new files; if pier_fight changed, post track 4 once in thread 38063
for Parvez and add it to the waiting board (`board.py add haenemn review <msg> ...`). Try an in-engine capture when the
heavy queue is free. Next gaps after this package: UI sounds, an ambience mixer (`register_channel("amb", "sfx")` or
a new "ambience" mixer with its own slider), `config.has_voice = False`.
