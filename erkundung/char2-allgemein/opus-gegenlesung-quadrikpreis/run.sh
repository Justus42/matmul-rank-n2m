#!/bin/sh
# Reproduces ausgaben/.  Python 3 with numpy and galois (pip install galois); needs the earlier review program
# ../../moonshots/claude/opus-gegenlesung-fable-randtyp/kernschritt.py and Fable's generator next to it.
set -e
cd "$(dirname "$0")"
mkdir -p ausgaben
python3 arithmetik.py > ausgaben/arithmetik.txt
python3 hebel.py > ausgaben/hebel.txt
python3 raeume.py 1 300 > ausgaben/raeume-seed1.txt
python3 raeume.py 2 300 > ausgaben/raeume-seed2.txt
tail -n 1 ausgaben/arithmetik.txt
tail -n 3 ausgaben/raeume-seed1.txt ausgaben/raeume-seed2.txt
