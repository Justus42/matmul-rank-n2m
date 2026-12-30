#!/bin/sh
set -eu

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMPBIN=$(mktemp /tmp/antigravity-m20-exact.XXXXXX)
TMPV=$(mktemp /tmp/antigravity-m20-verify.XXXXXX)
TMPE=$(mktemp /tmp/antigravity-m20-exact-out.XXXXXX)
trap 'rm -f "$TMPBIN" "$TMPV" "$TMPE"' EXIT

PYTHONSAFEPATH=1 python3 "$DIR/verify.py" > "$TMPV"
diff -u "$DIR/ref/verify.txt" "$TMPV"

g++ -O3 -std=c++17 "$DIR/exact_check.cpp" -o "$TMPBIN"
"$TMPBIN" > "$TMPE"
diff -u "$DIR/ref/exact_check.txt" "$TMPE"

echo "ALL CHECKS MATCH REFERENCE OUTPUTS"
