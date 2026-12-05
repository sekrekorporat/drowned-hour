#!/bin/bash
# Ren'Py feasibility test on the ARM64 box (VN plan job, 6 Dec 2026). Native launch under xvfb + web build in headless Chromium.
set -u
OUT=/work/vn/tools/feas; mkdir -p "$OUT"
SDK=/work/vn/tools/renpy-8.6.2-sdkarm
cd "$SDK"
echo "== native launch $(date)"
export SDL_AUDIODRIVER=dummy
xvfb-run -a -s "-screen 0 1280x720x24" bash -c '
  timeout 45 ./renpy.sh the_question > '"$OUT"'/native.log 2>&1 &
  sleep 30; import -window root '"$OUT"'/native.png; wait' 2>>"$OUT/native.log"
echo "native exit done"; tail -5 "$OUT/native.log"
echo "== web $(date)"
cd /work/vn/tools/webtest/the_question-web
python3 -m http.server 8765 --bind 127.0.0.1 > "$OUT/http.log" 2>&1 & HP=$!
sleep 1
timeout 120 "$CHROMIUM" --headless --no-sandbox --disable-dev-shm-usage --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader \
  --window-size=1280,720 --virtual-time-budget=60000 --screenshot="$OUT/web.png" http://127.0.0.1:8765/index.html > "$OUT/web.log" 2>&1
echo "chromium exit $?"
kill $HP
ls -la "$OUT"
# summary line for STATUS.md (added 6 Dec 00:50 so the result lands even after the planning job has ended)
r() { [ -s "$1" ] && echo "$(basename $1) mean=$(convert "$1" -colorspace Gray -format '%[fx:mean]' info: 2>/dev/null)" || echo "$(basename $1) missing"; }
echo "- $(date '+%F %H:%M'): Ren'Py launch test (heavyq vn-feas): $(r $OUT/native.png); $(r $OUT/web.png); errors: $(grep -ci 'traceback\|error' $OUT/native.log $OUT/web.log 2>/dev/null | tr '\n' ' '). Shots in tools/feas/ (mean≈0 = black screen = not verified)." >> /work/vn/STATUS.md
