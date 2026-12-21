#!/bin/sh
# Python 3, standard library only.  modell, stufe1, fable_frage: a few seconds each.
# lift_messung stops itself after 60 seconds (measurement, not a decision).
set -e
cd "$(dirname "$0")"
python3 modell.py      | diff - modell.txt
python3 stufe1.py      | diff - stufe1.txt
python3 fable_frage.py | diff - fable_frage.txt
python3 lift_messung.py 3571246 60
echo "outputs identical"
