#!/bin/sh
# Nachrechnung zu opus-theta-zwei-allgemein.md.
# POSIX sh, nur python3 (Standardbibliothek), keine Pakete, kein pip.
# Aufruf aus beliebigem Verzeichnis:  sh run.sh
# Rueckgabecode 0 genau dann, wenn alle Pruefungen bestehen, die absichtlich
# verfaelschte Gegenprobe (vertauschte Gewichte) scheitert und die Ausgabe
# mit referenz.txt uebereinstimmt.  Laufzeit etwa 10 Sekunden auf einem Kern.
set -eu
unset PIP_TARGET PIP_PREFIX PYTHONPATH 2>/dev/null || true
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
OUT=$(mktemp)
trap 'rm -f "$OUT"' EXIT
python3 -I "$DIR/km_proben.py" > "$OUT"
if diff "$DIR/referenz.txt" "$OUT" > /dev/null; then
  echo "run.sh: alle Pruefungen bestanden, Gegenprobe erkannt, Ausgabe gleich referenz.txt"
else
  diff "$DIR/referenz.txt" "$OUT" || true
  echo "run.sh: Ausgabe weicht von referenz.txt ab" >&2
  exit 1
fi
