#!/bin/sh
# Vom Begleitchat aus dem Bericht chatgpt-f2-kopplungspreis-44-9.md (§7) herausgelöst.
set -eu
cd "$(dirname "$0")"
PYTHONSAFEPATH=1 python3 pruefer.py > neu.txt
cmp neu.txt ausgabe.txt
rm -f neu.txt
echo "Prüfer: Ausgabe identisch mit ausgabe.txt."
