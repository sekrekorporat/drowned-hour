READY
SIDE A · iteration 04 · branch `side/04a` (head d401b84, pushed) · built 2026-12-06 21:38-22:03 SGT

Items 1-4 of Package 5 are complete, plus item 5 (10 more faces) and the optional item 6 (forecast redraw). No .rpy, no CREDITS.md, no state.json touched; `make_ui.py` untouched; `refs/` not committed. S$0: own procedural drawing plus three CC0 museum prints.

## What changed
- **1. Bust bottom fade** (`make_bust.py`, `FADE = 100`): every bust's lowest 100 source px fade linearly to alpha 0; all 20 busts re-rendered, same names, 800x900. The bottom row is alpha 0 on all 20 (checked). `make_inserts.py` sets `MB.FADE = 0` so inserts drawn with the bust machinery are not faded.
- **2. Scenery and Crane** (`make_scenery4.py` new, `make_fig.py`):
  - `fx/chase_piers.png` 2560x720: 3 different piers (146/130/118 px wide: ring and moss, lamp bracket, crack and weed) in coursed stone, waterline stain, arch springers and a solid spandrel band at y=0-140. Seamless: column 2559 = column 0, and the wrap step (c2558 to c0) is 1.09/255 against a typical neighbouring step of 0.67.
  - `fx/ferry_bow.png` 1280x200: rail on posts, lamp on a post with its glow, a bell, wet deck planks converging to the bow, a blurred warm sheen (no rectangles, no dashes).
  - `fx/bridge_parapet.png` 1280x720: coping and parapet band at y=300-330, coursed spandrel, one segmental arch (span 940 px, crown y 420, voussoir ring and keystone) unbroken below. The arch opening and the sky are transparent. Lamp standard on the parapet at x=190.
  - `sprites/crane_bridge.png` (new pose: ticket punch in hand). The top hat is redrawn on `crane.png`, `crane_offer.png`, `crane_tip.png` (curled brim, banded crown, brim shadow; tip pose holds it in the hand) to match the bust.
  - `fx/ledger_line_1..4.png` 1280x720 transparent: #7fe0a0 core 3 px + 14 px glow, 640-900 px long, each at a different height and angle, with a sum written along it ("iii h. xi m. carried", "less one tide", "x 12 bells = one year", "Paid: the next birthday").
