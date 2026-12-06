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

## Music (composed for this game; rendered from free sample libraries)
All 10 cues (`game/audio/music/`) are original compositions made with `music_src/render_m1.py`.
Instrument samples:
- VSCO 2 Community Edition — Versilian Studios, **CC0** — https://github.com/sgossner/VSCO-2-CE
- VCSL (Versilian Community Sample Library) — Versilian Studios, **CC0** — https://github.com/sgossner/VCSL
- Salamander Grand Piano — Alexander Holm, **CC-BY 3.0** — https://archive.org/details/SalamanderGrandPianoV3

## Sound effects
All 18 effects in `game/audio/sfx/` are procedurally synthesised by `tools/sfx/make_sfx.py` (own work, CC0).

## Backgrounds
Painted over (kuwahara + colour grade, `tools/art/bg_paint.sh`) from public-domain / CC0 photographs and prints found with the Openverse API:

| In game | Source title | Author | Licence | Source |
|---|---|---|---|---|
| canal_night | "Original public domain image Wikimedia" (canal, boat, bridge) | unknown | CC0 | https://www.rawpixel.com/image/3302235/free-photo-image-canal-boat-bridge |
| harbour_night | "Osanbashi Pier, Osanbashi Pier Building night" | Matthide127 | CC0 | https://commons.wikimedia.org/w/index.php?curid=159165473 |
| pier_blue | "Cromer pier at night" | diego_torres | CC0 | https://commons.wikimedia.org/w/index.php?curid=107691261 |
| pier_nine | "Scenic" (barge, boardwalk, boat) | U.S. Department of Agriculture | CC0 / public domain | https://www.rawpixel.com/image/3306183/free-photo-image-barge-boardwalk-boat |
| gantry | "Cranes port, silhouette" | unknown | CC0 | https://www.rawpixel.com/image/5922980/photo-image-background-public-domain-business |
| office | "old table blue office chair" | unknown | CC0 | https://www.rawpixel.com/image/3304236/free-photo-image-blue-chair-cc0 |
| street_rain | "Traffic lights" | unknown | CC0 | https://www.rawpixel.com/image/5938099/traffic-lights |
| barge_morning | "Regent's Canal, Islington" | Clem Rutter | CC0 | https://commons.wikimedia.org/w/index.php?curid=51832534 |
| quay_day | "View Bridge Venice" | Canaletto (Giovanni Antonio Canal) | public domain (CC0 scan) | https://www.rawpixel.com/image/18984530/view-bridge-venice-1701-1800-canaletto-giovanni-antonio-canal |
| high_water | "Brug in Rotterdam bij nacht" | Rijksmuseum collection | CC0 | https://commons.wikimedia.org/w/index.php?curid=150780376 |

## Procedural art (own work, CC0)
- The booth interior, every character sprite (**PLACEHOLDER silhouettes**, labelled on screen), the cut-in strips, rain/vignette/speed-line effects and the UI frames are drawn by `tools/art/make_proc.py` and `tools/art/make_ui.py`.
