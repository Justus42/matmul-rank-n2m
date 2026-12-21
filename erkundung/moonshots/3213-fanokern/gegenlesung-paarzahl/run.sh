#!/bin/sh
# Own checks for the review of the pair count (Python 3, standard library only).
set -e
cd "$(dirname "$0")"
echo "== p1_modell.py (Fano facts, synthetic Y path systems)"
python3 p1_modell.py 7 400
echo "== p2_schritte.py (steps 1 and 2, exhaustive small models)"
python3 p2_schritte.py 11
echo "== p3_verfahren.py (known binary decompositions and rank one rebasings)"
python3 p3_verfahren.py 20261221 12
