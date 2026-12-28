#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
python3 check.py > "$out"
diff -u ref/check.txt "$out"
cat "$out"
printf '%s\n' 'Referenzvergleich: identisch.'
