#!/bin/sh
# Runs the checks and counter-checks of this folder and compares the output with referenz.txt.
# Needs python3 with numpy.  Works with PYTHONSAFEPATH=1.  About half a minute.
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
out=$(mktemp)
trap 'rm -f "$out"' EXIT
for prog in pruefung gegenproben; do
    echo "== $prog.py" >> "$out"
    python3 -B "$dir/$prog.py" >> "$out"
done
if cmp -s "$out" "$dir/referenz.txt"; then
    echo "run.sh: output equals referenz.txt"
else
    echo "run.sh: output differs from referenz.txt" >&2
    diff "$out" "$dir/referenz.txt" >&2 || true
    exit 1
fi
