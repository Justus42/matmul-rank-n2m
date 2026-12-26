#!/bin/sh
# Run the search binary on a row file with two processes (round-robin split).
# usage: par2.sh SEARCH ROWS OUT [args...]
set -eu
search=$1; rows=$2; out=$3; shift 3
awk 'NR%2==1' "$rows" > "$out.part0.rows"
awk 'NR%2==0' "$rows" > "$out.part1.rows"
"$search" "$@" < "$out.part0.rows" > "$out.part0" 2> "$out.part0.err" &
p0=$!
"$search" "$@" < "$out.part1.rows" > "$out.part1" 2> "$out.part1.err" &
p1=$!
wait $p0
wait $p1
sort -n "$out.part0" "$out.part1" > "$out"
cat "$out.part0.err" "$out.part1.err"
