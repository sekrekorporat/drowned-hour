# Art credits, round 5 (to paste into CREDITS.md)

**Own work (procedural, drawn in code; no source images, no AI, nothing traced, no reference frame used as a base), same licence as the game:**

- Chart insert `game/images/inserts/map_pins.jpg` (redrawn to the canon: the Cut, the stairs Lampwick, Stockade, Cooper's, Tallow, the ringed 9 at Pier Nine). Drawn by `tools/art/make_art5.py`.
- Ledger overlays `game/images/fx/ledger_line_1.png` … `ledger_line_4.png` (moved inside x 500-1240, y 90-520; line 4's text unchanged). Drawn by `tools/art/make_art5.py`.
- Peak inserts `game/images/inserts/sp3_crane_low.jpg`, `joss_echo.jpg` (the background of joss_echo is the game's own `bg/pier_nine.jpg`, blurred and darkened) and the overlay `game/images/fx/constance_bow_ione.png`. Drawn by `tools/art/make_art5.py`.
- Busts `game/images/bust/crane.png`, `crane_smile.png`, `crane_cold.png` (brim-shadow band removed, eyes lifted) and the new `abena.png`, `abena_worried.png`, `linus.png`, `linus_keen.png`. Drawn by `tools/art/make_bust.py`.
- Night 4 set: `game/images/bg/lighthouse_lamp.jpg` + `_wide`, `bg/market_low_water.jpg` + `_wide`, `fg/market_lanterns.png`, `sprites/echo_sellers_a.png`, `echo_sellers_b.png`, `inserts/lamp_glasses.jpg`, `inserts/ione_eyes_1.jpg`, `ione_eyes_2.jpg`. Drawn by `tools/art/make_night4.py`. The two rooms are own drawing: the museum search below found no usable public-domain picture.
- Sprites `game/images/sprites/thrall_a.png`, `thrall_b.png` (two dockers, eyes shut, one hand out). Drawn by `tools/art/make_fig.py` (new kinds `docker_a`, `docker_b`).

**Third-party material used in round 5:**

| what | where | licence as stated | re-checked |
|---|---|---|---|
| Cormorant Garamond (lettering on map_pins, ledger lines, lamp_glasses tags) | already in the game, `game/fonts/CormorantGaramond-*.ttf` with `game/fonts/OFL-CormorantGaramond.txt` | SIL Open Font License 1.1 | 2026-12-07: `https://raw.githubusercontent.com/CatharsisFonts/Cormorant/master/OFL.txt` ("licensed under the SIL Open Font License, Version 1.1") and Google Fonts `ofl/cormorantgaramond/METADATA.pb` (`license: "OFL"`) |

No other third-party picture, texture or font is in any round-5 file.

**Searched and not used (2026-12-07, `tools/art/bg_fetch5.py`, Met + Cleveland open-access APIs, CC0 filter):** slot "lamp" (lighthouse lamp room, 13 candidates: cigarette cards, souvenir spoons, unrelated paintings) and slot "basin" (drained harbour / low water). None showed the room the spec asks for, so both rooms were drawn instead. Downloads stayed in `art_src/dl5/` (git-ignored) and are not in the build.
