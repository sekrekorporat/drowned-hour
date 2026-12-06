# Art credits, round 3 (to paste into CREDITS.md)

**Own work (procedural, no source images, no AI):** dialogue busts `game/images/bust/*.png` (10: ione, ione_hungry, tamsin, tamsin_grin, crane, crane_smile, ruth, ruth_stern, wren, wren_delight) drawn by `tools/art/make_bust.py`; close-up inserts `game/images/inserts/*.jpg` (bite, loaf, tiller, almanac_page, sp2_eyes_streak, sp2_barb_wrist, sp1_crane_close, coin_palm, watch_stopped, bell_rope, cuff_marks, punch, lance_barb, noodle_bowl, gazette) drawn by `tools/art/make_inserts.py`. Made for THE DROWNED HOUR, same licence as the game.

**New backgrounds** (public-domain prints, CC0 open-access records, graded to the night palette by `tools/art/bg_grade.sh` etch mode; the warm lamp glow in `bakery` and `arcades` is our addition, not in the original):

| file | title | artist | year | institution | record | licence as stated | modern objects |
|---|---|---|---|---|---|---|---|
| bg/bakery.jpg, bakery_wide.jpg | The Kitchen | James McNeill Whistler (American, 1834–1903) | 1858 | The Cleveland Museum of Art | https://clevelandart.org/art/1942.762 | CC0 (Open Access) | 0 |
| bg/arcades.jpg, arcades_wide.jpg | The New Bridge and the Samaritaine seen from under the First Arch of the Exchange Bridge, Paris | Charles Meryon (French, 1821–1868) | 1855 | The Cleveland Museum of Art | https://clevelandart.org/art/1954.902 | CC0 (Open Access) | 0 |
| bg/old_bridge.jpg, old_bridge_wide.jpg | Venetian Canal and Bridges | Robert Frederick Blum (American, 1857–1903) | 1886 | The Cleveland Museum of Art | https://clevelandart.org/art/1920.1307 | CC0 (Open Access) | 0 |

Licence fields re-read from the museum API on 2026-12-06 (`python3 tools/art/bg_fetch3.py check`): all three `share_license_status = CC0`.
