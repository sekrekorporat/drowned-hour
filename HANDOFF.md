# HANDOFF — THE DROWNED HOUR

State on 7 Dec 2026: version 0.4 = Prologue + Nights 1-4 (Route A to the end of Night 4, "Next: Night Five"), 13 bad
ends, Almanac pages 1-4. Read SPEC.md (what exists), PLAN.md v0.2 (what is planned), loop/LOOP.md (the build loop).
The "Next steps" list at the bottom is the M1-era list; the live MUSTs are in loop/iter_NN/spec.md.

## How to work on it
- Ren'Py SDK (ARM) lives in `tools/renpy-8.6.2-sdkarm` (not in git; download Ren'Py 8.6.2 SDK + web DLC).
- Lint: `cd tools/renpy-8.6.2-sdkarm && HOME=/tmp/rphome ./renpy.sh /work/vn lint`
- Test before every push: `tools/check.sh` (≈10 min on this machine; `quick` = 1 min).
- Native QA shots (the PLAN §14 views, 1280x720): `tools/qa_native.sh <outdir> [mark:path ...]` — one Ren'Py launch
  per view; the QA harness (`DH_QA=<mark>`, `DH_AUTOPLAY=<path>`) skips to `qa_mark("<mark>")`, shows that frame for
  real and saves `<outdir>/<mark>.png`. Marks: title choice nvl sp1 forecast dialogue sp2 choice2 ending skit.
- Web build + publish: `tools/release_web.sh` (builds into /tmp/dh-web, injects the portrait "turn your phone" hint,
  force-pushes the build to the gh-pages branch; `--no-push` to only build). Pages: https://sekrekorporat.github.io/drowned-hour/
- Web QA shots: serve or use the live URL, then
  `python3 tools/webqa/dh_web.py <url> <outdir> title::1280x800 sp1:main_ione:1280x800 dialogue:main_ione:390x844:mobile`
  (waits for the game's console line "DH QA_READY <mark>"; SwiftShader needs 2–3 min per view to start).
- Web smoke play (STANDARD §13.2): `HOME=/tmp/pwhome python3 tools/webqa/dh_smoke.py <url> <outdir> <smoke.txt> 1280x800`
  (or `844x390:touch`): 13 steps with real clicks/taps driven by the game's "DH SMOKE {...}" console lines (`?qa=smoke`).
  `?path=<autopath>&qa=smoke@<mark>` = the harness plays to `qa_mark("<mark>")`, then stops and reports for hand play
  (step 13 uses `?path=n2s&qa=smoke@timed` to click the timed choice's non-default option).
  Screen rig: `tools/webqa/dh_rig.py` (`?qa=rig`, every screen x 3 viewports → loop/iter_NN/rig.txt).
  Per-input timing probe: `tools/webqa/tap_probe.py <url> <out.txt> 844x390 6` (tap vs click vs key per say line).
- Continuity checks (in check.sh): `tools/ledgercheck.py game` (the drowning ledger in SPEC.md), `tools/wrapcheck.py`
  (no ADV line over 3 lines), `tools/credits_index.py` (every asset has a CREDITS line), `tools/simile.py <rpy>` (rate).
- Music: `music_src/render_m1.py` (sfizz + CC0/CC-BY samples). SFX: `tools/sfx/make_sfx.py`. Art: `tools/art/`.
- Heavy steps on the shared box: `/work/pale-atlas-ops/heavyq vn-<marker> -- <cmd>` (or `nice -n 19` when the queue is jammed).

## Rules for new script
- Every menu: `$ menu_key = "<chapter>_<name>"` before it; option 0 is the safe/main option (autoplay default).
  Add bad-end paths to `AUTOPATHS` in core.rpy and to `expect` in tools/check.sh.
- Before a risky menu: `$ retry_label = "<label of the beat>"`; bad end: `call badend("BEnn")` + a `skit_BEnn` label ending in `return`, + the rule in `BADENDS`.
- Plant clues with `$ clue(n)` (numbers = plot_iterations.md v6 clue map); check.sh greps for them.
- Banned terms (research.md §7) are grepped by check.sh. Character art stays labelled PLACEHOLDER until replaced.

## Next steps (in order)
1. **M1 length**: lint counts ~16.1k words vs the ~17k PLAN target. The prologue is the short part (~3.9k vs ~5k):
   add a longer booth hour before 02:40 (regular fares, the tide table, Sorin's habits) and stretch the 03:04 closing.
   Added at the end of the M1 job (keep consistent): Linus's list of the four who died at 02:00 (Ch1b, the rope-walk
   girl is still unnamed "?"), the chained Cooper's Stair, the Sluice Bridge + dockers' saying "Anybody can cross the
   old bridge" (fair-play hint: pre-flood bridges let the Unclocked cross), the noodles gossip (an Exchange Rolls
   clerk in a violet armband asked Pell for Sorin's staff file = L2 hint), Ione smelling the wound clock on Sorin
   (Ch1c gantry), Company Regulation Fourteen (carry the boathook after dark: fair setup for BE03; Sorin takes it at closing), the Gazette column "THE NIGHT DESK · L. FARO" at dawn (recap device; reuse each morning).
   **Open thread for Route B**: on the barge stairs Sorin glimpses for half a second "a boy with his boots in the water"
   (Kofi's echo, which Tamsin's paid years normally hide from him). Route B must pay this off.
2. Parvez's ear review of the 7 music cues (Extras → Music Room; the fight cue is 3 stems) → fix the weakest cue first, then the rest.
3. Real character art (free only; paid needs William's OK) to replace silhouettes; Lost & Found room background.
4. M2 = Night 2 "Settling" per PLAN v0.2 (★3 canal chase, BE05–BE08, Almanac Pages 1–2).
5. Build⇄judge loop: files in loop/ (see loop/LOOP.md); schedules listed there.
