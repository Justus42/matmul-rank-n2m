#!/bin/sh
# Review probes. Runs both of Astra's scripts unchanged, then check.py.
set -eu
CDPATH='' cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sh ../astra-summenkern-vierzehn/run.sh > "$tmp/sv" 2>&1
sh ../astra-gegenbeispiel-fuenfzehn/run.sh > "$tmp/gf" 2>&1
echo 'astra-summenkern-vierzehn/run.sh: ok'
echo 'astra-gegenbeispiel-fuenfzehn/run.sh: ok'
PYTHONSAFEPATH=1 python3 -B -S check.py > "$tmp/out"
diff -u reference.txt "$tmp/out"
cat "$tmp/out"
