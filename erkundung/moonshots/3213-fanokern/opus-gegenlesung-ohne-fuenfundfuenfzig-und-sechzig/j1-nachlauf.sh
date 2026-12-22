#!/bin/sh
# Re-runs Opus' j = 1 search (point sum >= 18) in a scratch directory and compares
# the full output byte for byte with the stored reference. Needs g++ (C++17).
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src="$here/../../../a10-a12/opus-c12-j1-lauf"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
grep -n 'if(sum<18||X.n!=3\*h-4)return;' "$src/search4orb-j1.cpp"
g++ -std=c++17 -O3 "$src/search4orb-j1.cpp" -o "$tmp/j1"
"$tmp/j1" full > "$tmp/voll.txt" 2>/dev/null
cmp "$tmp/voll.txt" "$src/ausgabe-j1-voll.txt" && echo "ausgabe-j1-voll.txt reproduziert"
tail -n 2 "$tmp/voll.txt"
