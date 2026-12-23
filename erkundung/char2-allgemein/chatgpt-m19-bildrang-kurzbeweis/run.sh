#!/bin/sh
# Vom Begleitchat aus §5 des Berichts herausgelöst.
set -eu
cd "$(dirname "$0")"
PYTHONSAFEPATH=1 python3 regression.py > neu.txt
cmp neu.txt ausgabe.txt
rm -f neu.txt
echo "Regressionstest: Ausgabe identisch."
