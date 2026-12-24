#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
python3 check.py > "$tmp/actual.txt"
diff -u reference.txt "$tmp/actual.txt"
cat "$tmp/actual.txt"
for m in square mixed; do
    if python3 check.py --mutant "$m" > "$tmp/$m.txt" 2>&1; then
        echo "ERROR: mutant $m passed" >&2
        exit 1
    fi
    grep -q 'symbolic square-channel identity differs' "$tmp/$m.txt"
    printf 'mutation %s detected\n' "$m"
done
