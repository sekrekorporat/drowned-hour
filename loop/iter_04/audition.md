# SOUND 04 audition (STANDARD §8 / §13.5: Claude can't hear; a person picks)

Clips in `iter_04/audition/`, made by `sound_work/audition.py`: offline mixes of the shipped files at the volumes the
script uses (not an in-engine capture). Each "old_then_new" clip plays round 3 first, 1 s of silence, then round 4.
Not posted: LOOP CHECKS says cue clips go to Parvez only through the open M1 ask (board a5db), and no music file
changed this round. Every cue stays provisional until Parvez says keep or redo.

| clip | moment | old (round 3) → new (round 4) | length / LUFS / peak |
|---|---|---|---|
| A_room_old_then_new.mp3 | Sorin's room (ch1d.rpy:43-59, ch2a.rpy:20-24) | silence → amb_room + chandler's bell at 0.6 | 14.0 s / -22.3 / -7.1 dBFS |
| B_whoosh_old_then_new.mp3 | whoosh over booth_night 0.55 | whoosh -11.3 LUFS → -16.9 LUFS | 11.0 s / -17.2 / old half +0.1, new half -5.0 dBFS |
| C_chase_open_old_then_new.mp3 | canal chase opening (ch2c.rpy:57-75) | stems at 0 (whoosh + clang only) → drums at 0.6 | 14.0 s / -17.4 / old -1.8, new -3.4 dBFS |
| D_bite_old_then_new.mp3 | the bite (ch2b.rpy:137-203) | booth_night 0.55 + rain + heartbeat → echo_layer 0.4 + rain + heartbeat | 14.0 s / -20.0 / old +0.2, new -0.2 dBFS |
| E_gala_floor_new.mp3 | Night 3 gala floor (ch3b.rpy:109-178), new only | main_theme 0.5 + amb_gala 0.6 + glass 0.4 + clock bell 1.0 | 14.0 s / -19.1 / -3.1 dBFS |

What to listen for (one line each, for a human ear):
- A: does the room tone read as a room (not hiss), and is the bell too far / too near?
- B: does the new whoosh still read as motion, or is it now lost under the piano?
- C: do the drums at the start make it feel like a chase from the first line?
- D: does the bite feel separate from the booth chat? (Ione's own theme is still not written.)
- E: does the title theme work as a ballroom band (the text says "strings and a harp")? SOUND 04 thinks not; the
  round-5 package asks for gala_quadrille.

Directives: the reviewer's keep/drop per clip goes into `iter_05/haenemn_<msg>.md` and beats this file.
