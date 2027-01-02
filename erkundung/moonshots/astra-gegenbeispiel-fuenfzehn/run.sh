#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")"
export PYTHONPATH="$PWD:$PWD/../astra-lean-kuerzung:$PWD/../astra-summenkern-vierzehn"
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
sha256sum -c SHA256SUMS
g++ -std=c++17 -O3 -Wall -Wextra scan.cpp -o "$tmp/scan"
python3 -B -S masks.py > "$tmp/masks"
"$tmp/scan" < "$tmp/masks" > "$tmp/data"
{
    python3 -B -S tree.py
    python3 -B -S register.py "$tmp/data" "$tmp/pre"
    python3 -B -S cores.py "$tmp/data"
    python3 -B -S extras.py
    python3 -B -S dual.py "$tmp/pre" "$tmp/rest"
} > "$tmp/result"
diff -u reference.txt "$tmp/result"
diff -u before-dual.txt "$tmp/pre"
diff -u rest.txt "$tmp/rest"
cat "$tmp/result"
sh ./windows.sh
