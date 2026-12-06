# Credits — THE DROWNED HOUR (M1)

Everything in this build is free to use. No paid or AI-generated art, music or text services were used.
The same list is in the game under **Credits** on the title screen.

## Story, script, direction
- Story, characters and script: original work for Parvez (@haenemn), written by Sekre Korporat. See LICENSE.
- Craft benchmark (structure only, no names, terms or assets borrowed): see `research.md`.

## Engine and tools
- Ren'Py 8.6.2, MIT licence and others — https://www.renpy.org/ (licence: https://www.renpy.org/doc/html/license.html)
- sfizz (SFZ sampler, used offline to render the music), BSD-2-Clause — https://sfz.tools/sfizz/
- ImageMagick (Apache-2.0-style licence), FFmpeg (LGPL), Python/NumPy/Pillow — offline asset tools only.

## Fonts (SIL Open Font License 1.1)
- Cormorant Garamond — Christian Thalmann (Catharsis Fonts) — https://github.com/CatharsisFonts/Cormorant
- IBM Plex Sans Condensed, IBM Plex Mono — IBM — https://github.com/IBM/plex
- Licence texts travel with the fonts: `game/fonts/OFL-CormorantGaramond.txt`, `game/fonts/OFL-IBMPlex.txt`.

## Music (composed for this game; rendered from free sample libraries)
All 10 cues (`game/audio/music/`) are original compositions made with `music_src/render_m1.py`.
Instrument samples:
- VSCO 2 Community Edition — Versilian Studios, **CC0** — https://github.com/sgossner/VSCO-2-CE
- VCSL (Versilian Community Sample Library) — Versilian Studios, **CC0** — https://github.com/sgossner/VCSL
- Salamander Grand Piano — Alexander Holm, **CC-BY 3.0** — https://archive.org/details/SalamanderGrandPianoV3

## Sound effects
The 18 base effects in `game/audio/sfx/` are procedurally synthesised by `tools/sfx/make_sfx.py` (own work, CC0); the round 4 additions are listed under "Round 4 sound".

## Backgrounds (round 2: period art, one night palette)

