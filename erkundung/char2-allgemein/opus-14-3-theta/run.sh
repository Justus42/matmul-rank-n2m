#!/bin/sh
# Reproduction for opus-14-3-theta.  Python 3 standard library only, a few seconds.
# Compares the fresh output with the reference files and exits 0 on agreement.
set -eu
cd "$(dirname "$0")"
python3 bilanz.py > bilanz.neu
python3 billig.py > billig.neu
cmp bilanz.neu bilanz-referenz.txt
cmp billig.neu billig-referenz.txt
rm -f bilanz.neu billig.neu
cat bilanz-referenz.txt billig-referenz.txt
echo "opus-14-3-theta: reference output reproduced"
