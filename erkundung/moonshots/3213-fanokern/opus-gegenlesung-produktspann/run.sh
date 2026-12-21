#!/bin/sh
# Reproduces all runs of the review (Python 3.10+, standard library only).
# Total time under one minute.
set -e
cd "$(dirname "$0")"
python3 lauf_a.py 1 > lauf_a.txt 2>&1
python3 lauf_b.py 1 > lauf_b.txt 2>&1
python3 lauf_c.py 1 > lauf_c.txt 2>&1
