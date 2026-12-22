#!/bin/bash
# Reproduces all outputs of this review and compares them byte for byte with ref/.
set -euo pipefail
cd "$(dirname "$0")"
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' EXIT
python3 lokal.py          > "$OUT/lauf-lokal.txt"
python3 schluessel.py     > "$OUT/lauf-schluessel.txt"
python3 reihenfolge.py    > "$OUT/lauf-reihenfolge.txt"
python3 ohne-t-null.py    > "$OUT/lauf-ohne-t-null.txt"
python3 ohne-kapazitaet.py > "$OUT/lauf-ohne-kapazitaet.txt"
python3 rest-kappa.py     > "$OUT/lauf-rest-kappa.txt"
python3 gemeinsam.py      > "$OUT/lauf-gemeinsam.txt"
python3 register.py       > "$OUT/lauf-register.txt"
for f in "$OUT"/*.txt; do
  cmp "$f" "ref/$(basename "$f")"
done
echo "all $(ls "$OUT" | wc -l) outputs identical to ref/"
