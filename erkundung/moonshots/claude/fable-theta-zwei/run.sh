#!/bin/sh
# Nachrechnung zu fable-theta-zwei.md.  POSIX sh, nur Python-Standardbibliothek, kein pip.
# Rueckgabecode 0 genau dann, wenn alle Pruefungen bestehen, die Gegenproben erkannt werden
# und die Ausgabe mit referenz.txt uebereinstimmt.  Laufzeit rund zwei Minuten auf einem Kern.
set -eu
unset PIP_TARGET PIP_PREFIX PYTHONPATH PYTHONHOME || true
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -I -B "$dir/pruefung.py" > "$tmp"
cmp -s "$tmp" "$dir/referenz.txt" || { echo "Ausgabe weicht von referenz.txt ab" >&2; diff "$tmp" "$dir/referenz.txt" >&2 || true; exit 1; }
echo "fable-theta-zwei: alle Pruefungen bestanden, Ausgabe gleich referenz.txt"
