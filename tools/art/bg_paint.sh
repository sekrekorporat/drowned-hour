#!/bin/bash
# photo -> painted background (1280x720 plus a 1440x810 version for camera moves). bg_paint.sh in.jpg out_name grade
# grades: night (teal + sodium, dark), dusk, morning (mist, warm), etch (old print, sepia-teal), office (lamp-lit)
in="$1"; out="$2"; g="$3"; D=/work/vn/game/images/bg; T=$(mktemp -d)
magick "$in" -auto-orient -resize 1440x810^ -gravity center -extent 1440x810 -kuwahara 2.2 -enhance "$T/a.png"
case "$g" in
  night)   magick "$T/a.png" -modulate 92,85,100 -fill "#0e3a46" -colorize 16% -brightness-contrast -2x12 "$T/b.png";;
  darknight) magick "$T/a.png" -modulate 55,55,100 -fill "#0b2f3d" -colorize 40% -brightness-contrast 0x18 "$T/b.png";;
  dusk)    magick "$T/a.png" -modulate 100,85,100 -fill "#0e3a46" -colorize 10% -brightness-contrast 4x8 "$T/b.png";;
  morning) magick "$T/a.png" -modulate 100,72,100 -fill "#e8d8b8" -colorize 14% "$T/b.png";;
  etch)    magick "$T/a.png" -colorspace gray -sigmoidal-contrast 3x50% -colorspace sRGB -fill "#9fb4b0" -tint 60 "$T/b.png";;
  office)  magick "$T/a.png" -modulate 72,70,100 -fill "#3a2408" -colorize 22% -brightness-contrast 0x10 "$T/b.png";;
esac
# vignette + fine grain
magick "$T/b.png" \( -size 1440x810 -define gradient:extent=diagonal radial-gradient:white-gray45 \) -compose multiply -composite \
  \( -size 1440x810 xc:gray50 +noise Gaussian -colorspace gray -blur 0x0.6 \) -compose overlay -define compose:args=8 -composite "$D/${out}_wide.jpg"
magick "$D/${out}_wide.jpg" -resize 1280x720 -quality 90 "$D/${out}.jpg"
magick "$D/${out}_wide.jpg" -quality 88 "$D/${out}_wide.jpg"
rm -rf "$T"; echo "$out ok"
