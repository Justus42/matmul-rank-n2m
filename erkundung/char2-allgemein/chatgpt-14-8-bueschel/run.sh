#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 check.py > "$tmp"
cat "$tmp"
diff -u ref.txt "$tmp"
echo "Referenzvergleich: OK"
