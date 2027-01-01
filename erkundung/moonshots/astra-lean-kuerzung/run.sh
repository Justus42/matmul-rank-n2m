#!/bin/sh
set -eu
cd -P "$(dirname "$0")"
export LC_ALL=C
unset PYTHONSAFEPATH PYTHONOPTIMIZE PYTHONPATH
result=$(mktemp)
trap 'rm -f "$result"' EXIT
trap 'exit 1' HUP INT TERM
python3 -E -s -B binary.py > "$result"
python3 -E -s -B check.py >> "$result"
diff -u reference.txt "$result"
cat "$result"
