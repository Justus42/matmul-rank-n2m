#!/usr/bin/env bash
# Runs the three own checks of this review and compares with the stored outputs.
set -euo pipefail
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d); trap 'rm -rf -- "$tmp"' EXIT
cd "$here"
python3 -I regeln.py      > "$tmp/regeln.txt"
python3 -I breite_eins.py > "$tmp/breite_eins.txt"
python3 -I lemma_d.py     > "$tmp/lemma_d.txt"
for f in regeln breite_eins lemma_d; do diff -u "$f.txt" "$tmp/$f.txt"; done
echo 'Alle drei Ausgaben stimmen.'
