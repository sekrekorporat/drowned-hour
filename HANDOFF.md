# HANDOFF — THE DROWNED HOUR

State on 6 Dec 2026 (M1 = first playable). Read SPEC.md (what exists) and PLAN.md v0.2 (what is planned).

## How to work on it
- Ren'Py SDK (ARM) lives in `tools/renpy-8.6.2-sdkarm` (not in git; download Ren'Py 8.6.2 SDK + web DLC).
- Lint: `cd tools/renpy-8.6.2-sdkarm && HOME=/tmp/rphome ./renpy.sh /work/vn lint`
- Test before every push: `tools/check.sh` (≈10 min on this machine; `quick` = 1 min).
- Native QA shot: `DH_AUTOPLAY=main_ione DH_QA=sp2 DH_OUT=/tmp/q xvfb-run -a ./renpy.sh /work/vn` → /tmp/q/sp2.png.
- Web build: `./renpy.sh launcher web_build /work/vn --destination /tmp/dh-web`, then serve and shoot with
  `tools/webqa/shot.py <url>?path=main_ione&qa=sp2 out.png --w 1280 --h 800` (SwiftShader: allow ~3 min to start).
- Music: `music_src/render_m1.py` (sfizz + CC0/CC-BY samples). SFX: `tools/sfx/make_sfx.py`. Art: `tools/art/`.
- Heavy steps on the shared box: `/work/pale-atlas-ops/heavyq vn-<marker> -- <cmd>` (or `nice -n 19` when the queue is jammed).

## Rules for new script
- Every menu: `$ menu_key = "<chapter>_<name>"` before it; option 0 is the safe/main option (autoplay default).
  Add bad-end paths to `AUTOPATHS` in core.rpy and to `expect` in tools/check.sh.
- Before a risky menu: `$ retry_label = "<label of the beat>"`; bad end: `call badend("BEnn")` + a `skit_BEnn` label ending in `return`, + the rule in `BADENDS`.
- Plant clues with `$ clue(n)` (numbers = plot_iterations.md v6 clue map); check.sh greps for them.
- Banned terms (research.md §7) are grepped by check.sh. Character art stays labelled PLACEHOLDER until replaced.

## Next steps (in order)
1. **M1 length**: lint counts ~10.8k words vs the ~17k PLAN target. Add the planned beats that were cut short:
   the walk home after the Office (Tallow Cut by day, Kofi's step), a longer Linus scene (his notebook), a Ruth
   statement scene after the fight, and the route-scene lengths (Ione on the gantry, Tamsin on the stairs) to ~1.5k each.
2. Parvez's ear review of the 10 music cues (Music Room) → fix the weakest cue first, then the rest.
3. Real character art (free only; paid needs William's OK) to replace silhouettes; Lost & Found room background.
4. M2 = Night 2 "Settling" per PLAN v0.2 (★3 canal chase, BE05–BE08, Almanac Pages 1–2).
5. Build⇄judge loop: files in loop/ (see loop/LOOP.md); schedules listed there.
