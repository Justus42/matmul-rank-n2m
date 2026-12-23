#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
out=$(mktemp)
trap 'rm -f "$out"' EXIT HUP INT TERM
python3 short.py > "$out"
diff -u short.out "$out"
printf '%s\n' 'All reference outputs match.'
