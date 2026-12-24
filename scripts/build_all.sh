#!/usr/bin/env bash
# Rebuild every generated page, in the one order that works. Usage (from the repo root): bash scripts/build_all.sh
# It runs the whole pipeline twice and fails if the second run changes anything, because every script must be
# repeatable (a script that edits its own earlier output differently each time has corrupted dates before).
# After it prints BUILD OK, run: bash scripts/check_all.sh
set -u
cd "$(dirname "$0")/.."
STEPS=("pairfix.py apply" prices27.py polish32.py polish33.py polish34.py polish35.py polish36.py polish37.py sync_pricing.py hubs.py apipages.py hspro.py research.py calculator.py ui13.py homefaq.py polish18.py polish19.py polish20.py polish21.py polish22.py polish26.py polish30.py polish31.py links24.py versus.py about25.py "analytics29.py text" og17.py ux18.py site16.py polish39.py polish38.py agent17.py "analytics29.py tag" sitemap16.py security.py)
run() {
  for c in "${STEPS[@]}"; do
    out=$(python3 scripts/$c 2>&1) || { echo "FAILED: $c"; echo "$out" | tail -15; return 1; }
  done
}
run || exit 1
a=$(git diff | sha256sum)
run || exit 1
b=$(git diff | sha256sum)
if [ "$a" = "$b" ]; then echo "BUILD OK (repeatable). Files changed since the last commit: $(git status --short | wc -l)"
else echo "BUILD NOT REPEATABLE: the second run changed files. Find the script that isn't idempotent before committing."; exit 1; fi