- **3. Rooms** (`bg_fetch4.py` fetch and re-check, `bg_grade.sh`): `barge_cabin` (Rembrandt, office mode, one warm lamp glow by the window, mean 37.5), `bell_stair` (Quaglio's outer staircase under a Gothic arch, etch mode, mean 32.1), `exchange_hall` (Duclos "Le Bal Paré", a ballroom with five chandeliers, each given a warm glow, office mode, mean 61.8). Each comes as 1280x720 + `_wide` 1440x810. A Bibiena vaulted hall was graded too and dropped: no chandeliers, and its glows floated in the air.
- **4. Inserts** (`make_inserts4.py` new, 1280x720 JPG q88, 116-156 KB):
  - `ione_kneel`: Ione's eyes just over the counter edge, level with Sorin's wrist lying on it, his fingers hanging over the edge.
  - `map_pins`: harbour chart with soundings and compass; piers 1-9; four brass pins on a red thread in a line ending on pier 9, which is ringed.
  - `rsvp_card`: violet-edged card, legible "RSVP, signature in ink, please", a pen.
  - `bell_falling`: bronze bell from below, tipped, mouth and clapper toward us; speed lines, ghost trail and grit.
  - `white_strand`: dark hair, one white strand past the ear, a pearl stud.
  - `guest_book`: open ledger, a column of signatures with times, the last one still wet (gloss and a bead), and a pen with a drop at the nib.
  - `gala_gloves`: Crane's grey kid glove offered palm up, tailcoat and shirt cuff, chandelier bokeh behind.
- **5. Faces** (800x900):
  - `pell`, `pell_stern`: bald grey head, side hair, grey walrus moustache, black double-breasted greatcoat, 2x4 brass buttons, watch chain, stand collar, white stock; older sloped shoulders, slightly turned.
  - `hester`, `hester_smile`: high hair knot, high collar trimmed violet, violet brooch, pince-nez on a chain, pen behind the ear; the smile stays off the eyes.
  - `ione_soft`; `ione_after`: colour back in the face, darker lips, a soft blush.
  - `tamsin_tired` (heavy lids, shadows); `tamsin_reckon` (irises #7fe0a0 with a glow).
  - `crane_cold`; `wren_sad` (a tear).
- **6. Forecast redraw** (optional, done; `make_fig.py` `sorin_lying`, `make_fig_scenes.py` `do_forecast`). Same file names and sizes, `fx/forecast_comp.png` and `fx/forecast_far.png` 1280x720:
  - The body lies flat ON the boards: its lowest opaque point is 4 px above the board line, y=470.
  - The far figure's lance shaft and barb are inside the frame (tip at y=28). The figure moved to x=900 so it no longer overlaps the body.
  - Bollard Nine is now a squat domed post (104x80) with a cross-pin and a painted 9.
  - `sprites/sorin_lying.png` re-rendered from the same code (now 949x342, was 970x649, limbs laid along the body). MAIN: if it is shown anywhere other than through `forecast_comp`, check its placement (`core.rpy:437`, `image sorin_lying`). `fig_check.py`: FIG CHECK OK.
- **Checks updated:**
  - `bust_check.py`: 20 busts; IoU over 6 neutral busts (ione, tamsin, crane, ruth, pell, hester); bottom row alpha = 0.
  - `insert_check.py`: +7 inserts; +3 rooms with per-room luminance ranges (barge_cabin 25-50, bell_stair 18-60, exchange_hall 40-90).

## Files
- tools/art/: make_bust.py, make_fig.py, make_fig_scenes.py, make_inserts.py (FADE=0 only), bust_check.py, insert_check.py; new make_scenery4.py, make_inserts4.py, bg_fetch4.py
- game/images/bust/: all 20 (10 re-rendered with the fade + 10 new: pell, pell_stern, hester, hester_smile, ione_soft, ione_after, tamsin_tired, tamsin_reckon, crane_cold, wren_sad)
- game/images/sprites/: crane.png, crane_offer.png, crane_tip.png, crane_bridge.png (new), sorin_lying.png
- game/images/fx/: chase_piers.png, ferry_bow.png, bridge_parapet.png, ledger_line_1..4.png (new); forecast_comp.png, forecast_far.png
- game/images/bg/: barge_cabin, bell_stair, exchange_hall (+ _wide)
- game/images/inserts/: ione_kneel, map_pins, rsvp_card, bell_falling, white_strand, guest_book, gala_gloves
- art_src/: CREDITS_art4.md (MAIN pastes into CREDITS.md), inserts_subject.json, sheet4_busts.jpg, sheet4_scenery.jpg, sheet4_rooms.jpg, sheet4_inserts.jpg, sheet4_forecast.jpg (all opened with view_image before READY)
- Sizes (identify): fx strips 2560x720 / 1280x200 / 1280x720, ledger lines 1280x720, busts 800x900, inserts 1280x720, rooms 1280x720 + 1440x810. Largest new file: exchange_hall_wide.jpg 409 KB. Nothing in game/images is over 1 MB.

## Missing
- Nothing from items 1-6.
- Far figures are not redrawn cast-wide (look rule: waiting for Parvez's answer to the look sheet, msg 38708). The Crane sprites only got the hat and the new bridge pose.

## bust_check.py
```
OK   ione          size 800x900    107 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 10  bottom alpha 0
OK   ione_hungry   size 800x900    109 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 12  bottom alpha 0
OK   ione_soft     size 800x900    105 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 11  bottom alpha 0
OK   ione_after    size 800x900    112 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 9  bottom alpha 0
OK   tamsin        size 800x900    109 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 12  bottom alpha 0
OK   tamsin_grin   size 800x900    111 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 13  bottom alpha 0
OK   tamsin_tired  size 800x900    108 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 12  bottom alpha 0
OK   tamsin_reckon size 800x900    109 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 12  bottom alpha 0
OK   crane         size 800x900     86 KB  head 330 px (crown 236, chin 566, chin from pixels 565)  face marks 11  bottom alpha 0
OK   crane_smile   size 800x900     86 KB  head 330 px (crown 236, chin 566, chin from pixels 565)  face marks 12  bottom alpha 0
OK   crane_cold    size 800x900     85 KB  head 330 px (crown 236, chin 566, chin from pixels 565)  face marks 12  bottom alpha 0
OK   ruth          size 800x900    101 KB  head 326 px (crown 146, chin 472, chin from pixels 471)  face marks 11  bottom alpha 0
OK   ruth_stern    size 800x900    101 KB  head 326 px (crown 146, chin 472, chin from pixels 471)  face marks 11  bottom alpha 0
OK   wren          size 800x900    108 KB  head 312 px (crown 176, chin 488, chin from pixels 487)  face marks 15  bottom alpha 0
OK   wren_delight  size 800x900    113 KB  head 312 px (crown 176, chin 488, chin from pixels 487)  face marks 15  bottom alpha 0
OK   wren_sad      size 800x900    111 KB  head 312 px (crown 176, chin 488, chin from pixels 487)  face marks 15  bottom alpha 0
OK   pell          size 800x900     97 KB  head 322 px (crown 196, chin 518, chin from pixels 526)  face marks 12  bottom alpha 0
OK   pell_stern    size 800x900     97 KB  head 322 px (crown 196, chin 518, chin from pixels 526)  face marks 13  bottom alpha 0
OK   hester        size 800x900     90 KB  head 316 px (crown 168, chin 484, chin from pixels 483)  face marks 9  bottom alpha 0
OK   hester_smile  size 800x900     91 KB  head 316 px (crown 168, chin 484, chin from pixels 483)  face marks 9  bottom alpha 0
OK   IoU ione   / tamsin = 0.699 (< 0.80)
OK   IoU ione   / crane  = 0.750 (< 0.80)
OK   IoU ione   / ruth   = 0.718 (< 0.80)
OK   IoU ione   / pell   = 0.790 (< 0.80)
OK   IoU ione   / hester = 0.782 (< 0.80)
OK   IoU tamsin / crane  = 0.740 (< 0.80)
OK   IoU tamsin / ruth   = 0.764 (< 0.80)
OK   IoU tamsin / pell   = 0.703 (< 0.80)
OK   IoU tamsin / hester = 0.702 (< 0.80)
OK   IoU crane  / ruth   = 0.739 (< 0.80)
OK   IoU crane  / pell   = 0.769 (< 0.80)
OK   IoU crane  / hester = 0.753 (< 0.80)
OK   IoU ruth   / pell   = 0.697 (< 0.80)
OK   IoU ruth   / hester = 0.621 (< 0.80)
OK   IoU pell   / hester = 0.760 (< 0.80)
ALL OK
exit 0
```

## insert_check.py
```
bite             1280x720 JPEG RGB   116 KB  subject 100% of height  OK
loaf             1280x720 JPEG RGB   132 KB  subject  63% of height  OK
tiller           1280x720 JPEG RGB   146 KB  subject  74% of height  OK
almanac_page     1280x720 JPEG RGB   151 KB  subject  92% of height  OK
sp2_eyes_streak  1280x720 JPEG RGB   127 KB  subject 100% of height  OK
sp2_barb_wrist   1280x720 JPEG RGB   129 KB  subject 100% of height  OK
sp1_crane_close  1280x720 JPEG RGB   125 KB  subject 100% of height  OK
coin_palm        1280x720 JPEG RGB   115 KB  subject 100% of height  OK
watch_stopped    1280x720 JPEG RGB   120 KB  subject  88% of height  OK
bell_rope        1280x720 JPEG RGB   120 KB  subject 100% of height  OK
cuff_marks       1280x720 JPEG RGB   109 KB  subject  43% of height  OK
punch            1280x720 JPEG RGB   111 KB  subject  83% of height  OK
lance_barb       1280x720 JPEG RGB   131 KB  subject  93% of height  OK
noodle_bowl      1280x720 JPEG RGB   127 KB  subject  93% of height  OK
gazette          1280x720 JPEG RGB   153 KB  subject  95% of height  OK
ione_kneel       1280x720 JPEG RGB   117 KB  subject  69% of height  OK
map_pins         1280x720 JPEG RGB   135 KB  subject  94% of height  OK
rsvp_card        1280x720 JPEG RGB   135 KB  subject  76% of height  OK
bell_falling     1280x720 JPEG RGB   118 KB  subject  76% of height  OK
white_strand     1280x720 JPEG RGB   133 KB  subject 100% of height  OK
guest_book       1280x720 JPEG RGB   156 KB  subject  89% of height  OK
gala_gloves      1280x720 JPEG RGB   122 KB  subject  68% of height  OK
bakery           1280x720   295 KB  mean lum 35.3 (18-60)  OK
bakery_wide      1440x810   384 KB  mean lum 35.3 (18-60)  OK
arcades          1280x720   277 KB  mean lum 34.4 (18-60)  OK
arcades_wide     1440x810   367 KB  mean lum 34.4 (18-60)  OK
old_bridge       1280x720   377 KB  mean lum 36.2 (18-60)  OK
old_bridge_wide  1440x810   481 KB  mean lum 36.2 (18-60)  OK
barge_cabin      1280x720   279 KB  mean lum 37.5 (25-50)  OK
barge_cabin_wide 1440x810   374 KB  mean lum 37.5 (25-50)  OK
bell_stair       1280x720   237 KB  mean lum 32.1 (18-60)  OK
bell_stair_wide  1440x810   315 KB  mean lum 32.1 (18-60)  OK
exchange_hall    1280x720   299 KB  mean lum 61.8 (40-90)  OK
exchange_hall_wide 1440x810   409 KB  mean lum 61.8 (40-90)  OK
ALL OK
exit 0
```

## Pier seam
```
pier seam mean |col0-col2559| = 0.0 /255 (<4)
wrap step |c2558-c0| 1.09/255, typical neighbouring-column step 0.67/255
```

## Backgrounds (licence fields re-read from the museum APIs today, 2026-12-06 ~21:57 SGT, `python3 tools/art/bg_fetch4.py check`)
| file | title | artist | year | institution | record | licence as stated | modern objects |
|---|---|---|---|---|---|---|---|
| barge_cabin | St. Jerome in a Dark Chamber | Rembrandt (Rembrandt van Rijn) | 1642 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/391693 | Public Domain / Met Open Access (CC0), API isPublicDomain = True | 0 |
| bell_stair | Outer Staircase of a Gothic Ruin | Domenico Quaglio | 1830 | The Cleveland Museum of Art | https://clevelandart.org/art/1980.218 | CC0, API share_license_status = CC0 | 0 |
| exchange_hall | Le Bal Paré | Antoine Jean Duclos, after Augustin de Saint-Aubin | 1774 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/423433 | Public Domain / Met Open Access (CC0), API isPublicDomain = True | 0 |

```
barge_cabin met:391693 isPublicDomain = True | date 1642
bell_stair cma:149998 share_license_status = CC0 | date 1830
exchange_hall met:423433 isPublicDomain = True | date 1774
exchange_hall_bibiena cma:137151 share_license_status = CC0 | date 1725–50(?)   (graded, not used)
```

## Test
- `tools/check.sh quick` via heavyq (vn-build04a): ALL OK (quick), run at 22:01-22:02 on 07648c5 + the forecast files. d401b84 changes only images and tools/art, no .rpy. A re-run on d401b84 is queued behind heavyq main27, log ~/.tmp/vn_side04a_lint3.log.
- bust_check.py ALL OK; insert_check.py ALL OK; fig_check.py FIG CHECK OK; pier seam < 4/255; no file > 1 MB.
- Lint only, as the spec says (no deploy, no build).
- Commits on side/04a: d401b84 art: forecast redraw (iter_04 P5 item 6): body flat on the boards, lance and barb in frame, squat Bollard Nine with cross-pin and painted 9; sorin_lying sprite re-rendered;07648c5 art: round-4 SIDE A package (iter_04 P5 items 1-5);
