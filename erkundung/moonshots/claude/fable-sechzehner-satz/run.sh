#!/bin/sh
# Runs all programs of this folder and compares the output with referenz.txt.
# Needs python3 with numpy (only zweiter_rahmen.py uses numpy).  Works with PYTHONSAFEPATH=1.
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
out=$(mktemp)
trap 'rm -f "$out"' EXIT
for prog in atome keimpaare straff flaggen zweiter_rahmen; do
    echo "== $prog.py" >> "$out"
    python3 "$dir/$prog.py" >> "$out"
done
if cmp -s "$out" "$dir/referenz.txt"; then
    echo "run.sh: output equals referenz.txt"
else
    echo "run.sh: output differs from referenz.txt" >&2
    diff "$out" "$dir/referenz.txt" >&2 || true
    exit 1
fi
