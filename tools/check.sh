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
# round 5: every run writes under its own folder and kills only its own processes, so two runs (or a hand-started
# Ren'Py) can share the machine. DHCHECK_OUT sets the folder; /tmp/dhcheck.last points at the latest full run.
OUT=${DHCHECK_OUT:-/tmp/dhcheck.$$}
mkdir -p "$OUT"
own_kill() {  # every process whose environment carries DH_OUT under $OUT (Ren'Py, xvfb-run, Xvfb of this run only)
  local d
  for d in /proc/[0-9]*; do
    [ "${d#/proc/}" = "$$" ] && continue
    grep -qzE "^DH_OUT=$OUT(/|$)" "$d/environ" 2>/dev/null && kill "${d#/proc/}" 2>/dev/null
  done
  return 0
}

say "== lint"
lint=$(cd "$SDK" && timeout -k 10 180 ./renpy.sh "$ROOT" lint 2>&1)
probs=$(printf '%s\n' "$lint" | grep -E '^game/' || true)
if [ -n "$probs" ]; then say "$probs"; say "LINT: FAIL"; fail=1; else say "LINT: ok"; fi
printf '%s\n' "$lint" | grep -E "words and" | sed 's/^/  /'

say "== banned terms"
banned='Tsukihime|Mahoyo|Type-?Moon|\bShiki\b|Arcueid|\bCiel\b|\bAoko\b|\bAlice\b|Soujuurou|\bAkiha\b|Kohaku|Hisui|\bRoa\b|Nrvnqsr|\bMisaki\b|Dead Apostle|True Ancestor|\bmagus\b|Mage.s Association|Burial Agency|Mystic Eyes|lines of death|Reality Marble|Magic Blue|Sensei|Tatari'
hits=$(grep -rniE "$banned" game --include=*.rpy | grep -v '^game/tl/' || true)
if [ -n "$hits" ]; then say "$hits"; say "BANNED: FAIL"; fail=1; else say "BANNED: ok"; fi

say "== clues planted (clue(n) calls; 20 and 21 are planted twice each in Night 4)"
need="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21"
missing=""
for n in $need; do grep -rqE "clue\($n\)" game/script || missing="$missing $n"; done
for n in 20 21; do c=$(grep -rhoE "clue\($n\)" game/script | wc -l); [ "$c" -ge 2 ] || missing="$missing $n(planted $c, need 2)"; done
if [ -n "$missing" ]; then say "CLUES missing:$missing"; fail=1; else say "CLUES: ok ($need; 20 and 21 twice)"; fi

say "== textbox fit (no ADV line wraps to 4+ lines in the 3-line box)"
if wres=$(python3 "$ROOT/tools/wrapcheck.py" 2>&1); then say "  $(echo "$wres" | tail -1)  ok"
else say "$wres" | sed 's/^/  /'; say "WRAP: FAIL"; fail=1; fi

say "== drowning ledger (SPEC.md canon table: names, stairs, yards, Gazette ordinals)"
if lres=$(python3 "$ROOT/tools/ledgercheck.py" "$ROOT/game" 2>&1); then say "  $(echo "$lres" | tail -1)"
else say "$lres" | sed 's/^/  /'; say "LEDGER: FAIL"; fail=1; fi

[ "${1:-}" = quick ] && { rm -rf "$OUT"; [ $fail = 0 ] && say "ALL OK (quick)" || say "FAILED"; exit $fail; }

say "== autoplay (every path must reach its ending; Night 1 paths stop at M1, Night 2 paths at N2, Night 3 at N3)"
# n2_main plays from Start through Night 1 into Night 2; n2s/n2_tamsin/n2_ask/be05-07 start at Night 2 with seeded stats.
# n3_main plays from the start of Night 2 through the N2 card into Night 3; n3s..be11 start at Night 3 (seeded).
declare -A expect=( [main_ione]=M1 [main_tamsin]=M1 [be01]=BE01 [be02]=BE02 [be03]=BE03 [be04]=BE04 [pro_booth]=M1 [ch1_nothungry]=M1
                    [n2_main]=N2 [n2s]=N2 [n2_tamsin]=N2 [n2_ask]=N2 [be05]=BE05 [be06]=BE06 [be07]=BE07 [n2_timeout]=N2
                    [n3_main]=N3 [n3s]=N3 [n3_low_bond]=N3 [n3_tamsin]=N3 [n3_tower]=N3
                    [be08]=BE08 [be09]=BE09 [be10]=BE10 [be11]=BE11
                    [n4s]=M4 [n4_bites]=M4 [be12]=BE12 [be14]=BE14 [n4_coin]=M4 [n4_timeout]=M4 )
