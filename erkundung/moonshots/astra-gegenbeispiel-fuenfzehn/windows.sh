#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
here=$PWD
(
    cd ../../char2-allgemein/chatgpt-m15-frobenius-koszul
    PYTHONPATH="$PWD:$here" python3 -B -S "$here/frozen.py"
) > "$tmp/frozen"
diff -u frozen.txt "$tmp/frozen"
cat "$tmp/frozen"
export PYTHONPATH=$here
g++ -std=c++17 -O3 -Wall -Wextra lines.cpp -o "$tmp/lines"
python3 -B -S projected.py > "$tmp/input"
"$tmp/lines" < "$tmp/input" > "$tmp/output"
diff -u projection.txt "$tmp/output"
grep -v '^pass' "$tmp/output"
python3 -B -S projected.py "$tmp/output"
(
    cd ../../char2-allgemein/chatgpt-m15-frobenius-koszul
    PYTHONPATH="$PWD:$here" python3 -B -S "$here/lift.py"
) > "$tmp/lifts"
g++ -std=c++17 -O3 -Wall -Wextra lift.cpp -o "$tmp/lift"
"$tmp/lift" < "$tmp/lifts" > "$tmp/ranks"
diff -u lift.txt "$tmp/ranks"
cat "$tmp/ranks"
