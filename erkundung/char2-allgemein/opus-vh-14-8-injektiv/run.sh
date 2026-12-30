#!/bin/sh
# Recomputes the complete scan of opus-vh-14-8-injektiv.md and the
# counter-checks and compares them with the reference outputs in ref/.
# Exit code 0 iff everything agrees.  Needs a C compiler (cc) and python3.
# Runtime about 15 minutes wall clock on 4 cores (just under 30 minutes CPU).
# Works with PYTHONSAFEPATH set: the modules put their own directory and
# ../opus-vh-14-8 on sys.path.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PYTHON:-python3}
CC=${CC:-cc}
JOBS=${JOBS:-4}
TMP=${TMPDIR:-/tmp}/opus-vh-14-8-injektiv.$$
mkdir -p "$TMP" || exit 2
status=0

"$CC" -O2 -o "$TMP/preis" "$HERE/preis.c" || { echo "compile failed"; exit 2; }

# inputs (the full type needs the pair table, a few minutes)
"$PY" "$HERE/eingaben.py" lin > "$TMP/lin.txt" 2> "$TMP/eingaben_lin.txt" || status=1
"$PY" "$HERE/eingaben.py" full > "$TMP/full.txt" 2> "$TMP/eingaben_full.txt" &
pid_full=$!

# scan lin (r <= 4) in JOBS parts while the full inputs are computed
i=0
while [ "$i" -lt "$JOBS" ]; do
    awk -v k="$JOBS" -v i="$i" 'NR % k == i' "$TMP/lin.txt" > "$TMP/lin_$i.in"
    "$TMP/preis" 4 < "$TMP/lin_$i.in" > "$TMP/scan_lin_$i.txt" &
    i=$((i + 1))
done
wait || status=1
wait "$pid_full" 2>/dev/null
[ -s "$TMP/full.txt" ] || { echo "no full inputs"; status=1; }

# scan full (r <= 3)
i=0
while [ "$i" -lt "$JOBS" ]; do
    awk -v k="$JOBS" -v i="$i" 'NR % k == i' "$TMP/full.txt" > "$TMP/full_$i.in"
    "$TMP/preis" 3 < "$TMP/full_$i.in" > "$TMP/scan_full_$i.txt" &
    i=$((i + 1))
done
wait || status=1

cat "$TMP/eingaben_lin.txt" "$TMP/eingaben_full.txt" > "$TMP/eingaben.txt"
"$PY" "$HERE/auswertung.py" "$TMP/ueberlebende.txt" "$TMP"/scan_lin_*.txt "$TMP"/scan_full_*.txt \
    > "$TMP/ausgabe.txt" || status=1
"$PY" "$HERE/gegenproben.py" "$TMP/ueberlebende.txt" "$TMP/preis" "$TMP/lin.txt" "$TMP/full.txt" \
    > "$TMP/gegenproben.txt" || status=1

for f in eingaben ausgabe ueberlebende gegenproben; do
    if ! cmp -s "$TMP/$f.txt" "$HERE/ref/$f.txt"; then
        echo "$f.txt differs from ref/$f.txt"
        diff "$HERE/ref/$f.txt" "$TMP/$f.txt" | head -20
        status=1
    fi
done
if [ -n "${KEEP:-}" ]; then echo "outputs kept in $TMP"; else rm -rf "$TMP"; fi
[ "$status" -eq 0 ] && echo "run.sh: all outputs agree with ref/"
exit "$status"
