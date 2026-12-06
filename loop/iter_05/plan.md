# BUILDER 05 plan (MAIN, started 02:54, hand-off target ~05:30, hard stop 06:49)
Order (spec): P1 -> P2 -> P3 wiring -> P4. Cut order if late: P4 item 1 (quadrille; do only the :144 set_volume fix), P3 item 7 (check.sh parallel-safe), SHOULD 4 simile cuts in ch1c/ch2c, P2 words trimmed toward 9,000 but all 6 paths + BE12/BE14 reachable.
1. P1 canon ledger (MUST 1): SPEC table, ch1a/ch1b/ch3c rewrites, rope-walk girl kept off the list, tools/ledgercheck.py + check.sh step, ch3_holder booth scene, "funnel" out of ch3a.
   METHOD: spec table as written; grep-based checker in the style of tools/wrapcheck.py / credits_index.py (our own tools).
2. P2 Night 4 "Low Water" (MUST 2): ch4a/b/c.rpy >= 9,000 words, >= 7 menus, set piece 6 (12 shots), BE12/BE14 + skits, Almanac 4, clues 20/21 x2, worn/hunger/drowned economy, 6 AUTOPATHS, M4 card, version 0.4.
   METHOD: same structure as ch3a-c + skits.rpy (round 4 commits a59e3e2/8efd5f6), HANDOFF.md script rules, dh_img fallbacks (kit3.rpy) for SIDE A files not landed.
3. P3 wiring (MUST 3): dh_setpiece flag hides quick menu; Bell Stair push dropped + line 4 timing; 4 peaks wired to SIDE A file names (fallback to current picture); phone smoke cause found + fixed; ship main head; rig + both smokes after last ship; check.sh kills only own PIDs + wrapcheck step.
   METHOD: Ren'Py screen `showif`/store flag in quick_menu (renpy.org/doc/html/screens.html), dh_smoke.py + dh_rig.py harness (round 4), POSIX `$!` PID tracking.
4. P4 SOUND 04 package (SHOULD 1): effect limiter lines as written (ffmpeg alimiter), small ones (ch3c set_volume, ch2a rain amb, bell 0.7), gala_quadrille in render_m1.py if time.
   METHOD: SOUND 04's ffmpeg line verbatim; noodle_barge() in music_src/render_m1.py as the model for gala_quadrille.
Minute 75 (~04:10): merge side/05a if side_a.md says READY, paste CREDITS_art5.md + index.
Then: check.sh (heavyq vn-build05, or nice 19 if jammed), release_web.sh, native shots of lamp4/market1/market6/tag4/ending4 + fixed set, web rig + smoke desktop/phone, dev.md, gate judge, 3 launchers.
