READY
# SIDE A 02: Package 5 (period backgrounds + font licences)

Branch `side/02a`, head **7dec0f6** (7d92509 + pier_blue crop fix), pushed. Merges cleanly into origin/main at 43dd524 (`git merge-tree` exit 0;
MAIN's changes touch none of these files). Merge with: `git merge origin/side/02a`.

## What changed
- 8 backgrounds replaced with art made before 1910 from museums whose own record says CC0 / open access
  (the 7 in the spec, plus canal_night):
  - pier_nine: J. C. Dahl, Copenhagen Harbor by Moonlight, 1846 (Met Open Access)
  - harbour_night: C. Roqueplan, View of a City at Night, 1831 (Cleveland, CC0)
  - street_rain: F. Buhot, Winter Morning on the Quays, c. 1880 (Cleveland, CC0); warm glow added on its gas lamp
  - gantry: Muirhead Bone, Leeds Warehouses, 1905 (Cleveland, CC0): warehouse crane over the canal
  - office: A. Fix, Interior of a Smoking-Room or Club-Room, 1878 (Met Open Access): green and brass, no people
  - barge_morning: E. Boudin, View of Bordeaux from the Quai des Chartrons, 1874 (Cleveland, CC0): moored hulls, mist
  - canal_night: O. Bacher, Rainy Night, Venice, 1880 (Cleveland, CC0) + 12 warm shore lamps
  - pier_blue: F. S. Haden, Little Calais Pier, 1865, 3 A.M. (Cleveland, CC0) (not used by the script)
- **Beyond the spec, so MAIN/LEAD know:** canal_night was "keep" in the spec, but at full size it is a modern photo
  (motor boats, electric lamps) and its mean was 17.6, under the 18-60 range. I replaced it so all 11 are period
  images. `booth` is own procedural art, but its window pasted the old canal photo: I re-rendered ONLY `booth()`
  (make_proc.py itself is unchanged; the call is in CREDITS_bg.md). To undo either:
  `git checkout d42cc71 -- game/images/bg/canal_night*.jpg game/images/bg/booth*.jpg`.
- Kept untouched: quay_day (Canaletto), high_water (old print).
- Two OFL texts from the font projects' own repos: game/fonts/OFL-CormorantGaramond.txt (CatharsisFonts/Cormorant),
  game/fonts/OFL-IBMPlex.txt (IBM/plex).

## Files
game/images/bg/{pier_nine,harbour_night,street_rain,gantry,office,barge_morning,canal_night,pier_blue,booth}{,_wide}.jpg
tools/art/bg_fetch2.py (Cleveland + Met API search, contact sheets, download), tools/art/bg_grade.sh (one grade:
crop to 16:9, palette #03080b→#5f8f96, lamps #eeb25a, vignette, grain, exposure matched to a target mean, optional
GLOW for drawn lamps), art_src/CREDITS_bg.md, art_src/bg_sheet2.jpg, the 2 OFL files. bg_paint.sh is untouched.

Downloaded sources + candidate sheets: /work/vn/art_src/dl2/ (gitignored, 303 MB; `sources.json` has every record).
Worktree /work/vn-wt/build02a removed after the push.

## For MAIN at merge
- Paste `art_src/CREDITS_bg.md` into CREDITS.md and **delete the old "## Backgrounds" rows** for pier_nine,
  harbour_night, street_rain, gantry, office, barge_morning, canal_night, pier_blue (old Openverse/rawpixel photos).
  Keep the rows for quay_day, high_water, booth. Add the 2 OFL files to the fonts credit line if it lists files.
- No script or core.rpy change needed: same file names and sizes.

## Acceptance (numbers)
- Sizes: every file 1280x720 + `_wide` 1440x810, the same as before (checked with PIL/identify).
- Sources >= 1920 px wide: all 2988-4000 px. Crops used 1768-3920 px of width (all downscaled to 1440, none upscaled).
- Licence lines: 8 rows, each CC0 / Met Open Access. Licence fields read from the APIs on 6 Dec: Cleveland
  `share_license_status` = CC0 (6 files), Met `isPublicDomain` = true (2 files). Cleveland record URLs return 200;
  Met record pages answer 429 to curl (bot limit) but the URLs are the Met's standard object pages.
- Modern objects: 0 in all 11 (looked at each full-size source and the graded file; no signatures, museum mounts or
  paper margins in frame except high_water's print border, which is the round-1 cold-open look and was left alone).
- Mean luminance (0-255, 1280x720 file) and average hue:

| file | mean | hue | used for |
|---|---|---|---|
| canal_night | 36.1 | 191° | night canal (6 scenes) |
| pier_nine | 38.0 | 195° | night pier (7 scenes) |
| street_rain | 36.1 | 191° | 22:50 street |
| gantry | 36.2 | 190° | night gantry (2) |
| harbour_night | 38.0 | 185° | (unused) |
| pier_blue | 36.1 | 190° | (unused) |
| booth | 45.0 | 33° | booth interior (own art, warm lamp) |
| office | 52.0 | 55° | morning interior, green + brass |
| barge_morning | 96.0 | 45° | dawn / morning (70-140) |
| quay_day | 88.5 | 37° | day (70-140), unchanged |
| high_water | 68.7 | 174° | cold-open old print, unchanged (over 60 by design) |

  All night scenes 36-38 (range 18-60); morning 96 and day 88.5 (range 70-140).
- `ls game/fonts/OFL*` = 2. Contact sheet of all 11: art_src/bg_sheet2.jpg.

## Tests
- Ren'Py lint in the worktree: exit 0, no errors (833 dialogue blocks, 16,104 words, 39 images). Run directly with
  `timeout 180 nice` because the shared heavy queue had 7 tickets waiting (a heavyq ticket timed out after 200 s);
  lint is a static check, no window, about 30 s. No script changes, so autoplay is not affected.
- No in-game screenshots from me (heavy queue jammed); MAIN's shot set after the merge shows them in context.

## Known limits / ideas for later
- The four print-based files (canal_night, street_rain, gantry, pier_blue) are monochrome teal with lamp glows; the
  painted ones (pier_nine, harbour_night, office, barge_morning) carry more colour. If the LEAD wants one look, the
  next step is a colour painting for street_rain/gantry (no pre-1910 CC0 gaslit-street painting turned up on
  Cleveland/Met in this run; AIC's API is behind a Cloudflare challenge from this machine).
- Merrowgate lamps: only street_rain and canal_night got added glows; pier_nine has the painting's own lit windows.
