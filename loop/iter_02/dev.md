# DEV 02 — THE DROWNED HOUR (MAIN builder, iteration 2)

Pushed code commit: **bd07bb8** on `main` (sekrekorporat/drowned-hour); the hand-off commit after it only adds loop/ files
(dev.md, side_a.md, check log, QA 01 report). Build: https://sekrekorporat.github.io/drowned-hour/ (gh-pages built from bd07bb8). Tests: `tools/check.sh` on bd07bb8 → **ALL OK** (lint 0 errors, banned terms ok, clues ok, 8/8 autoplay paths, 3/3 title-menu screens, 0 EXCEPTION, no Ren'Py left running) (log excerpt at the end). Shots: `loop/iter_02/shots/dev/`
(native 13 views: 10 from qa_native.sh + lostfound/musicroom/credits from check.sh's own run of the same commit; web 3 views:
`web/dialogue_844x390.png`, `web/title_390x844.png`, `web/sp1_1280x800.png`; `contact.jpg`; gitignored, on disk). The web
views choice 844x390 and title 1280x800 were cut (≈ 7 min each under SwiftShader on the shared machine).

## Packages (MUST order P3 → P6 → P1 → P2 → P4)

| pkg | status | what |
|---|---|---|
| P3 | done | Lost & Found: two `vbox xsize 440` columns (14 + 14 endings), header counts the 28 endings it lists, M1 shown as a milestone line, not an ending. QA marks `lostfound`, `musicroom`, `credits` open from the title with BE01+BE03+M1 seeded, are in check.sh (PNG must exist, 0 EXCEPTION lines) and in qa_native.sh. Every Ren'Py launch in check.sh/qa_native.sh is `timeout -k 10 180`; check.sh ends with an EXCEPTION scan over every log and a pkill of leftovers. `config.choice_empty_window = None` and `dh_menu` hides the say window under menus. Choice buttons 72 px tall / 820 px wide / text 30 px. Title menu 28 px, idle #d8cdb6 on the dark board (contrast ≈ 11:1). Ticket strip text removed from the ADV box. `phone.rpy` forces the touch/small/phone variants on touch screens under 768 px; `tools/web/rotate_hint.html` is a full-screen portrait card (title 30 px, text 20 px). `$ fight_stop(0.5)` at `label start`. `grep -rn "Extras" game/` = 0. |
| P6 | done (one heuristic short) | see "Sound" below |
| P1 | done | 26 figures drawn in code (`tools/art/make_fig.py`): body #0d141c, detail strokes, warm key rim #eeb25a 5 px on the lamp side, cool back rim #5a96aa 45 %, ≤ 3 accents each. Poses: ione idle/guard/lunge, tamsin idle/lean/arms, crane idle/offer/tip, ruth idle/write, wren deadpan/delight, pell idle (hands on hips)/point, abena idle/ladle, pim idle/point, linus idle/lean, courier, cabman, constable, courier_fall, sorin_lying. `tools/art/fig_check.py`: worst idle-pair silhouette IoU **0.718** (ruth/constable; limit < 0.75), every sprite ≥ 8 interior details (min 8, sorin_lying). Shared zoom `SPZ = 0.66` (adult ≈ 620 px = 86 % of 720, head ≥ 38 px from the top, feet under the 200 px textbox); Pim 0.78 (61 %). Poses used in 16 show lines (Ione guard on landing and at the hook choice, lunge at SP2; Crane offer at SP1 and ch1b, tip across the Cut; Ruth write ×2; Abena ladle; Tamsin arms/lean; Pim point; Wren deadpan/delight alternating in the 8 skits; cabman/constable as the Tallied). 7 cut-ins redrawn 1280x240, no text. `grep -rn PLACEHOLDER game/ tools/art/make_fig.py` = 0. |
| P2 | done | see "Depth and set pieces" below |
| P4 | done | see "Continuity" below. Similes ≈ 5.0 / 1,000 words (my regex count: 77 in 15.5k words of quoted text), "the way you" 21 → **8**, total **16,143** words (lint). |

