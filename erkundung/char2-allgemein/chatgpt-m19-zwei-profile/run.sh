#!/bin/sh
set -eu
cd "$(dirname "$0")"
node aufschr.js > starr.neu.json
node gegenlauf.js > gegenlauf.neu.json
cmp starr.neu.json gegenlauf.neu.json
cmp starr.neu.json starr.json
python3 restplus.py > rest.neu.txt
cmp rest.neu.txt rest.txt
printf 'Aufzählung und Gegenlauf stimmen überein.\n'
