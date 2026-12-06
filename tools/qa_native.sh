#!/bin/bash
# Native QA screenshots: tools/qa_native.sh <outdir> [mark:path ...]   (default: the PLAN §14 fixed views)
cd "$(dirname "$0")/.."; ROOT=$PWD; SDK=${RENPY_SDK:-$ROOT/tools/renpy-8.6.2-sdkarm}; OUT=${1:-/tmp/dhqa}; shift
mkdir -p "$OUT"; export HOME=/tmp/rphome; : > "$OUT/timing.txt"   # round 4: start-to-shot seconds per view (rig regression number)
views=${*:-"title: choice:main_ione nvl:main_ione sp1:main_ione forecast:main_ione dialogue:main_ione sp2:main_ione choice2:main_ione skit:be01 lostfound: musicroom: credits: dialogue2:n2s bite:n2s almanac: timed:n2s sp3:n2s ending:n2s chart:n3s bell2:n3s bell6:n3s gala1:n3s gala7:n3s lighter:n3s padlock:n3_tower ending3:n3s"}
for v in $views; do
  mark=${v%%:*}; path=${v#*:}
  rm -f "$OUT/$mark.png"; t0=$(date +%s)
  ( cd "$SDK" && DH_QA=$mark DH_AUTOPLAY=$path DH_OUT=$OUT RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
     timeout -k 10 180 xvfb-run -a -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$OUT/$mark.log" 2>&1 )
  dt=$(( $(date +%s) - t0 ))
  if [ -f "$OUT/$mark.png" ]; then echo "$mark ok ${dt}s"; echo "$mark $path ${dt}s" >> "$OUT/timing.txt"
  else echo "$mark MISSING ${dt}s"; echo "$mark $path MISSING ${dt}s" >> "$OUT/timing.txt"; tail -3 "$OUT/autoplay.log"; fi
done
