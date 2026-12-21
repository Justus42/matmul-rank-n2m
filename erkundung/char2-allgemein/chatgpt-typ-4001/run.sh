#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp frames.cpp capuniv.cpp mark14.py pruefe15.py "$tmp/"
(
 cd "$tmp"
 "${CXX:-c++}" -std=c++17 -O3 capuniv.cpp -o capuniv
 "${CXX:-c++}" -std=c++17 -O3 frames.cpp -o frames
 { ./capuniv; python3 mark14.py; } > typ-3000.out
 python3 pruefe15.py > typ-4001.out
)
diff -u typ-3000-referenz.txt "$tmp/typ-3000.out"
diff -u typ-4001-referenz.txt "$tmp/typ-4001.out"
cat "$tmp/typ-3000.out" "$tmp/typ-4001.out"
