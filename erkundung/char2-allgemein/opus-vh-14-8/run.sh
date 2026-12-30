#!/bin/sh
# Recomputes all tables of opus-vh-14-8.md and the counter-checks and compares
# them with the reference outputs in ref/.  Exit code 0 iff both agree.
# Runtime about 15 minutes on one core.  Works with PYTHONSAFEPATH set: the
# modules put their own directory on sys.path.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PYTHON:-python3}
TMP=${TMPDIR:-/tmp}/opus-vh-14-8.$$
mkdir -p "$TMP" || exit 2
status=0
"$PY" "$HERE/pruefe.py" > "$TMP/ausgabe.txt" || status=1
"$PY" "$HERE/gegenproben.py" > "$TMP/gegenproben.txt" || status=1
cmp -s "$TMP/ausgabe.txt" "$HERE/ref/ausgabe.txt" || { echo "pruefe.py: output differs from ref/ausgabe.txt"; diff "$HERE/ref/ausgabe.txt" "$TMP/ausgabe.txt" | head -40; status=1; }
cmp -s "$TMP/gegenproben.txt" "$HERE/ref/gegenproben.txt" || { echo "gegenproben.py: output differs from ref/gegenproben.txt"; status=1; }
rm -rf "$TMP"
[ "$status" -eq 0 ] && echo "run.sh: all outputs agree with ref/"
exit "$status"
