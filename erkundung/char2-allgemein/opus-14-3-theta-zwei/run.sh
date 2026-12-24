#!/bin/sh
# Reproduction for opus-14-3-theta-zwei.  Python 3 standard library only, about a second.
# 1. Runs kette.py, kern.py, kreuz.py and compares with the reference files.
# 2. Counter-checks: three deliberately falsified filter stages must change
#    the output, and the comparison must detect it.
# Exits 0 only if both parts succeed.  Works with PYTHONSAFEPATH=1 (no local imports).
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT INT TERM

python3 kette.py > "$TMP/kette.txt"
python3 kern.py > "$TMP/kern.txt"
python3 kreuz.py > "$TMP/kreuz.txt"
cmp "$TMP/kette.txt" kette-referenz.txt
cmp "$TMP/kern.txt" kern-referenz.txt
cmp "$TMP/kreuz.txt" kreuz-referenz.txt
echo "reference output reproduced (kette, kern, kreuz)"

gegenprobe() {
    # $1 = program, $2 = falsification, $3 = reference
    python3 "$1" "$2" > "$TMP/falsch.txt"
    if cmp -s "$TMP/falsch.txt" "$3"; then
        echo "counter-check FAILED: $1 $2 not detected" >&2
        exit 1
    fi
    echo "counter-check $1 $2: detected"
}
gegenprobe kette.py kf-aus kette-referenz.txt
gegenprobe kette.py fk-aus kette-referenz.txt
gegenprobe kette.py kern-gerade kette-referenz.txt
gegenprobe kern.py punkt kern-referenz.txt
echo "opus-14-3-theta-zwei: all checks passed"
