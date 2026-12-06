#!/bin/bash
# THE DROWNED HOUR · single test entry (run before every push).
#   tools/check.sh            lint + banned terms + clue check + autoplay of every M1 path
#   tools/check.sh quick      lint + banned terms + clue check only
# Autoplay uses DH_AUTOPLAY=<path> (see game/systems/core.rpy AUTOPATHS); every path must log its expected ENDING.
set -u
cd "$(dirname "$0")/.."
ROOT=$PWD
SDK=${RENPY_SDK:-$ROOT/tools/renpy-8.6.2-sdkarm}
export HOME=${DH_HOME:-/tmp/rphome}
fail=0
say() { printf '%s\n' "$*"; }

say "== lint"
lint=$(cd "$SDK" && timeout 280 ./renpy.sh "$ROOT" lint 2>&1)
probs=$(printf '%s\n' "$lint" | grep -E '^game/' || true)
if [ -n "$probs" ]; then say "$probs"; say "LINT: FAIL"; fail=1; else say "LINT: ok"; fi
printf '%s\n' "$lint" | grep -E "words and" | sed 's/^/  /'

say "== banned terms"
banned='Tsukihime|Mahoyo|Type-?Moon|\bShiki\b|Arcueid|\bCiel\b|\bAoko\b|\bAlice\b|Soujuurou|\bAkiha\b|Kohaku|Hisui|\bRoa\b|Nrvnqsr|\bMisaki\b|Dead Apostle|True Ancestor|\bmagus\b|Mage.s Association|Burial Agency|Mystic Eyes|lines of death|Reality Marble|Magic Blue|Sensei|Tatari'
hits=$(grep -rniE "$banned" game --include=*.rpy | grep -v '^game/tl/' || true)
if [ -n "$hits" ]; then say "$hits"; say "BANNED: FAIL"; fail=1; else say "BANNED: ok"; fi

say "== clues planted in M1 (clue(n) calls)"
need="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 19"
missing=""
for n in $need; do grep -rqE "clue\($n\)" game/script || missing="$missing $n"; done
if [ -n "$missing" ]; then say "CLUES missing:$missing"; fail=1; else say "CLUES: ok ($need)"; fi

[ "${1:-}" = quick ] && { [ $fail = 0 ] && say "ALL OK (quick)" || say "FAILED"; exit $fail; }

say "== autoplay (every M1 path must reach its ending)"
declare -A expect=( [main_ione]=M1 [main_tamsin]=M1 [be01]=BE01 [be02]=BE02 [be03]=BE03 [be04]=BE04 )
for path in main_ione main_tamsin be01 be02 be03 be04; do
  out=/tmp/dhcheck/$path; rm -rf "$out"; mkdir -p "$out"
  ( cd "$SDK" && DH_AUTOPLAY=$path DH_OUT=$out RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
      timeout 300 xvfb-run -a -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$out/run.log" 2>&1 )
  got=$(grep -oE "^ENDING $path [A-Z0-9]+" "$out/autoplay.log" 2>/dev/null | awk '{print $3}' | tail -1)
  menus=$(grep -c '^menu ' "$out/autoplay.log" 2>/dev/null)
  if [ "$got" = "${expect[$path]}" ]; then say "  $path -> $got  ok ($menus menus)"
  else say "  $path -> '${got:-none}' (expected ${expect[$path]})  FAIL; see $out/run.log and $ROOT/traceback.txt"; fail=1; fi
done
[ $fail = 0 ] && say "ALL OK" || say "FAILED"
exit $fail
