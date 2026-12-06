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
All 18 effects in `game/audio/sfx/` are procedurally synthesised by `tools/sfx/make_sfx.py` (own work, CC0).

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

## Procedural art (own work, CC0)
- Character figures (26 lamplit paper-cut sprites with poses): drawn in code by `tools/art/make_fig.py` (round 2).
- Cut-in strips (7), foreground prop layers (`game/images/fg/`, 4), SP1 punt + reflection, forecast composite, lamp glow, ferry lamps, water line, spray: drawn in code by `tools/art/make_fig_scenes.py` (round 2).
- The booth interior, rain/vignette/speed-line effects and the UI frames: `tools/art/make_proc.py` and `tools/art/make_ui.py`.
