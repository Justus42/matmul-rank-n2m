#!/bin/sh
set -eu
cd "$(dirname "$0")"
# No external data. The only other repository files read are these modules.
echo 'Imports: ../astra-lean-kuerzung/active.py, check.py, support.py, exact.py' >&2
export PYTHONPATH=../astra-lean-kuerzung
unset PYTHONOPTIMIZE
result=$(python3 -B -S two.py && python3 -B -S relation.py)
printf '%s\n' "$result" | diff -u reference.txt -
printf '%s\n' "$result"
