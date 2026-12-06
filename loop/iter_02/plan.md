# BUILDER 02 plan (main, started 13:00, box 100 min -> hand-off by ~14:40, hard stop 17:00)
1. P3 (MUST 3) crash + UI: Lost & Found viewport (no grid overflow), qa marks lostfound/musicroom/credits in check.sh,
   `timeout 180` on every Ren'Py launch, fight_stop at start, no "Extras" wording, no say window under menus, choice
   buttons >= 64 px, title menu 26 px / 7:1, ticket strip cleaned, small variant forced on touch, portrait rotate card.
2. P6 sound: frame-drum keys 60-65, 1.5 s equal-power loop folds (stems same length), -16 LUFS / -1 dBTP, clang limit.
3. P1 (MUST 1) figures: tools/art/make_fig.py = lamplit paper-cut figures (3x supersampled, warm/cool rim, <= 3
   accents), poses per spec (>= 26 sprites), 3 distinct Tallied, 7 cut-ins redrawn, PLACEHOLDER gone, fig_check.py.
4. P2 (MUST 2 staging) fg layers (lamp_rail, bollards, gantry_iron, booth_window) + `fgpan`, rain front/back,
   SP1 punt peak + >= 4 more camera ops, SP2 lunge diagonal, forecast composed image.
5. P4 continuity: canal count, nights/days, 03:12, bell order, wardens, boathook, noodles branch, light-switch,
   repeated images; AUTOPATHS for 2 unplayed branches. Simile trim as time allows.
6. Minute 75: merge side/02a if side_a.md says READY (+ CREDITS_bg table). check.sh ALL OK -> release_web ->
   native + web shots -> dev.md -> gate judge -> 3 launchers -> state.json phase judge.
Cut first if late: simile/"the way you" trim (P4 tail), the 2 extra PLAN §9 shots (P2 tail), Wren expression pair,
cut-in redraw detail (keep style swap). Never cut: P3 crash fix, tests, push, hand-off.
Heavy queue jammed last round: if a vn ticket waits > 15 min, run tests with `nice -n 19` directly (HANDOFF allows it)
after `free -m` >= 2500.
