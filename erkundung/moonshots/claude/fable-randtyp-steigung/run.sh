#!/bin/sh
# Reproduces the outputs in ausgaben/.  Python 3 with numpy; all runs together take about three minutes.
set -e
cd "$(dirname "$0")"
mkdir -p ausgaben
python3 schranke.py > ausgaben/schranke.txt
python3 grundverfahren.py > ausgaben/grundverfahren.txt
python3 stichprobe.py 1 300 > ausgaben/stichprobe-seed1.txt
python3 stichprobe.py 2 300 > ausgaben/stichprobe-seed2.txt
tail -n 4 ausgaben/stichprobe-seed1.txt ausgaben/stichprobe-seed2.txt
# Not part of the default run (twice ten minutes): the search for schemes with H-relations.
#   python3 suche_k2.py 1 600 > ausgaben/suche-seed1.txt
#   python3 suche_k2.py 2 600 > ausgaben/suche-seed2.txt
