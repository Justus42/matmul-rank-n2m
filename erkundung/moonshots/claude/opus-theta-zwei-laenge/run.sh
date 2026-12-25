#!/bin/sh
# Full run: model calibration, fixed-seed searches, register split, counter-check.
# No packages are installed; inherited pip and Python path settings are cleared anyway.
set -eu
unset PIP_TARGET PIP_PREFIX PIP_USER PYTHONPATH PYTHONHOME 2>/dev/null || true
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
reg="$here/../../../char2-allgemein/chatgpt-14-3-h4/ref/rest.jsonl"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
{
  python3 -I -B lauf.py modell
  python3 -I -B lauf.py suche
  python3 -I -B register.py "$reg"
} > "$out"
if ! diff -u referenz.txt "$out"; then
  echo "FAIL: output differs from referenz.txt" >&2
  exit 1
fi
echo "reference output reproduced"
# Counter-check: with the falsified tau the maximal model must not contain the target.
if python3 -I -B lauf.py gegenprobe 2>/dev/null; then
  echo "FAIL: counter-check was not detected" >&2
  exit 1
fi
echo "counter-check detected as intended"
echo "ok"
