#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
python3 -I check.py > "$tmp/check.txt"
diff -u ref/check.txt "$tmp/check.txt"
cat "$tmp/check.txt"
python3 -I check.py --controls > "$tmp/controls.txt"
diff -u ref/controls.txt "$tmp/controls.txt"
cat "$tmp/controls.txt"
# Intentionally falsify the f1 assumption. This invocation MUST fail.
# Compare stdout and verify the reason, not the machine-specific traceback path.
if python3 -I check.py --falsified-f1 > "$tmp/falsified.txt" 2> "$tmp/err.txt"; then
    echo "ERROR: falsified hypothesis was not detected" >&2
    exit 1
fi
diff -u ref/falsified-f1.txt "$tmp/falsified.txt"
grep -q 'rank-one outer K witness detected' "$tmp/err.txt"
echo "deliberately falsified-f1 test failed as expected; all three reference comparisons identical"
