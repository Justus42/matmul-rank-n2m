#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
{ python3 local.py; python3 pencil.py; python3 direct.py; python3 gf4test.py; python3 gf4general.py; python3 gf4direct.py; } > "$tmp"
cat "$tmp"
diff -u ref.txt "$tmp"
