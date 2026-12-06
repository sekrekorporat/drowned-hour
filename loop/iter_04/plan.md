# BUILDER 04 plan (MAIN, started 21:37, hand-off by ~23:20)
Order (spec): P1 -> P2 -> P4 -> P3. Cut order if late: P3 item 4 (fallback only), P4 items 7-9, P1 item 8 rig extras (keep rig.txt core), P2 skits trimmed but all 4 BE reachable.
1. P1 retry+menus+rig (MUST 3): dh_last_audio stored with dh_last_clock, restored on retry; timed default = "Hold her straight" + bar label; nav spacing; phone list text >= 32 px #e8dcc0; History names #d9b26a; clock top-right on booth; credits version; rig.txt + smoke.txt.
   METHOD: Ren'Py docs renpy.music.get_playing / set_volume (renpy.org/doc/html/audio.html), our own dh_menus.py/dh_web.py harness (round 3 commit 1bb84b4), screens.rpy variant "small" pattern already used.
2. P2 Night 3 "The Gala" (MUST 1): ch3a/b/c.rpy >= 9,000 words, >= 6 menus, BE08-BE11 + skits, clues 9/10/11/16/18, gates tamsin_bond>=3 x2, ione_trust>=2, Almanac p3, split + END OF NIGHT THREE, >= 6 AUTOPATHS.
   METHOD: same structure as ch2a-c + skits.rpy (round 3 commits), HANDOFF.md script rules; dh_img fallbacks for SIDE A files.
3. P4 picture = text (MUST 2 wiring): doubles check in autoplay harness, cabin, bite sequence, chase/bridge scenery wiring, far_dim, expression changes >= 12, inserts under NVL.
   METHOD: Ren'Py renpy.showing / renpy.get_showing_tags + our autoplay harness in core.rpy; dh_img fallback (kit3.rpy).
4. P3 sound package (SHOULD 1): amb_room + bell, whoosh -6 dB, chase perc stem, Music Room 0.85, bite fallback (echo_layer) unless time for ione_fresh.
   METHOD: SOUND 03 ffmpeg lines as written (iter_03/sound.md), stem() helper in kit3.rpy.
Minute 75 (~22:52): merge side/04a if side_a.md says READY, paste CREDITS_art4.md.
Then: check.sh via heavyq vn-build04, release_web.sh, native shots + web rig/smoke, dev.md, gate judge, 3 launchers.