Replaced in round 2 (SIDE A 02) with paintings, drawings and prints made before 1910, from museums whose own
record publishes the image as CC0 / open access. Each was cropped to 16:9 and graded by one script,
`tools/art/bg_grade.sh`, to one palette (night blue-green #03080b to #5f8f96, lamps #eeb25a, vignette, fine grain).
Sources were fetched with `tools/art/bg_fetch2.py` (Cleveland Museum of Art open access API, The Met collection API).
"Modern objects: 0" was checked by looking at each full-size source and the graded 1440x810 file.

| file | title | artist | year | institution | record | licence (as stated in the record) | modern objects |
|---|---|---|---|---|---|---|---|
| pier_nine | Copenhagen Harbor by Moonlight | Johan Christian Dahl | 1846 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/439343 | Public domain, Met Open Access (CC0) | 0 |
| harbour_night | View of a City at Night | Camille Roqueplan | 1831 | Cleveland Museum of Art | https://clevelandart.org/art/2015.586 | CC0 (Open Access) | 0 |
| street_rain | Winter Morning on the Quays | Félix Hilaire Buhot | c. 1880 | Cleveland Museum of Art | https://clevelandart.org/art/2025.182 | CC0 (Open Access) | 0 |
| gantry | Leeds Warehouses | Muirhead Bone | 1905 | Cleveland Museum of Art | https://clevelandart.org/art/1935.6 | CC0 (Open Access) | 0 |
| office | Interior of a Smoking-Room or Club-Room | A. Fix | 1878 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/343038 | Public domain, Met Open Access (CC0) | 0 |
| barge_morning | View of Bordeaux, from the Quai des Chartrons | Eugène Boudin | 1874 | Cleveland Museum of Art | https://clevelandart.org/art/1986.73 | CC0 (Open Access) | 0 |
| canal_night | Rainy Night, Venice | Otto H. Bacher | 1880 | Cleveland Museum of Art | https://clevelandart.org/art/1921.231 | CC0 (Open Access) | 0 |
| pier_blue | Little Calais Pier, 1865, 3 A.M. | Francis Seymour Haden | 1865 | Cleveland Museum of Art | https://clevelandart.org/art/1921.143 | CC0 (Open Access) | 0 |

Unchanged from round 1 (credits stay as in CREDITS.md): `high_water` (old print, cold open), `quay_day`
(Canaletto, View Bridge Venice). `booth` is still our own procedural art (make_proc.py `booth()`), re-rendered
unchanged so its window shows the new canal_night instead of the old modern photo.

Notes
- Warm lamp glows (#eeb25a) on drawn lamps are our own addition: the gas lamp in `street_rain`, 12 shore lights
  in `canal_night` (prints cannot carry the warm light the paintings have).
- `street_rain`: Buhot titled the print "Winter Morning on the Quays"; it shows no daylight (overcast, rain, a gas
  lamp, carriages), so it is graded as the 22:50 street.
- `canal_night` was a modern photograph (motor boats, electric lamps) and is replaced too, so all 11 backgrounds
  are period images. Its old file is in git history (`git show d42cc71:game/images/bg/canal_night_wide.jpg`).
- `pier_blue` and `harbour_night` are defined in core.rpy but not used by the script yet.

Recipe (re-run from the repo root after `bg_fetch2.py get` has put the sources in art_src/dl2/):

    tools/art/bg_grade.sh art_src/dl2/pier_nine.jpg     pier_nine     night  0.01,0.03,0.98,0.94
    tools/art/bg_grade.sh art_src/dl2/harbour_night.jpg harbour_night night  0.04,0.04,0.86,0.88
    GLOW="0.94,0.575,0.012" tools/art/bg_grade.sh art_src/dl2/street_rain.jpg street_rain etch 0.17,0.13,0.66,0.62
    tools/art/bg_grade.sh art_src/dl2/gantry.jpg        gantry        etch   0.38,0.03,0.60,0.80
    tools/art/bg_grade.sh art_src/dl2/office.jpg        office        office 0.06,0.03,0.87,0.94
    tools/art/bg_grade.sh art_src/dl2/barge_morning.jpg barge_morning dawn   0.02,0.03,0.96,0.94
    GLOW="0.587,0.339,0.008;0.494,0.374,0.007;0.515,0.429,0.006;0.535,0.425,0.006;0.767,0.400,0.006;0.785,0.398,0.006;0.799,0.394,0.006;0.814,0.395,0.006;0.731,0.420,0.006;0.951,0.390,0.006;0.965,0.394,0.006;0.061,0.413,0.006" \
      tools/art/bg_grade.sh art_src/dl2/canal_night.jpg canal_night etch 0.04,0.0619,0.93,0.70
    tools/art/bg_grade.sh art_src/dl2/pier_blue.jpg     pier_blue     etch   0.40,0.17,0.52,0.62

Sources: `bg_fetch2.py get <name> <slot> <key>` with keys met:439343, cma:86510, cma:694136, cma:115267,
met:343038, cma:153388, cma:103151, cma:102790.

booth (after canal_night): run only the `booth()` part of tools/art/make_proc.py (the rest of that file also redraws
sprites), e.g. exec everything above its last line with G/F pointing at this checkout, then call booth() twice.

### Kept from round 1
Painted over (kuwahara + colour grade, `tools/art/bg_paint.sh`) from public-domain / CC0 images found with the Openverse API:

| In game | Source title | Author | Licence | Source |
|---|---|---|---|---|
| quay_day | "View Bridge Venice" | Canaletto (Giovanni Antonio Canal) | public domain (CC0 scan) | https://www.rawpixel.com/image/18984530/view-bridge-venice-1701-1800-canaletto-giovanni-antonio-canal |
| high_water | "Brug in Rotterdam bij nacht" | Rijksmuseum collection | CC0 | https://commons.wikimedia.org/w/index.php?curid=150780376 |
| booth | own procedural art (`tools/art/make_proc.py`, booth() re-rendered in round 2 with the new canal in its window) | this game | CC0 | — |


## Round 3 art (SIDE A, iteration 3)

**Own work (procedural, no source images, no AI):** dialogue busts `game/images/bust/*.png` (10: ione, ione_hungry, tamsin, tamsin_grin, crane, crane_smile, ruth, ruth_stern, wren, wren_delight) drawn by `tools/art/make_bust.py`; close-up inserts `game/images/inserts/*.jpg` (bite, loaf, tiller, almanac_page, sp2_eyes_streak, sp2_barb_wrist, sp1_crane_close, coin_palm, watch_stopped, bell_rope, cuff_marks, punch, lance_barb, noodle_bowl, gazette) drawn by `tools/art/make_inserts.py`. Made for THE DROWNED HOUR, same licence as the game.

**New backgrounds** (public-domain prints, CC0 open-access records, graded to the night palette by `tools/art/bg_grade.sh` etch mode; the warm lamp glow in `bakery` and `arcades` is our addition, not in the original):

| file | title | artist | year | institution | record | licence as stated | modern objects |
|---|---|---|---|---|---|---|---|
| bg/bakery.jpg, bakery_wide.jpg | The Kitchen | James McNeill Whistler (American, 1834–1903) | 1858 | The Cleveland Museum of Art | https://clevelandart.org/art/1942.762 | CC0 (Open Access) | 0 |
| bg/arcades.jpg, arcades_wide.jpg | The New Bridge and the Samaritaine seen from under the First Arch of the Exchange Bridge, Paris | Charles Meryon (French, 1821–1868) | 1855 | The Cleveland Museum of Art | https://clevelandart.org/art/1954.902 | CC0 (Open Access) | 0 |
| bg/old_bridge.jpg, old_bridge_wide.jpg | Venetian Canal and Bridges | Robert Frederick Blum (American, 1857–1903) | 1886 | The Cleveland Museum of Art | https://clevelandart.org/art/1920.1307 | CC0 (Open Access) | 0 |

Licence fields re-read from the museum API on 2026-12-06 (`python3 tools/art/bg_fetch3.py check`): all three `share_license_status = CC0`.

## Round 4 art (SIDE A, iteration 4)

**Own work (procedural, no source images, no AI, nothing traced), same licence as the game:**

- Dialogue busts `game/images/bust/*.png`: 10 new (pell, pell_stern, hester, hester_smile, ione_soft, ione_after, tamsin_tired, tamsin_reckon, crane_cold, wren_sad); all 20 busts re-rendered with the bottom 100 px fade. Drawn by `tools/art/make_bust.py`.
- Crane sprites `game/images/sprites/crane.png`, `crane_offer.png`, `crane_tip.png` (top hat redrawn), `crane_bridge.png` (new). Drawn by `tools/art/make_fig.py`.
- Scenery strips `game/images/fx/chase_piers.png`, `ferry_bow.png`, `bridge_parapet.png` and ledger overlays `fx/ledger_line_1.png` … `ledger_line_4.png`. Drawn by `tools/art/make_scenery4.py`. Lettering in Cormorant Garamond (OFL, already credited).
- Gala crowd planes `game/images/fx/crowd_far.png`, `crowd_near.png`: guest silhouettes drawn by `tools/art/make_crowd4.py` (own work, CC0). They replace the round 4 code-drawn bars.
- Close-up inserts `game/images/inserts/` ione_kneel, map_pins, rsvp_card, bell_falling, white_strand, guest_book, gala_gloves. Drawn by `tools/art/make_inserts4.py` (ione_kneel re-uses the game's own ione bust). Lettering in Cormorant Garamond (OFL).

**New backgrounds** (public-domain prints and drawings with CC0 open-access records, graded by `tools/art/bg_grade.sh`; the warm lamp and chandelier glows are our addition, not in the originals):

| file | title | artist | year | institution | record | licence as stated | modern objects |
|---|---|---|---|---|---|---|---|
| bg/barge_cabin.jpg, barge_cabin_wide.jpg | St. Jerome in a Dark Chamber | Rembrandt (Rembrandt van Rijn) (Dutch, 1606–1669) | 1642 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/391693 | Public Domain, Met Open Access (CC0); API `isPublicDomain: true` | 0 |
| bg/bell_stair.jpg, bell_stair_wide.jpg | Outer Staircase of a Gothic Ruin | Domenico Quaglio (German, 1787–1837) | 1830 | The Cleveland Museum of Art | https://clevelandart.org/art/1980.218 | CC0 (Open Access); API `share_license_status: CC0` | 0 |
| bg/exchange_hall.jpg, exchange_hall_wide.jpg | Le Bal Paré | Antoine Jean Duclos (French, 1742–1795), after Augustin de Saint-Aubin | 1774 | The Metropolitan Museum of Art | https://www.metmuseum.org/art/collection/search/423433 | Public Domain, Met Open Access (CC0); API `isPublicDomain: true` | 0 |

Licence fields re-read from the museum APIs on 2026-12-06 (`python3 tools/art/bg_fetch4.py check`): barge_cabin and exchange_hall `isPublicDomain = True`, bell_stair `share_license_status = CC0`.

## Round 4 sound (MAIN, iteration 4)
- `game/audio/sfx/amb_gala.ogg` (the gala crowd bed) and `amb_room.ogg` (room tone): own work, brown noise made with ffmpeg `anoisesrc`, band-limited (200-1,200 Hz and 40-350 Hz), the last 2 s crossfaded into the first so the loop has no seam, levelled to -28 and -30 LUFS. CC0.
- `game/audio/sfx/bell_far_089.ogg`, `bell_far_075.ogg`, `bell_far_067.ogg`: our own `bell_far.ogg` resampled to 0.89 / 0.75 / 0.67 of its pitch for the four ledger lines of the Bell Stair. CC0.
- `game/audio/sfx/whoosh.ogg`: our own whoosh lowered by 6 dB. CC0.

## Round 5 art (SIDE A, iteration 5)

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

## Procedural art (own work, CC0)
- Character figures (26 lamplit paper-cut sprites with poses): drawn in code by `tools/art/make_fig.py` (round 2).
- Cut-in strips (7), foreground prop layers (`game/images/fg/`, 4), SP1 punt + reflection, forecast composite, lamp glow, ferry lamps, water line, spray: drawn in code by `tools/art/make_fig_scenes.py` (round 2).
- The booth interior, rain/vignette/speed-line effects and the UI frames: `tools/art/make_proc.py` and `tools/art/make_ui.py`.

<!-- file-index:start -->
## File index (every shipped asset, one line each)

Generated by `python3 tools/credits_index.py`; `tools/check.sh` fails if a file under game/ has no line here.

- `game/audio/music/bad_end.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/booth_night.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/echo_layer.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/main_theme.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/noodle_barge.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/pier_fight_lead.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/pier_fight_perc.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/pier_fight_str.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/sting_count.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/music/wren_waltz.ogg` — original composition, music_src/render_m1.py, samples VSCO 2 CE / VCSL (CC0) and Salamander Grand (CC-BY 3.0)
- `game/audio/sfx/amb_gala.ogg` — own work, ffmpeg brown noise 200-1200 Hz, tremolo, crossfaded loop, -28 LUFS (round 4), CC0
- `game/audio/sfx/amb_rain_harbour.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/amb_room.ogg` — own work, ffmpeg brown noise 40-350 Hz, crossfaded loop, -30 LUFS (round 4), CC0
- `game/audio/sfx/amb_water.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/bell_far.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/bell_far_067.ogg` — own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.67 with ffmpeg (round 4), CC0
- `game/audio/sfx/bell_far_075.ogg` — own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.75 with ffmpeg (round 4), CC0
- `game/audio/sfx/bell_far_089.ogg` — own work, bell_far.ogg (tools/sfx/make_sfx.py) pitched to 0.89 with ffmpeg (round 4), CC0
- `game/audio/sfx/boom.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/clang.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/coin.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/door.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/drawer.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/glass.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/heartbeat.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/impact.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/kettle.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/line.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/oars.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/paper.ogg` — own synthesis, tools/sfx/make_sfx.py, CC0
- `game/audio/sfx/splash.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/steps_boards.ogg` — own synthesis, tools/sfx/make_sfx.py, peak-limited with ffmpeg alimiter (round 5: 0.5 + 2 dB; boom and door 0.8), CC0
- `game/audio/sfx/whoosh.ogg` — own synthesis, tools/sfx/make_sfx.py, lowered 6 dB with ffmpeg (round 4), CC0
- `game/fonts/CormorantGaramond-Bold.ttf` — Cormorant Garamond, Christian Thalmann, SIL OFL 1.1
- `game/fonts/CormorantGaramond-Italic.ttf` — Cormorant Garamond, Christian Thalmann, SIL OFL 1.1
- `game/fonts/CormorantGaramond-Regular.ttf` — Cormorant Garamond, Christian Thalmann, SIL OFL 1.1
- `game/fonts/CormorantGaramond-SemiBold.ttf` — Cormorant Garamond, Christian Thalmann, SIL OFL 1.1
- `game/fonts/IBMPlexMono-Regular.ttf` — IBM Plex, IBM, SIL OFL 1.1
- `game/fonts/IBMPlexSansCondensed-Regular.ttf` — IBM Plex, IBM, SIL OFL 1.1
- `game/fonts/IBMPlexSansCondensed-SemiBold.ttf` — IBM Plex, IBM, SIL OFL 1.1
- `game/gui/bar/bottom.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/bar/left.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/bar/right.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/bar/top.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/bubble.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/check_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/check_selected_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/choice_hover_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/choice_idle_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/hover_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/idle_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/quick_hover_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/quick_idle_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/radio_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/radio_selected_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/slot_hover_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/button/slot_idle_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/frame.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/game_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/main_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/namebox.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/notify.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/nvl.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/overlay/confirm.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/overlay/game_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/overlay/main_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/bar/bottom.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/bar/left.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/bar/right.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/bar/top.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/check_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/check_selected_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/choice_hover_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/choice_idle_background.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/radio_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/button/radio_selected_foreground.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/nvl.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/overlay/game_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/overlay/main_menu.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/horizontal_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/horizontal_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/horizontal_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/horizontal_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/vertical_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/vertical_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/vertical_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/scrollbar/vertical_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/horizontal_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/horizontal_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/horizontal_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/horizontal_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/vertical_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/vertical_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/vertical_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/slider/vertical_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/phone/textbox.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/horizontal_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/horizontal_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/horizontal_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/horizontal_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/vertical_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/vertical_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/vertical_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/scrollbar/vertical_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/skip.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/horizontal_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/horizontal_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/horizontal_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/horizontal_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/vertical_hover_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/vertical_hover_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/vertical_idle_bar.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/slider/vertical_idle_thumb.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/textbox.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/thoughtbubble.png` — own work, tools/art/make_ui.py, CC0
- `game/gui/window_icon.png` — own work, tools/art/make_ui.py, CC0
- `game/images/bg/arcades.jpg` — Meryon, The New Bridge and the Samaritaine, 1855, Cleveland CC0 (round 3)
- `game/images/bg/arcades_wide.jpg` — Meryon, The New Bridge and the Samaritaine, 1855, Cleveland CC0 (round 3)
- `game/images/bg/bakery.jpg` — Whistler, The Kitchen, 1858, Cleveland CC0 (round 3)
- `game/images/bg/bakery_wide.jpg` — Whistler, The Kitchen, 1858, Cleveland CC0 (round 3)
- `game/images/bg/barge_cabin.jpg` — Rembrandt, St. Jerome in a Dark Chamber, 1642, Met Open Access CC0 (round 4)
- `game/images/bg/barge_cabin_wide.jpg` — Rembrandt, St. Jerome in a Dark Chamber, 1642, Met Open Access CC0 (round 4)
- `game/images/bg/barge_morning.jpg` — Boudin, View of Bordeaux, 1874, Cleveland CC0 (round 2)
- `game/images/bg/barge_morning_wide.jpg` — Boudin, View of Bordeaux, 1874, Cleveland CC0 (round 2)
- `game/images/bg/bell_stair.jpg` — Quaglio, Outer Staircase of a Gothic Ruin, 1830, Cleveland CC0 (round 4)
- `game/images/bg/bell_stair_wide.jpg` — Quaglio, Outer Staircase of a Gothic Ruin, 1830, Cleveland CC0 (round 4)
- `game/images/bg/booth.jpg` — own procedural art, tools/art/make_proc.py booth(), CC0
- `game/images/bg/booth_wide.jpg` — own procedural art, tools/art/make_proc.py booth(), CC0
- `game/images/bg/canal_night.jpg` — Bacher, Rainy Night, Venice, 1880, Cleveland CC0 (round 2)
- `game/images/bg/canal_night_wide.jpg` — Bacher, Rainy Night, Venice, 1880, Cleveland CC0 (round 2)
- `game/images/bg/exchange_hall.jpg` — Duclos after Saint-Aubin, Le Bal Pare, 1774, Met Open Access CC0 (round 4)
- `game/images/bg/exchange_hall_wide.jpg` — Duclos after Saint-Aubin, Le Bal Pare, 1774, Met Open Access CC0 (round 4)
- `game/images/bg/gantry.jpg` — Bone, Leeds Warehouses, 1905, Cleveland CC0 (round 2)
- `game/images/bg/gantry_wide.jpg` — Bone, Leeds Warehouses, 1905, Cleveland CC0 (round 2)
- `game/images/bg/harbour_night.jpg` — Roqueplan, View of a City at Night, 1831, Cleveland CC0 (round 2)
- `game/images/bg/harbour_night_wide.jpg` — Roqueplan, View of a City at Night, 1831, Cleveland CC0 (round 2)
- `game/images/bg/high_water.jpg` — Rijksmuseum, Brug in Rotterdam bij nacht, CC0 (kept from round 1)
- `game/images/bg/high_water_wide.jpg` — Rijksmuseum, Brug in Rotterdam bij nacht, CC0 (kept from round 1)
- `game/images/bg/lighthouse_lamp.jpg` — own procedural art, tools/art/make_night4.py (round 5), CC0
- `game/images/bg/lighthouse_lamp_wide.jpg` — own procedural art, tools/art/make_night4.py (round 5), CC0
- `game/images/bg/market_low_water.jpg` — own procedural art, tools/art/make_night4.py (round 5), CC0
- `game/images/bg/market_low_water_wide.jpg` — own procedural art, tools/art/make_night4.py (round 5), CC0
- `game/images/bg/office.jpg` — Fix, Interior of a Smoking-Room or Club-Room, 1878, Met Open Access (round 2)
- `game/images/bg/office_wide.jpg` — Fix, Interior of a Smoking-Room or Club-Room, 1878, Met Open Access (round 2)
- `game/images/bg/old_bridge.jpg` — Blum, Venetian Canal and Bridges, 1886, Cleveland CC0 (round 3)
- `game/images/bg/old_bridge_wide.jpg` — Blum, Venetian Canal and Bridges, 1886, Cleveland CC0 (round 3)
- `game/images/bg/pier_blue.jpg` — Haden, Little Calais Pier, 1865, Cleveland CC0 (round 2)
- `game/images/bg/pier_blue_wide.jpg` — Haden, Little Calais Pier, 1865, Cleveland CC0 (round 2)
- `game/images/bg/pier_nine.jpg` — Dahl, Copenhagen Harbor by Moonlight, 1846, Met Open Access (see Backgrounds round 2)
- `game/images/bg/pier_nine_wide.jpg` — Dahl, Copenhagen Harbor by Moonlight, 1846, Met Open Access (see Backgrounds round 2)
- `game/images/bg/quay_day.jpg` — Canaletto, View Bridge Venice, public domain (kept from round 1)
- `game/images/bg/quay_day_wide.jpg` — Canaletto, View Bridge Venice, public domain (kept from round 1)
- `game/images/bg/street_rain.jpg` — Buhot, Winter Morning on the Quays, c. 1880, Cleveland CC0 (round 2)
- `game/images/bg/street_rain_wide.jpg` — Buhot, Winter Morning on the Quays, c. 1880, Cleveland CC0 (round 2)
- `game/images/bust/abena.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/abena_worried.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/crane.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/crane_cold.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/crane_smile.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/hester.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/hester_smile.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/ione.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/ione_after.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/ione_hungry.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/ione_soft.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/linus.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/linus_keen.png` — own work, tools/art/make_bust.py (round 5), CC0
- `game/images/bust/pell.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/pell_stern.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/ruth.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/ruth_stern.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/tamsin.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/tamsin_grin.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/tamsin_reckon.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/tamsin_tired.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/bust/wren.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/wren_delight.png` — own work, tools/art/make_bust.py (round 3), CC0
- `game/images/bust/wren_sad.png` — own work, tools/art/make_bust.py (round 4), CC0
- `game/images/cutins/crane_hands.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/hand_glass.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/ione_eyes.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/lance_barb.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/warm_coin.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/watch_0311.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/cutins/wrist.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/fg/fg_bollards.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/fg/fg_booth_window.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/fg/fg_gantry_iron.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/fg/fg_lamp_rail.png` — own work, tools/art/make_fig_scenes.py, CC0
- `game/images/fg/market_lanterns.png` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/fx/bridge_parapet.png` — own work, tools/art/make_scenery4.py (round 4), CC0
- `game/images/fx/chase_piers.png` — own work, tools/art/make_scenery4.py (round 4), CC0
- `game/images/fx/constance_bow_ione.png` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/fx/crowd_far.png` — own work, tools/art/make_crowd4.py (round 4), CC0
- `game/images/fx/crowd_near.png` — own work, tools/art/make_crowd4.py (round 4), CC0
- `game/images/fx/ferry_bow.png` — own work, tools/art/make_scenery4.py (round 4), CC0
- `game/images/fx/ferry_lamps.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/forecast_comp.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/forecast_far.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/lamp_glow.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/ledger_line_1.png` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/fx/ledger_line_2.png` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/fx/ledger_line_3.png` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/fx/ledger_line_4.png` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/fx/rain_far.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/rain_glass.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/rain_near.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/sp1_punt.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/sp1_reflect.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/speedlines.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/split_line.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/spray.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/vignette.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/fx/water_line.png` — own work, tools/art/make_fig_scenes.py / tools/art/make_proc.py, CC0
- `game/images/inserts/almanac_page.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/bell_falling.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/inserts/bell_rope.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/bite.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/coin_palm.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/cuff_marks.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/gala_gloves.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/inserts/gazette.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/guest_book.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/inserts/ione_eyes_1.jpg` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/inserts/ione_eyes_2.jpg` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/inserts/ione_kneel.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/inserts/joss_echo.jpg` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/inserts/lamp_glasses.jpg` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/inserts/lance_barb.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/loaf.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/map_pins.jpg` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/inserts/noodle_bowl.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/punch.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/rsvp_card.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/inserts/sp1_crane_close.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/sp2_barb_wrist.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/sp2_eyes_streak.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/sp3_crane_low.jpg` — own work, tools/art/make_art5.py (round 5), CC0
- `game/images/inserts/tiller.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/watch_stopped.jpg` — own work, tools/art/make_inserts.py (round 3), CC0
- `game/images/inserts/white_strand.jpg` — own work, tools/art/make_inserts4.py (round 4), CC0
- `game/images/sprites/abena.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/abena_ladle.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/cabman.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/constable.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/courier.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/courier_fall.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/crane.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/crane_bridge.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/crane_offer.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/crane_tip.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/echo_sellers_a.png` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/sprites/echo_sellers_b.png` — own work, tools/art/make_night4.py (round 5), CC0
- `game/images/sprites/ione.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/ione_guard.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/ione_lunge.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/linus.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/linus_lean.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/pell.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/pell_point.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/pim.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/pim_point.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/ruth.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/ruth_write.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/sorin_lying.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/tamsin.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/tamsin_arms.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/tamsin_lean.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/thrall_a.png` — own work, tools/art/make_fig.py docker kinds (round 5), CC0
- `game/images/sprites/thrall_b.png` — own work, tools/art/make_fig.py docker kinds (round 5), CC0
- `game/images/sprites/wren.png` — own work, tools/art/make_fig.py, CC0
- `game/images/sprites/wren_delight.png` — own work, tools/art/make_fig.py, CC0
<!-- file-index:end -->
