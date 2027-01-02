#!/bin/sh
# optional directed exploratory searches, substantially slower than run.sh
set -eu
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
for p in k4_orient k4_search recolour_search exchange; do
  python3 -u "$p.py" > "$p.replay.txt"
done