paths=${DH_PATHS:-"n2_main n3_main main_ione main_tamsin be01 be02 be03 be04 pro_booth ch1_nothungry n2s n2_tamsin n2_ask be05 be06 be07 n2_timeout n3s n3_low_bond n3_tamsin n3_tower be08 be09 be10 be11 n4s n4_bites be12 be14 n4_coin n4_timeout"}
run_path() {
  local path=$1 out=$OUT/$1 tmo=${DH_TIMEOUT:-300} xn=${2:-99}
  rm -rf "$out"; mkdir -p "$out"
  # round 5: the Night 1 paths (Prologue + Night 1) need 330 s on a loaded machine (pro_booth 328 s, 05:48); at 300 s
  # the timeout killed xvfb-run, which read as "X connection broken" (4 FAILs in /tmp/dhcheck.full05b)
  case $path in n2_main|n3_main|main_ione|main_tamsin|pro_booth|ch1_nothungry) tmo=${DH_TIMEOUT_LONG:-600};; esac
  local t0=$(date +%s)
  ( cd "$SDK" && DH_AUTOPLAY=$path DH_OUT=$out RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
      timeout -k 10 $tmo xvfb-run -a -n $xn -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$out/run.log" 2>&1 )
  [ $? -eq 124 ] && echo "TIMEOUT after $(( $(date +%s) - t0 )) s (limit $tmo s)" >> "$out/run.log"
  if grep -q "^TIMEOUT after" "$out/run.log"; then return; fi   # a timeout is not a lost display: do not re-run
  # the machine has 6 GB and no swap: when another job's load kills our X server the path did not fail, the display
  # did ("X connection to :N broken"); run that path once more and say so in the log
  if grep -q "X connection to .* broken" "$out/run.log" && ! grep -q "^ENDING $path " "$out/autoplay.log" 2>/dev/null; then
    echo "  $path: X display lost (not a game failure), running it again" >> $OUT/xretry.log
    mv "$out/run.log" "$out/run_xlost.log"; rm -f "$out/autoplay.log"
    ( cd "$SDK" && DH_AUTOPLAY=$path DH_OUT=$out RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
        timeout -k 10 $tmo xvfb-run -a -n $((xn + 1)) -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$out/run.log" 2>&1 )
  fi
}
# round 4: paths run DH_JOBS at a time (default 3; each one has its own xvfb display and output folder)
# each path starts its display search at its own number (400, 403, ...): two "xvfb-run -a" starting together
# (ours or another job's) could pick the same display and kill each other's X ("X connection to :102 broken",
# iter 04 re-ship run: main_tamsin and ch1_nothungry lost their display)
xi=0; rm -f $OUT/xretry.log
for path in $paths; do
  while [ "$(jobs -rp | wc -l)" -ge "${DH_JOBS:-3}" ]; do wait -n; done
  run_path "$path" $((${DH_XBASE:-$((400 + ($$ % 40) * 40))} + 3 * xi)) &
  xi=$((xi + 1))
  sleep 2
done
wait
if [ -s $OUT/xretry.log ]; then cat $OUT/xretry.log; fi
for path in $paths; do
  out=$OUT/$path
  got=$(grep -oE "^ENDING $path [A-Z0-9]+" "$out/autoplay.log" 2>/dev/null | awk '{print $3}' | tail -1)
  menus=$(grep -c '^menu ' "$out/autoplay.log" 2>/dev/null)
  if [ "$got" = "${expect[$path]}" ]; then say "  $path -> $got  ok ($menus menus)"
  else say "  $path -> '${got:-none}' (expected ${expect[$path]})  FAIL $(grep -h '^TIMEOUT after' "$out/run.log" 2>/dev/null); see $out/run.log and $ROOT/traceback.txt"; fail=1; fi
done

say "== Try again after every bad end brings back the sound of the last choice (QA 03 S2)"
for path in $paths; do
  case $path in be0*|be1*) ;; *) continue;; esac
  eid=$(echo "$path" | tr a-z A-Z)
  r=$(grep -h "^RETRY $eid " $OUT/$path/autoplay.log 2>/dev/null | tail -1)
  if printf '%s' "$r" | grep -q "^RETRY $eid OK"; then say "  $r"
  else say "  $path: ${r:-no RETRY line}  FAIL"; fail=1; fi
