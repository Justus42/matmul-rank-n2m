#!/bin/sh
# Gegenlesung opus-gegenlesung-kopplungspreis: eigene Nachrechnung und Lauf von Dots Prüfer.
set -eu
cd "$(dirname "$0")"
python3 -I nachrechnung.py > neu.txt
cmp neu.txt ausgabe.txt
rm -f neu.txt
echo "Nachrechnung: Ausgabe identisch mit ausgabe.txt."
sh ../chatgpt-f2-kopplungspreis-44-9/run.sh
