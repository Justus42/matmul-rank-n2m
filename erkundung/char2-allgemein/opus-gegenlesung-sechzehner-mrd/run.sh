#!/bin/sh
# Gegenlesung opus-gegenlesung-sechzehner-mrd: eigene Programme, nur Python 3 (Standardbibliothek).
# Aufruf: sh run.sh        (schnell, wenige Sekunden)
#         sh run.sh voll   (zusaetzlich alle 1395 H, zwei Bloecke von je unter 30 Minuten)
set -e
cd "$(dirname "$0")"
export PYTHONPATH="$(pwd)"
python3 zertifikat.py > ausgabe.txt
python3 syndrom24.py >> ausgabe.txt
python3 verfahren.py >> ausgabe.txt
if cmp -s ausgabe.txt referenz.txt; then echo "schnell: GLEICH"; else echo "schnell: VERSCHIEDEN"; exit 1; fi
if [ "$1" = "voll" ]; then
  python3 gegenproben.py > ausgabe-voll.txt
  python3 h_realdaten.py >> ausgabe-voll.txt
  if cmp -s ausgabe-voll.txt referenz-voll.txt; then echo "voll: GLEICH"; else echo "voll: VERSCHIEDEN"; exit 1; fi
fi
