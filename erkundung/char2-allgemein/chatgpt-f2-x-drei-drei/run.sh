#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
python3 check.py > "$tmp"
cat "$tmp"
diff -u ref/check.txt "$tmp"
printf '%s\n' 'Referenzvergleich OK.'
