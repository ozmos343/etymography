#!/usr/bin/env bash
# deploy-wordspace.sh — one command for everything a shell script can cover.
#
# the honest limit: the artifact export cannot live in this script.
# there is no cli for it — artifact.export is an agent tool, not a
# command on disk (builtin-artifacts only handles the built-in artifacts,
# not etymology-explorer). so the export stays a one-line agent step
# before this script:
#
#   1. export the artifact (etymology-explorer) to a fresh index.html
#   2. ./deploy-wordspace.sh /path/to/exported/index.html
#
# with no argument it reuses the current deploy copy as input, which is
# what you want when the builder has already run.
#
# order: build (icons, manifest, sw.js, head injection) -> vercel deploy
# -> curl-verify live. set -e: any failure stops the deploy.
#
# env: ETYMOGRAPHY_SITE_URL (site url for og tags + live checks,
# default https://wordspace.casuconsulto.click), VERCEL_SCOPE
# (default ozmos). paths below are this workspace's layout: the
# deploy dir is a sibling vercel-apps checkout, not part of this repo,
# and the builder writes the full seven-file deploy set into it.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEPLOY_DIR="$HOME/workspace/vercel-apps/wordspace"
VERCEL="$HOME/workspace/vercel-cli/node_modules/.bin/vercel"
# site url: ETYMOGRAPHY_SITE_URL env wins, else the live default. exported
# so build-wordspace.py (which reads the same var) stamps the same url.
SITE="${ETYMOGRAPHY_SITE_URL:-https://wordspace.casuconsulto.click}"
export ETYMOGRAPHY_SITE_URL="$SITE"
EXPORT="${1:-}"

# 1. build
if [ -n "$EXPORT" ]; then
  python3 "$SCRIPT_DIR/build-wordspace.py" --input "$EXPORT"
else
  python3 "$SCRIPT_DIR/build-wordspace.py"
fi

# 2. deploy
cd "$DEPLOY_DIR"
"$VERCEL" deploy --prod --yes --scope "${VERCEL_SCOPE:-ozmos}"

# 3. curl-verify live. print pass/fail per check, exit non-zero on any fail.
fail=0
check() { # check <label> <command...>
  local label="$1"; shift
  if "$@" >/dev/null 2>&1; then
    echo "PASS: $label"
  else
    echo "FAIL: $label"
    fail=1
  fi
}

check "index.html 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/' | grep -qx 200"
# counts string derived from data.json, never hardcoded (Dec 11, 2026)
COUNTS="$(python3 -c "
import json
d = json.load(open('$SCRIPT_DIR/../data.json'))
print(f\"{len(d['nodes']):,} nodes, {len(d['edges']):,} edges, {len(d['families'])} families\")
")"
check "index.html counts string ($COUNTS)" \
  bash -c "curl -sf '$SITE/' | grep -q '$COUNTS'"
check "index.html builder block present once" \
  bash -c "[ \"\$(curl -sf '$SITE/' | grep -c 'wordspace-builder:begin')\" = 1 ]"
check "index.html manifest link + sw registration" \
  bash -c "curl -sf '$SITE/' | grep -q 'rel=\"manifest\"' && curl -sf '$SITE/' | grep -q 'serviceWorker.register'"
check "manifest.webmanifest 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/manifest.webmanifest' | grep -qx 200"
check "manifest.webmanifest parses as json" \
  bash -c "curl -sf '$SITE/manifest.webmanifest' | python3 -c 'import json,sys; json.load(sys.stdin)'"
check "sw.js 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/sw.js' | grep -qx 200"
check "apple-touch-icon.png 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/apple-touch-icon.png' | grep -qx 200"
check "og-image.png 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/og-image.png' | grep -qx 200"
check "icon-192.png 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/icon-192.png' | grep -qx 200"
check "icon-512.png 200" \
  bash -c "curl -sf -o /dev/null -w '%{http_code}' '$SITE/icon-512.png' | grep -qx 200"

echo "sw.js cache posture (live headers):"
curl -sI "$SITE/sw.js" | grep -i -E '^(cache-control|content-type):' || true

if [ "$fail" -ne 0 ]; then
  echo "deploy verification FAILED"
  exit 1
fi
echo "deploy verified: $SITE"
