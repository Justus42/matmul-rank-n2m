#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(pwd)
sha256sum -c ref/input.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/src" "$tmp/input" "$tmp/ref"
cp src/*.py "$tmp/src/"
cp input/*.jsonl "$tmp/input/"
cd "$tmp"
# First and main filters. At most two processes run at once.
python3 -B src/rest_first.py 1 0 > first-u1.out 2> first-u1.log &
a=$!
python3 -B src/rest.py 0 1 > main-u0-1.out 2> main-u0-1.log &
b=$!
wait "$a"
wait "$b"
python3 -B src/rest.py 1 0 > main-u1-0.out 2> main-u1-0.log &
a=$!
python3 -B src/rest.py 0 0 > main-u0-0.out 2> main-u0-0.log &
b=$!
wait "$a"
wait "$b"
# Reconstruct the capped length pilot on the new registers.
python3 -B src/pilot.py 1 0 > pilot-u1-0.out 2> pilot-u1-0.log &
a=$!
python3 -B src/pilot.py 0 0 > pilot-u0-0.out 2> pilot-u0-0.log &
b=$!
wait "$a"
wait "$b"
python3 -B src/pilot.py 0 1 > pilot-u0-1.out 2> pilot-u0-1.log
python3 -B src/independent.py > independent.out
rc=0
python3 -B src/independent.py --false > false.out 2> false.err || rc=$?
test "$rc" -eq 1
python3 -B src/summarize.py > summary.out
for f in first-u1.out main-u1-0.out main-u0-0.out main-u0-1.out pilot-u1-0.out pilot-u0-0.out pilot-u0-1.out independent.out false.out summary.out; do
    cmp "$f" "$base/ref/$f"
    printf 'Referenz identisch: %s\n' "$f"
done
for f in new-u1-0.jsonl joint-u1-0.jsonl joint-u0-0.jsonl joint-u0-1.jsonl pilot-u1-0.jsonl pilot-u0-0.jsonl pilot-u0-1.jsonl; do
    cmp "ref/$f" "$base/ref/$f"
    printf 'Register identisch: %s\n' "$f"
done
cat main-u1-0.out main-u0-0.out main-u0-1.out pilot-u1-0.out pilot-u0-0.out pilot-u0-1.out independent.out
printf '%s\n' 'Gegenprobe absichtlich verfälscht erkannt, Rückgabecode 1. Vollständiger Referenzvergleich erfolgreich.'