## Depth and set pieces (P2)
- Backgrounds (1440x810) drift with `bgc`: xalign 0.2 ↔ 0.8 over 30 s = 96 px / 30 s = **3.2 px/s**.
- 4 foreground layers, 2560x720, black, blurred 2 px (`game/images/fg/`): `fg_lamp_rail`, `fg_bollards`,
  `fg_gantry_iron`, `fg_booth_window`; transform `fgpan` 0.425 ↔ 0.575 over 30 s = 192 px / 30 s = **6.4 px/s = 2.0x**
  the background, same direction. Used in 11 scenes: booth ×4 (window), pier_nine ×4 (lamp/rail), SP1 + hold
  (bollards), forecast (bollards), gantry tilt + SP2 (gantry iron).
- Rain behind (`rain_far`, 720 px / 0.55 s) and in front (`rain_near`, 720 px / 0.32 s) of the figures in every
  outdoor night scene of the prologue and ch1c. Lamp glow is additive (`blend "add"`, `glow_at`).
- PLAN §9 shots added: **ferry-lamp parallax** (`ferry_lamps`, 1.7 px/s, SP1) and **water spray particles**
  (`spray_burst`, SnowBlossom, the constable's splash through the SP2 peak).

Moving layers in the three shots (speeds):

| shot | layers |
|---|---|
| sp1 | bg canal_night 3.2 px/s · ferry lamps 1.7 px/s · rain_far 1,309 px/s · water line 5.1 px/s · reflection bob ±3 px + alpha 0.7–0.95 / 3.4 s · punt bob ±4 px, ±0.6° / 3.4 s · additive lamp glow alpha 0.7–0.95 / 4 s · rain_near 2,250 px/s · fg bollards 6.4 px/s · camera slow push 1.00 → 1.10 over 14 s |
| sp2 | bg pier_nine 3.2 px/s · rain_far 1,309 px/s · Ione lunge slide 128 px in 0.18 s · clerk mid-fall 0.22 s · spray particles 220–520 px/s up · rain_near 2,250 px/s · fg gantry iron 6.4 px/s · camera push 1.00 → 1.04 over 6 s |
| forecast | bg pier_nine (desaturated) 3.2 px/s · far lance figure 2.5 px/s · near composite (body, Bollard Nine, red run) 5.0 px/s · rain_far / rain_near · fg bollards 6.4 px/s · camera push 1.25 over 6 s |

- **SP1** (prologue, mark `sp1` now on Crane's first line so his name plate is in the shot): Crane in the offer pose on
  a punt under his own lamp on a crook, low camera (figure top ≈ 38 px = 5 % of the frame), water line + rippled
  reflection, fg bollards. Camera/shake ops in SP1: cam_reset, cam_run, cam_reset, cam_whip, cam_tilt_up +
  **shake_small, vpunch, cam_slowpush, cam_pulse** = **9**.
- **SP2** (ch1c, mark `sp2`): Ione lunge (rotate −11°), lance ≈ 690 px on the diagonal, ≈ 8 px thick; the clerk mid-fall at
  the barb end; gantry iron in front; head inside the frame (top of head ≈ 48 px). Background is SIDE A's night pier.
- **Forecast**: one composite (`forecast_comp` + `forecast_far`): Sorin lying by Bollard Nine, the lance woman standing
  in the far plane, background desaturated, the one red accent is the run on the boards under his head. The old
  900x300 ghost rectangle is gone.
- 0 face-on idle sprites in the three shots (Crane offer, Ione lunge, courier_fall, Crane tip far, lying figure).

## Continuity (P4)
- One truth: on the page one man (the constable) goes into the canal and two walk away; Sorin's statement (ch1d) and
  the Gazette (ch1c) now say the same. Sorin's statement also says he rang three times (he does, ch1c).
- One count: Linus "Six days in the cold room", Ruth "in six nights" = the Gazette's SIX NIGHTS.
- ch1a "a quarter past three" → "twelve minutes past three".
- Ruth's order identical: "you ring the booth bell three times and you stay in the booth" in the prologue (the
  tidewarden quotes Calloway's orders), ch1a, ch1c and ch1d. ch1a wardens: "two to a stair, not one, from tonight"
  (they already walk in the prologue). Boathook: its corner by the door, everywhere.
- Not-hungry branch: no chopsticks, no empty pot (shared lines now work for both branches).
- "light-switch" → "gas-tap" (`grep -c light-switch` = 0); the generic "that's the strange thing about fights" line
  is now physical (his hands won't let go of the boathook).
- Repeats removed: "coat slipping off a hook" (kept prologue), "short and surprised" (kept prologue), the teacup
  (kept prologue), Ione's hair/eyes description (kept prologue; ch1c refers back to it).

## Sound (P6)
render_m1.py: every looping cue rendered L + 3 s tail and folded (tail summed over the head with a cos fade, 1.5 s);
pyloudnorm gain loop to **−16 LUFS**, true peak ≤ **−1.5 dBTP** (target −1); `alimiter` with `latency=1` (the seam
jumps 0.24/0.19 came from the limiter delay); fight stems share one gain from the full mix and have identical length
(2,565,818 frames); frame-drum keys 60–65 so every perc bar is > −45 dBFS, perc stem **−21.9 LUFS** (was −28.6);
main theme left hand completed to bar 24; clang limited; amb_water seam folded. **Short:** the 3 dB first-vs-last-bar
level heuristic fails on two cues: booth_night 14.9 dB (a whole-loop pad note, the seam itself is clean) and
echo_layer 12.6 dB (reversed piano, inherent). Music is still provisional (Parvez keep/redo pending; not asked again).

## Phone text (web build, measured)
Web build bd07bb8 in headless Chromium (Playwright, SwiftShader), `shots/dev/web/`, measured with `loop/iter_02/measure_text.py` and a row scan:
- 844x390 landscape, phone user agent + touch: the `small` variant is active (quick menu reads Back · Skip · Auto · Menu).
  Stage 693x390, scale 0.5417. Dialogue 30 px source → **16.2 px em**, ink height of a line (ascender top to descender
  bottom) **15 px**, ~11 px cap height. Name plate 36 → 19.5 px. Choice text 30 → 16.2 px. Quick menu 24 → **13.0 px
  em**, ink 10 px. Smallest text anywhere on the small variant is 24 px source = **13.0 px** (Lost & Found, Music
  Room, Credits, claim ticket, chapter number and the in-script notes were 18–22 and are now `dh_tsz()` ≥ 24 on phones).
  Contrast measured on the shot: dialogue (239,230,210) on the box (16,22,24) = **14.7:1**; quick menu (168,168,168) on (15,21,24) = **7.8:1**.
- 390x844 portrait: the full-screen rotate card (title 30 px, line 20 px, small line 18 px CSS px; light #e8dfc8 on #0b1116).
- Two web views hit the harness's 420 s timeout on this shared, CPU-starved machine; their screenshots were still
  taken after the QA_READY line / the card was up (see the .log next to each PNG).

## Side builder (SIDE A, P5)
READY at 13:52, merged at 13:53 (`ee09989`): 8 period backgrounds (pre-1910, Cleveland CC0 / Met Open Access, one
night palette, 1440x810 + 1280x720 drop-ins; canal_night replaced too because it was a modern photo, booth()
re-rendered for its window), 2 OFL licence files, `art_src/CREDITS_bg.md` pasted into CREDITS.md with the old photo
rows removed.

## Known issues
- Figures are readable cut-outs but still angular (square shoulders, stick-like forearms at close range); the
  lying figure in the forecast reads as a body mostly through the red run and the context.
- Rain front/behind and fg layers are in the prologue and ch1c night scenes; ch1a/ch1b/ch1d night scenes still have
  one rain layer.
- Two cues miss the 3 dB first-vs-last heuristic (above).
- heavyq was jammed (tickets waiting since 13:00); check.sh, release and shots ran with `nice -n 19` directly
  (free 4.9 GB).
- loop/iter_01/qa.md (QA 01's final report, left uncommitted in the working tree) is committed with this hand-off.

## check.sh
```
== lint
LINT: ok
  The game contains 833 dialogue blocks, containing 16,143 words and 83,942
  characters, for an average of 19.4 words and 101 characters per block.
== banned terms
BANNED: ok
== clues planted in M1 (clue(n) calls)
CLUES: ok (1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19)
== autoplay (every M1 path must reach its ending)
  main_ione -> M1  ok (7 menus)
  main_tamsin -> M1  ok (7 menus)
  be01 -> BE01  ok (2 menus)
  be02 -> BE02  ok (3 menus)
  be03 -> BE03  ok (6 menus)
  be04 -> BE04  ok (5 menus)
  pro_booth -> M1  ok (6 menus)
  ch1_nothungry -> M1  ok (7 menus)
== title-menu screens (round 1 shipped a crash here that no test opened)
  lostfound -> screen shot  ok
  musicroom -> screen shot  ok
  credits -> screen shot  ok
== exceptions in any run log
  none
ALL OK
```
