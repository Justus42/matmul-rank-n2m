#!/bin/sh
# Reproduces ausgaben/.  Python 3 with numpy and galois (pip install galois); together about two minutes.
set -e
cd "$(dirname "$0")"
mkdir -p ausgaben
python3 arithmetik.py > ausgaben/arithmetik.txt
python3 kernschritt.py 1 300 > ausgaben/kernschritt-seed1.txt
python3 kernschritt.py 2 300 > ausgaben/kernschritt-seed2.txt
tail -n 2 ausgaben/arithmetik.txt ausgaben/kernschritt-seed1.txt ausgaben/kernschritt-seed2.txt
