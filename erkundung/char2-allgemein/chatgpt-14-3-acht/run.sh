#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$ROOT"
export PYTHONDONTWRITEBYTECODE=1
OUT=$(mktemp -d "${TMPDIR:-/tmp}/dot-143.XXXXXX")
trap 'rm -rf "$OUT"' 0
trap 'exit 1' 1 2 15
python3 "$ROOT/check.py" > "$OUT/ours.txt"
cmp "$OUT/ours.txt" ref/check.txt
python3 "$ROOT/upstream/pruefe_hebung.py" "$ROOT/upstream/modell-888.txt" > "$OUT/opus.txt"
cmp "$OUT/opus.txt" ref/opus.txt
python3 "$ROOT/upstream/kappa_hyperebene.py" "$ROOT/upstream/kappa-modell-888.txt" > "$OUT/hyp.txt"
cmp "$OUT/hyp.txt" ref/hyp.txt
cat "$OUT/ours.txt" "$OUT/opus.txt"
echo 'POSIX reference comparison: OK'
