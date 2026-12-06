SOUND: 35/50 (delta +5) — the fight cue now has drums, every music file sits at -16 LUFS and no loop clicks any more, but the harbour rain is still louder than the music under it, 16 of 34 staged hits are silent (round 2 added new staging without sound), and the strings stem is buried 13 dB under the lead

SOUND 02 (Opus/high, 6 Dec 14:34–14:45). Judged: origin/main 10ca92a = game code bd07bb8 (the shipped round 2 build,
same audio as gh-pages), clean worktree /work/vn-wt/meval02. Static measurement: ffmpeg ebur128 (integrated LUFS,
true peak) on all 28 files (`sound_work/loudness.txt`, `peaks.txt`), `sound_work/seams.py` → `seams.json`, 100 ms
envelopes across each music seam, `sound_work/silence.py` (linear audio-state scan of 847 say-lines) and
`sound_work/hits.py` (±2-line scan of every whip / cut-in / flash / shake / pulse). No in-engine capture (heavy queue
still jammed; static numbers cover what a capture would check except Safari decoding).
Music verdict: Parvez's keep/redo for the 7 M1 cues (msg 38405, board a5db) is still open and beats this score.
Track 4 (Pier Nine, 02:00) CHANGED this round (drums now render), so it was posted once for him: msg 38505
(3 stems mixed at the set-piece ② volumes, 58 s, -17.5 LUFS), board item d358. Nothing else is asked again.

## Package 6 (round 2) check
| item | result |
|---|---|
| 1 fight drums | 🟩 pier_fight_perc -21.9 LUFS (was -39.1), 32/32 bars -23.5…-22.1 dB RMS (need > -45), 4.6 dB under the lead (need ≤ 8); drums audible from 0.0 s (first 0.5 s -26.7 dB) |
| 2 loop seams | 🟩 every seam sample jump below the file's p99.9 step (lead 0.017 vs 0.049, was 0.096; amb_water 0.004 vs 0.021, was 0.065); 3 stems identical, 2,565,818 frames each. 🟨 level heuristic: booth_night 14.9 dB, echo_layer 12.6 dB (see problem 3) |
| 3 levels | 🟩 all 7 full cues + sting + bad_end -15.9…-16.0 LUFS, true peaks -1.5…-3.8 dBTP; clang -2.0 dBTP (was +0.3). 🟥 amb_rain_harbour NOT done: still -15.6 LUFS (target -24) |
| 4 staged hits | 🟥 not done (it was "if time"); boom.ogg still never played |

## Top 3 problems
1. **The rain is still louder than the music.** amb_rain_harbour.ogg -15.6 LUFS / -5.0 dBTP, played at volume 1.0 at
   prologue.rpy:34, :349 and ch1b.rpy:12 under booth_night (-16.0): the rain sits 0.4 dB above the most-used cue and
   ~9 dB above the dialogue-friendly level. It also still shares the music mixer (core.rpy:152
   `register_channel("amb", "music", loop=True)`), so turning Music down kills the rain too.
2. **Staged hits without sound: 16 of 34** (round 1: 10 of 26). Round 2's restaging added beats (SP1 shake/pulse,
   new flashes) with no sound. Silent: whips prologue.rpy:144, :252, ch1d.rpy:17 · cut-ins prologue.rpy:232, :412,
   ch1b.rpy:108, ch1c.rpy:62 · flashes prologue.rpy:233 (redflash), :277, ch1b.rpy:271, ch1c.rpy:41, :168 · pulse
   prologue.rpy:288 · shakes ch1c.rpy:92, :204, :430. (hits.py also lists ch1b.rpy:279 and ch1c.rpy:283: prose that
   says "shake"/"flash", not staging — ignore.)
3. **Fight mix and two loop restarts.** pier_fight_str is -29.4 LUFS; at its in-game volume 0.8 it plays ~13 dB under
   the lead at 0.9 (-31.3 vs -18.2), so the strings are effectively inaudible in both set pieces (ch1c.rpy:79,
   prologue.rpy:226). booth_night (8 plays, loops every 68.6 s) decays to -28.8 dB in its last 100 ms and restarts at
   -9.1 dB: a +20 dB re-strike on every loop, clean but clearly "the track starting over". echo_layer drops from -18
   to -34 dB for ~1 s at its seam (reversed piano swell). Both are musical, not clicks: Parvez's verdict on those two
   cues decides whether they are re-written; the package below does not touch them.

## Measurements (integrated LUFS / true peak dBTP, seconds)
Music: main_theme -15.9/-1.5 (87.3) · booth_night -16.0/-1.5 (68.6) · echo_layer -15.9/-3.8 (32.0) ·
noodle_barge -15.9/-2.3 (40.0) · wren_waltz -15.9/-1.7 (26.6) · pier_fight_lead -17.3/-2.0 · _perc -21.9/-2.9 ·
_str -29.4/-13.9 (58.18 each) · sting_count -15.9/-3.7 (5.0) · bad_end -16.0/-3.1 (14.0). Spread of full cues 0.1 dB
(was 4.1). Fight mix at set-piece volumes: -17.5 LUFS / -2.2 dBTP.
SFX: -11.3 (whoosh, -0.9 dBTP) … -24.5 (kettle) LUFS, unchanged except clang (-17.8 / -2.0). Ambience: amb_rain_harbour
-15.6/-5.0, amb_water -21.2/-6.0.
Silent say-lines: 8 of 847, unchanged (BE01 dawn coda prologue.rpy, by design; 2 scan artefacts in pro_let_go).
UI: no hover/activate sounds; `config.has_voice = True` (options.rpy:52) with no voice files → an unused Voice slider.

## Rubric (10 x 0-5)
1. M1 cue coverage vs PLAN §8: 4. All planned M1 cues present (7 music + sting + 2 ambiences); boom.ogg unused.
2. Composition / arrangement: 3 (provisional; Parvez's ear decides). Fight cue now complete with drums; strings buried.
3. Adaptive music: 3. 13 stem() moves, all 3 stems carry content now; the strings move is inaudible (-13 dB).
4. Loop seams: 4. 0 clicks on 12 looping files (was 2); booth_night +20 dB re-strike, echo_layer 1 s dip.
5. Loudness consistency: 5. Full cues -15.9…-16.0 (target -16 ±1).
6. Peaks / clipping: 5. 28/28 files ≤ -0.9 dBTP (was 27/28).
7. SFX palette: 3. 18 effects, 17 used; no UI sounds, no footstep variants.
8. Sound timed to staging: 2. 18 of 34 staged hits sounded (53 %, was 62 %).
9. Mix balance: 2. Rain 0.4 dB over the music on the music mixer; strings 13 dB under the lead.
10. No silent scenes: 4. 839 of 847 lines under audio; the one silent stretch is deliberate.

## Package for round 3 (ready to paste; MAIN, ~25 min, after the round's first MUST)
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

## For SOUND 03
Re-run loudness/peaks/seams.py on changed files, hits.py and silence.py on the new Night 2 script (new scenes must
start with music or ambience). If Night 2 brings new cues (PLAN §8), post each once in thread 38063 for Parvez and add
it to the waiting board. If Parvez answers on track 4 (msg 38505) or the M1 set (msg 38405), his verdict replaces items
2 and 3 of the rubric. Try an in-engine capture of SP2 when the heavy queue is free.
