# Art credits, round 4 (to paste into CREDITS.md)

**Own work (procedural, no source images, no AI, nothing traced), same licence as the game:**

- Dialogue busts `game/images/bust/*.png`: 10 new (pell, pell_stern, hester, hester_smile, ione_soft, ione_after, tamsin_tired, tamsin_reckon, crane_cold, wren_sad); all 20 busts re-rendered with the bottom 100 px fade. Drawn by `tools/art/make_bust.py`.
- Crane sprites `game/images/sprites/crane.png`, `crane_offer.png`, `crane_tip.png` (top hat redrawn), `crane_bridge.png` (new). Drawn by `tools/art/make_fig.py`.
- Scenery strips `game/images/fx/chase_piers.png`, `ferry_bow.png`, `bridge_parapet.png` and ledger overlays `fx/ledger_line_1.png` … `ledger_line_4.png`. Drawn by `tools/art/make_scenery4.py`. Lettering in Cormorant Garamond (OFL, already credited).
- Close-up inserts `game/images/inserts/` ione_kneel, map_pins, rsvp_card, bell_falling, white_strand, guest_book, gala_gloves. Drawn by `tools/art/make_inserts4.py` (ione_kneel re-uses the game's own ione bust). Lettering in Cormorant Garamond (OFL).

**New backgrounds** (public-domain prints and drawings with CC0 open-access records, graded by `tools/art/bg_grade.sh`; the warm lamp and chandelier glows are our addition, not in the originals):

| file | title | artist | year | institution | record | licence as stated | modern objects |
|---|---|---|---|---|---|---|---|
| bg/barge_cabin.jpg, barge_cabin_wide.jpg | St. Jerome in a Dark Chamber | Rembrandt (Rembrandt van Rijn) (Dutch, 1606–1669) | 1642 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/391693 | Public Domain, Met Open Access (CC0); API `isPublicDomain: true` | 0 |
| bg/bell_stair.jpg, bell_stair_wide.jpg | Outer Staircase of a Gothic Ruin | Domenico Quaglio (German, 1787–1837) | 1830 | The Cleveland Museum of Art | https://clevelandart.org/art/1980.218 | CC0 (Open Access); API `share_license_status: CC0` | 0 |
| bg/exchange_hall.jpg, exchange_hall_wide.jpg | Le Bal Paré | Antoine Jean Duclos (French, 1742–1795), after Augustin de Saint-Aubin | 1774 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/423433 | Public Domain, Met Open Access (CC0); API `isPublicDomain: true` | 0 |

Licence fields re-read from the museum APIs on 2026-12-06 (`python3 tools/art/bg_fetch4.py check`): barge_cabin and exchange_hall `isPublicDomain = True`, bell_stair `share_license_status = CC0`.
