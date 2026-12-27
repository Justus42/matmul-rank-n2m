#!/bin/sh
set -eu
cd "$(dirname "$0")"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
py() {
 s=$1;shift
 python3 -c 'import sys,runpy;p=sys.argv[1];sys.path.insert(0,"src");sys.argv=sys.argv[1:];runpy.run_path(p,run_name="__main__")' "src/$s.py" "$@"
}
c++ -O3 -std=c++17 src/exceptional.cpp -o "$TMP/exceptional"
c++ -O3 -std=c++17 src/exceptional_orbit.cpp -o "$TMP/orbit"
py exceptional_aut "$TMP/gens.txt"
"$TMP/exceptional" "$TMP/curves.txt"
"$TMP/orbit" "$TMP/gens.txt" "$TMP/curves.txt" "$TMP/exceptional-reps.txt"
cmp "$TMP/exceptional-reps.txt" ref/exceptional-reps.txt
py exceptional_lift "$TMP/exceptional-reps.txt" "$TMP/exceptional-rest.jsonl"
py exceptional_coupled "$TMP/exceptional-rest.jsonl" "$TMP/exceptional1-rest.jsonl" 1 >"$TMP/1.txt" &
pa=$!
py exceptional_coupled "$TMP/exceptional-rest.jsonl" "$TMP/exceptional2-rest.jsonl" 2 >"$TMP/2.txt" &
pb=$!
code=0
wait "$pa" || code=1
wait "$pb" || code=1
[ "$code" -eq 0 ]
py exceptional_coupled "$TMP/exceptional-rest.jsonl" "$TMP/exceptional3-rest.jsonl" 3 >"$TMP/3.txt"
for u in 1 2 3; do tail -1 "$TMP/$u.txt"; done >"$TMP/counts.txt"
cmp "$TMP/counts.txt" ref/exceptional-counts.txt
py canon "$TMP/exceptional-rest.jsonl" "$TMP/exceptional1-rest.jsonl" "$TMP/exceptional2-rest.jsonl" "$TMP/exceptional3-rest.jsonl" >"$TMP/hashes.txt"
cmp "$TMP/hashes.txt" ref/exceptional-hashes.txt
cat "$TMP/counts.txt"
printf 'exceptional registers match\n'
