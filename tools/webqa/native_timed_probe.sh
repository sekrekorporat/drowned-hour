#!/bin/bash
# Round 5 (QA 04 S2 bug 1): native probe of the timed choice (ch2c "Throw the tiller over" / default "Hold her straight").
# Usage: tools/webqa/native_timed_probe.sh <outdir> [click]
#   no "click": nobody touches it; the log must say SMOKE_MENU ch2_timed -> 1 after ~5 s (the default, on time)
#   "click":    xdotool clicks "Throw the tiller over" ~1.5 s after the options appear; the log must say -> 0
# Runs the game with DH_QA=smoke@timed DH_AUTOPLAY=n2s on its own Xvfb, reads the DH SMOKE lines for the option's
# position, then quits the game. Prints the SMOKE_MENU / SMOKE_CLICK lines.
set -u
OUT=${1:?outdir}; MODE=${2:-wait}
ROOT=$(cd "$(dirname "$0")/../.." && pwd); SDK=$ROOT/tools/renpy-8.6.2-sdkarm
rm -rf "$OUT"; mkdir -p "$OUT"
DN=$(( 80 + RANDOM % 40 ))
Xvfb :$DN -screen 0 1600x1000x24 > "$OUT/xvfb.log" 2>&1 & XV=$!
sleep 1
( cd "$SDK" && DISPLAY=:$DN HOME=/tmp/rphome DH_QA=smoke@timed DH_AUTOPLAY=n2s DH_OUT=$OUT RENPY_SKIP_SPLASHSCREEN=1 \
  SDL_AUDIODRIVER=dummy exec ./renpy.sh "$ROOT" > "$OUT/run.log" 2>&1 ) & RP=$!
LOG=$OUT/autoplay.log
t0=$(date +%s)
while ! grep -q "QA_READY timed" "$LOG" 2>/dev/null; do
  sleep 1; [ $(( $(date +%s) - t0 )) -gt 400 ] && { echo "no QA_READY in 400 s"; break; }
done
if [ "$MODE" = click ]; then
  while ! grep -q '"Throw the tiller' "$LOG" 2>/dev/null; do sleep 0.2; [ $(( $(date +%s) - t0 )) -gt 460 ] && break; done
  sleep 1.5
  line=$(grep '"Throw the tiller' "$LOG" | tail -1)
  xy=$(python3 -c "import json,sys; s=json.loads(sys.argv[1][6:]); t=[t for t in s['texts'] if t[0].startswith('Throw the tiller')][0]; print(t[1], t[2])" "$line")
  # the game window from xwininfo ("The Drowned Hour": ("renpy" ...)  1280x720+211+168  +211+168); no WM on Xvfb
  g=$(DISPLAY=:$DN xwininfo -root -tree | grep '"The Drowned Hour"' | grep -oE '[0-9]+x[0-9]+\+[0-9]+\+[0-9]+' | head -1)
  WIDTH=${g%%x*}; r=${g#*x}; HEIGHT=${r%%+*}; r=${r#*+}; X=${r%%+*}; Y=${r#*+}
  set -- $xy
  echo "window $WIDTH x $HEIGHT at $X,$Y; option at game $1,$2"
  DISPLAY=:$DN xdotool mousemove $(( X + $1 * WIDTH / 1280 )) $(( Y + $2 * HEIGHT / 720 )) click 1
  echo "clicked $(date +%s.%N | cut -c1-14)"
fi
t1=$(date +%s)
while ! grep -q "SMOKE_MENU ch2_timed" "$LOG" 2>/dev/null; do sleep 0.5; [ $(( $(date +%s) - t1 )) -gt 60 ] && break; done
sleep 2
kill $RP 2>/dev/null; pkill -f "DH_OUT=$OUT" 2>/dev/null
for p in $(pgrep -f "renpy /work/vn"); do grep -qz "DH_OUT=$OUT" /proc/$p/environ 2>/dev/null && kill $p; done
kill $XV 2>/dev/null
grep -E "QA_READY|SMOKE_MENU|SMOKE_CLICK|hold her straight in|Exception|Error" "$LOG" | cut -c1-200 | grep -v '^SMOKE {' ; grep -c "hold her straight in" "$LOG"
grep -o '"hold her straight in [0-9]' "$LOG" | uniq | tr '\n' ' '; echo
