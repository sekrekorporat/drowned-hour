#!/bin/bash
# Build the Ren'Py web version and publish it on GitHub Pages (branch gh-pages of sekrekorporat/drowned-hour).
# Usage: tools/release_web.sh [--no-push|--push-only]    (run through heavyq: /work/pale-atlas-ops/heavyq vn-<marker> -- tools/release_web.sh)
# Leaves the build in $OUT/site and a zip in $OUT/drowned-hour-web.zip (OUT = $DH_WEB_DIR, default /tmp/dh-web).
set -euo pipefail
cd "$(dirname "$0")/.."; ROOT=$PWD; SDK=${RENPY_SDK:-$ROOT/tools/renpy-8.6.2-sdkarm}
OUT=${DH_WEB_DIR:-/tmp/dh-web}
REAL_HOME=$HOME; export HOME=/tmp/rphome; mkdir -p "$HOME"   # Ren'Py keeps its prefs out of ~
if [ "${1:-}" != "--push-only" ]; then
rm -rf "$OUT"; mkdir -p "$OUT/site"
( cd "$SDK" && nice -n 10 ./renpy.sh launcher web_build "$ROOT" --destination "$OUT/site" ) > "$OUT.log" 2>&1 \
  || { tail -20 "$OUT.log"; exit 1; }
fi
WEB=$OUT/site   # web_build writes straight into --destination
[ -f "$WEB/index.html" ] || { echo "no index.html in $WEB"; exit 1; }
touch "$WEB/.nojekyll"
python3 - "$WEB/index.html" "$ROOT/tools/web/rotate_hint.html" <<'PY'
import sys
p, h = sys.argv[1], open(sys.argv[2]).read()
s = open(p).read()
if 'dh-rotate' not in s:
    s = s.replace('</body>', h + '\n</body>', 1) if '</body>' in s else s + h
    open(p, 'w').write(s)
PY
rm -f "$OUT/drowned-hour-web.zip"; ( cd "$WEB" && zip -qr "$OUT/drowned-hour-web.zip" . )
echo "web build: $WEB ($(du -sh "$WEB" | cut -f1))"
# Round 3 (MUST 1): before publishing, open every game-menu screen on a touch phone (844x390) in the LOCAL build.
# A Ren'Py exception or a missing screen stops the release. DH_SKIP_MENUS=1 skips it (not for shipping builds).
if [ "${1:-}" != "--push-only" ] && [ "${DH_SKIP_MENUS:-0}" != 1 ]; then
  PORT=${DH_MENU_PORT:-8765}
  ( cd "$WEB" && exec python3 -m http.server "$PORT" --bind 127.0.0.1 ) > "$OUT.http.log" 2>&1 &
  HTTP=$!; sleep 1
  MOUT=${DH_MENU_OUT:-$OUT/menus}
  if ! HOME=/tmp/pwhome python3 "$ROOT/tools/webqa/dh_menus.py" "http://127.0.0.1:$PORT/" "$MOUT" 844x390; then
    kill $HTTP 2>/dev/null; echo "menu check FAILED: not publishing (shots + log in $MOUT)"; exit 1
  fi
  kill $HTTP 2>/dev/null
  echo "menu check ok: shots in $MOUT"
fi
[ "${1:-}" = "--no-push" ] && exit 0
export HOME=$REAL_HOME   # git needs the real ~/.gitconfig (gh credential helper)
SHA=$(git -C "$ROOT" rev-parse --short HEAD)
TMP=$(mktemp -d); cp -r "$WEB"/. "$TMP"/
cd "$TMP"; git init -q; git checkout -q -b gh-pages; git add -A
git -c user.name="Sekre Korporat" -c user.email="sekrekorporat@users.noreply.github.com" commit -qm "web build of $SHA"
git push -qf "https://github.com/sekrekorporat/drowned-hour.git" gh-pages
echo "pushed gh-pages ($SHA)"; rm -rf "$TMP"
