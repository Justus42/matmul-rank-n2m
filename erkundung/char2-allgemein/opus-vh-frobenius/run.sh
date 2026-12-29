#!/bin/sh
# Runs pruefe.py and gegenproben.py and compares their output with ref/ausgabe.txt.
# POSIX sh, Python 3 standard library only, under one minute.  Exit code 0 on success.
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
out=$(mktemp)
trap 'rm -f "$out"' EXIT
cd "$dir"
for prog in pruefe gegenproben; do
    echo "== $prog.py" >> "$out"
    python3 -B "$prog.py" >> "$out"
done
if cmp -s "$out" "$dir/ref/ausgabe.txt"; then
    echo "run.sh: output equals ref/ausgabe.txt"
else
    echo "run.sh: output differs from ref/ausgabe.txt" >&2
    diff "$out" "$dir/ref/ausgabe.txt" >&2 || true
    exit 1
fi
