#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD"
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 1 2 3 15
sha256sum -c SHA256SUMS
python3 cert.py > "$tmp"
python3 verify.py >> "$tmp"
diff -u ref.txt "$tmp"
cat "$tmp"
printf '%s\n' 'Referenzvergleich: OK'