done

say "== the timed choices run out (n2_timeout: default taken, no trust gained; n4_timeout: stand still, no wear/bite)"
for tp in n2_timeout n4_timeout; do
  t=$(grep -h "^TIMEOUT_CHECK" $OUT/$tp/autoplay.log 2>/dev/null | tail -1)
  if printf '%s' "$t" | grep -q "^TIMEOUT_CHECK ok"; then say "  $tp: $t  ok"; else say "  $tp: ${t:-no TIMEOUT_CHECK line}  FAIL"; fail=1; fi
done

say "== one of each person on screen (a far figure and a bust of the same person at one say line)"
dbl=$(cat $OUT/*/autoplay.log 2>/dev/null | grep "^DOUBLE" | sort -u)
nd=$(printf '%s' "$dbl" | grep -c "^DOUBLE")
say "  doubles: $nd"
if [ "$nd" != 0 ]; then printf '%s\n' "$dbl" | sed 's/^/    /'; fail=1; fi

say "== every staged hit (whip, cut-in, flash, shake, pulse) has a sound within 2 lines"
if hres=$(python3 "$ROOT/tools/sound/hits.py" "$ROOT/game/script" 2>&1); then say "  $(echo "$hres" | head -1)  ok"
else say "  FAIL: $hres"; fail=1; fi

say "== every asset under game/ has its own CREDITS.md line"
if cres=$(python3 "$ROOT/tools/credits_index.py" --check 2>&1); then say "  $(echo "$cres" | head -1)  ok"
else say "  FAIL: $cres"; fail=1; fi

say "== title-menu screens (round 1 shipped a crash here that no test opened)"
for mark in lostfound musicroom credits; do
  out=$OUT/menu_$mark; rm -rf "$out"; mkdir -p "$out"
  ( cd "$SDK" && DH_QA=$mark DH_OUT=$out RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
      timeout -k 10 180 xvfb-run -a -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$out/run.log" 2>&1 )
  exc=$(grep -h "EXCEPTION" "$out/autoplay.log" "$out/run.log" 2>/dev/null | head -2)
  if [ -f "$out/$mark.png" ] && [ -z "$exc" ]; then say "  $mark -> screen shot  ok"
  else say "  $mark -> ${exc:-no screenshot}  FAIL; see $out/run.log"; fail=1; fi
done

say "== every game-menu screen on the PHONE layout (round 2 shipped a phone-only crash on 5 of them)"
out=$OUT/menus_phone; rm -rf "$out"; mkdir -p "$out"
( cd "$SDK" && DH_QA=menus DH_VARIANT=phone DH_OUT=$out RENPY_SKIP_SPLASHSCREEN=1 SDL_AUDIODRIVER=dummy \
    timeout -k 10 240 xvfb-run -a -s "-screen 0 1600x1000x24" ./renpy.sh "$ROOT" > "$out/run.log" 2>&1 )
n=$(grep -c "^QA_READY menu_" "$out/autoplay.log" 2>/dev/null); n=${n:-0}
exc=$(grep -h "EXCEPTION" "$out/autoplay.log" 2>/dev/null | head -1)
stems=$(grep -h "^QA_STEMS" "$out/autoplay.log" 2>/dev/null | tail -1)
if [ "$n" -ge 7 ] && grep -q "^QA_DONE menus" "$out/autoplay.log" && [ -z "$exc" ] && ! printf '%s' "$stems" | grep -q "ogg"; then
  say "  $n screens opened on the phone layout  ok ($stems)"
else say "  phone menus: $n screens, ${exc:-no exception logged}, ${stems:-no stem line}  FAIL; see $out/run.log"; fail=1; fi

say "== exceptions in any run log"
exc=$(grep -l "EXCEPTION" $OUT/*/autoplay.log 2>/dev/null)
if [ -n "$exc" ]; then say "  EXCEPTION in: $exc"; fail=1; else say "  none"; fi
own_kill
ln -sfn "$OUT" /tmp/dhcheck.last 2>/dev/null
[ $fail = 0 ] && say "ALL OK" || say "FAILED"
exit $fail
