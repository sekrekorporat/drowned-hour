#!/bin/bash
# Build the Ren'Py web version and publish it on GitHub Pages (branch gh-pages of sekrekorporat/drowned-hour).
# Usage: tools/release_web.sh [--no-push]    (run through heavyq: /work/pale-atlas-ops/heavyq vn-<marker> -- tools/release_web.sh)
# Leaves the build in /tmp/dh-web/drowned-hour-*-web and a zip in /tmp/dh-web/drowned-hour-web.zip.
set -euo pipefail
cd "$(dirname "$0")/.."; ROOT=$PWD; SDK=${RENPY_SDK:-$ROOT/tools/renpy-8.6.2-sdkarm}
export HOME=/tmp/rphome; mkdir -p "$HOME"
rm -rf /tmp/dh-web; mkdir -p /tmp/dh-web
( cd "$SDK" && nice -n 10 ./renpy.sh launcher web_build "$ROOT" --destination /tmp/dh-web ) > /tmp/dh-web.log 2>&1 \
  || { tail -20 /tmp/dh-web.log; exit 1; }
WEB=$(ls -d /tmp/dh-web/*-web | head -1)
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
( cd "$WEB" && zip -qr /tmp/dh-web/drowned-hour-web.zip . )
echo "web build: $WEB ($(du -sh "$WEB" | cut -f1))"
[ "${1:-}" = "--no-push" ] && exit 0
SHA=$(git -C "$ROOT" rev-parse --short HEAD)
TMP=$(mktemp -d); cp -r "$WEB"/. "$TMP"/
cd "$TMP"; git init -q; git checkout -q -b gh-pages; git add -A
git -c user.name="Sekre Korporat" -c user.email="sekrekorporat@users.noreply.github.com" commit -qm "web build of $SHA"
git push -qf "https://github.com/sekrekorporat/drowned-hour.git" gh-pages
echo "pushed gh-pages ($SHA)"; rm -rf "$TMP"
