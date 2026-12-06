READY
SIDE A · iteration 03 · branch `side/03a` (head acbefd2, pushed) · built 2026-12-06 16:26-17:36 SGT

Items 1-4 of Package 5 are complete (busts, Night 2 inserts + close cuts, Night 2 backgrounds, Night 1 inserts). Items 5-6 (far-shot figures, forecast redraw) are not delivered (see "Missing"). No .rpy and no CREDITS.md touched; nothing outside the Package 5 file list.

## What changed
- **Busts** (`tools/art/make_bust.py`, new procedural drawing): 10 transparent 800x900 PNGs in the round-2 lamplit paper-cut style, built from Bezier curves (no rectangles): almond eyes with lids, irises, pupils and one light each; tapered brows; lipped mouths; nose bridge light; warm rim on the lamp side, cool rim on the other. Two expressions per lead: Ione neutral / hungry (brighter ember irises, fangs), Tamsin neutral / grin, Crane neutral / smile (brim shadow over the eyes), Ruth neutral / stern, Wren deadpan / delight. Each lead has its own silhouette (asymmetric shoulders, hat/hair shape), checked by IoU. Head height is stored in the PNG (`dh_head` = crown,chin,cx) for the 2.4x ratio check.
- **Night 2 inserts** (`tools/art/make_inserts.py`, new): 7 opaque 1280x720 JPG q88 drawn with the bust machinery on a painted night ground: `bite` (wrist turned up, two marks with one bead each, Ione's mouth with two long teeth at the top edge; no gore), `loaf` (scored loaf on a peel, flour, water coming over the sill), `tiller` (two fists on the tiller bar, rain), `almanac_page` (ruled page, column of high-water times, a corrected entry, ink blot), `sp2_eyes_streak` (Ione's ember eyes, one lance-light streak edge to edge), `sp2_barb_wrist` (the barb hooked over an open hand's wrist, spray off the shaft), `sp1_crane_close` (hat brim, eyes in its shadow, jaw lit warm from below left, gloved hand holding the ticket punch with a punched ticket). Subject boxes in `art_src/inserts_subject.json`.
- **Night 1 inserts** (same script): `coin_palm` (warm brass coin with a wave mark in an open palm), `watch_stopped` (pocket watch stopped at eleven past three, as Pell's watch in ch1; water beads inside the glass, a crack), `bell_rope` (a fist on the bell rope under the brass bell), `cuff_marks` (a cuff pulled back from a wrist, two healed pale marks), `punch` (gloved hand, ticket punch, punched ticket), `lance_barb` (lance head, barb and brass collar in the rain), `noodle_bowl` (stall noodles, egg, chopsticks, steam), `gazette` (THE GAZETTE, headline "HARBOURMASTER PELL CUTS THE RIBBON" after ch1's line about the Gazette's picture of Pell; body text is ruled lines, no readable copy).
- **Night 2 backgrounds** (`tools/art/bg_fetch3.py` fetch + re-check, `bg_grade.sh` etch mode): `bakery`, `arcades`, `old_bridge` (+ `_wide` 1440x810), all pre-1910 prints with CC0 records at the Cleveland Museum of Art; warm lamp glow added in `bakery` (window-side lamp) and `arcades` (the hanging lantern).
- Checks: `tools/art/bust_check.py` (size, head >= 300 px with chin re-measured from pixels, >= 5 face marks, pairwise silhouette IoU of the 4 leads < 0.80) and `tools/art/insert_check.py` (insert size/format/<= 300 KB/subject >= 40 % of height; background sizes, mean luminance 18-60, <= 1 MB).

## Files
- tools/art/make_bust.py, make_inserts.py, bg_fetch3.py, bust_check.py, insert_check.py (new)
- game/images/bust/ione.png, ione_hungry.png, tamsin.png, tamsin_grin.png, crane.png, crane_smile.png, ruth.png, ruth_stern.png, wren.png, wren_delight.png
- game/images/inserts/bite.jpg, loaf.jpg, tiller.jpg, almanac_page.jpg, sp2_eyes_streak.jpg, sp2_barb_wrist.jpg, sp1_crane_close.jpg, coin_palm.jpg, watch_stopped.jpg, bell_rope.jpg, cuff_marks.jpg, punch.jpg, lance_barb.jpg, noodle_bowl.jpg, gazette.jpg
- game/images/bg/bakery.jpg, bakery_wide.jpg, arcades.jpg, arcades_wide.jpg, old_bridge.jpg, old_bridge_wide.jpg
- art_src/CREDITS_art3.md, art_src/inserts_subject.json, art_src/sheet3_bust.jpg, sheet3_inserts.jpg, sheet3_bg.jpg (all three sheets viewed before READY)
- largest file: old_bridge_wide.jpg 481 KB (nothing over 1 MB; every insert <= 158 KB)

## Missing (items 5-6, not needed for READY)
- far-shot figures: tidewarden, baker, dace, crane_leap
- forecast redraw: fx/forecast_comp.png, fx/forecast_far.png unchanged. A redraw was tried at 17:12 with the bust machinery and reverted: at far-shot scale its rims are too thick and the figures read as blocks, worse than now. Next round: draw it in make_fig_scenes.py with a scale-aware rim (about 2 px at that size).

## bust_check.py
```
OK   ione          size 800x900    106 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 10
OK   ione_hungry   size 800x900    108 KB  head 336 px (crown 112, chin 448, chin from pixels 447)  face marks 12
OK   tamsin        size 800x900    109 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 12
OK   tamsin_grin   size 800x900    111 KB  head 318 px (crown 178, chin 496, chin from pixels 495)  face marks 13
OK   crane         size 800x900     85 KB  head 330 px (crown 236, chin 566, chin from pixels 565)  face marks 11
OK   crane_smile   size 800x900     86 KB  head 330 px (crown 236, chin 566, chin from pixels 565)  face marks 12
OK   ruth          size 800x900    100 KB  head 326 px (crown 146, chin 472, chin from pixels 471)  face marks 11
OK   ruth_stern    size 800x900    100 KB  head 326 px (crown 146, chin 472, chin from pixels 471)  face marks 11
OK   wren          size 800x900    107 KB  head 312 px (crown 176, chin 488, chin from pixels 487)  face marks 15
OK   wren_delight  size 800x900    112 KB  head 312 px (crown 176, chin 488, chin from pixels 487)  face marks 15
OK   IoU ione   / tamsin = 0.704 (< 0.80)
OK   IoU ione   / crane  = 0.758 (< 0.80)
OK   IoU ione   / ruth   = 0.720 (< 0.80)
OK   IoU tamsin / crane  = 0.752 (< 0.80)
OK   IoU tamsin / ruth   = 0.773 (< 0.80)
OK   IoU crane  / ruth   = 0.747 (< 0.80)
ALL OK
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
bakery           1280x720   295 KB  mean lum 35.3  OK
bakery_wide      1440x810   384 KB  mean lum 35.3  OK
arcades          1280x720   277 KB  mean lum 34.4  OK
arcades_wide     1440x810   367 KB  mean lum 34.4  OK
old_bridge       1280x720   377 KB  mean lum 36.2  OK
old_bridge_wide  1440x810   481 KB  mean lum 36.2  OK
ALL OK
```

## Backgrounds (licence re-read from the museum API today: `python3 tools/art/bg_fetch3.py check` -> all `share_license_status = CC0`; record pages answer HTTP 200)
| file | title | artist | year | record | licence | mean lum | modern objects |
|---|---|---|---|---|---|---|---|
| bakery(+_wide) | The Kitchen | James McNeill Whistler | 1858 | https://clevelandart.org/art/1942.762 | CC0 | 35.3 | 0 |
| arcades(+_wide) | The New Bridge and the Samaritaine seen from under the First Arch of the Exchange Bridge, Paris | Charles Meryon | 1855 | https://clevelandart.org/art/1954.902 | CC0 | 34.4 | 0 |
| old_bridge(+_wide) | Venetian Canal and Bridges | Robert Frederick Blum | 1886 | https://clevelandart.org/art/1920.1307 | CC0 | 36.2 | 0 |

## Test
Lint only, as the spec asks (`heavyq vn-side03a -- tools/check.sh quick` on side/03a, 17:18; it waited behind other heavyq jobs):
```
== lint
LINT: ok
  The game contains 833 dialogue blocks, containing 16,143 words and 83,942
  characters, for an average of 19.4 words and 101 characters per block.
== banned terms
BANNED: ok
== clues planted in M1 (clue(n) calls)
CLUES: ok (1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19)
ALL OK (quick)
```
No .rpy changed on side/03a. Merge check at 17:13 against the new origin/main c9f8396 (MAIN's staging): `git merge-tree` is clean, and no file is touched on both sides. Every name MAIN's kit asks for exists here: busts ione/ione_hungry/tamsin/tamsin_grin/crane/crane_smile/ruth/ruth_stern/wren/wren_delight, all 15 inserts, bg bakery/arcades/old_bridge(_wide). Not here: ione_guard, tamsin_lean, crane_offer, ruth_write (not in this spec's bust list) and sprites tidewarden/baker/dace/crane_leap (item 5). For all of these MAIN's kit falls back to round-2 art.

## For MAIN at minute 75
- `git fetch origin && git merge origin/side/03a` (only new files plus tools/art scripts; no overlap with MAIN's packages).
- Paste `art_src/CREDITS_art3.md` into CREDITS.md (SIDE A did not touch CREDITS.md).
- Image names for the script: `bust/<name>.png`, `inserts/<name>.jpg`, `bg/bakery|arcades|old_bridge(_wide).jpg`. Bust head heights: 312-336 px of 900 (crown/chin in the PNG text `dh_head`).
- Re-render: `python3 tools/art/make_bust.py`, `python3 tools/art/make_inserts.py`; sources for the backgrounds are re-fetched with `python3 tools/art/bg_fetch3.py get` (art_src/dl3/ is not committed; a copy of the downloads and sources.json is kept at /work/vn-art-src/dl3_iter03/; the build03a worktree is removed).
