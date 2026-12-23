#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 check.py > "$tmp"
diff -u ref.txt "$tmp"
cat "$tmp"
echo 'Referenzvergleich: OK'
