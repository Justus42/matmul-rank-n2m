#!/bin/sh
# Reproduces the Q feature test of fable-m15-q-merkmal.md and runs the counter-checks.
# POSIX sh; needs a C++17 compiler (CXX, default g++) and python3 (PYTHON).
# Works from any directory; python runs with -I.  Exit code 0 iff every comparison succeeds.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/m15q.XXXXXX")
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
CXX=${CXX:-g++}
PY=${PYTHON:-python3}
LC_ALL=C; export LC_ALL

fail() { echo "FAIL: $*" >&2; exit 1; }
same() { cmp -s "$1" "$2" || { diff "$1" "$2" | head -20 >&2; fail "$3"; }; }
M="$HERE/ref/models.txt"

echo "[1] build"
"$CXX" -O2 -std=c++17 -o "$WORK/qmerk" "$HERE/src/qmerk.cpp"

echo "[2] input lines: base test recomputed (all targets, plane set)"
"$WORK/qmerk" base < "$M" > "$WORK/base.txt"
[ "$(wc -l < "$WORK/base.txt")" -eq 228 ] || fail "base: number of lines"
paste -d'#' "$M" "$WORK/base.txt" | awk -F'#' '{ n=split($1,a," "); m=split($2,b," "); if(a[n]!=b[m] || b[m-2]!=45) bad++ } END{ exit bad+0 }' \
  || fail "base test differs from the input lines"

echo "[3] Q feature test: u = 2 (moving rank-one models) and u = 3 (B* = 26, 27 without rank-one transporter), in parallel"
"$WORK/qmerk" u2 < "$M" > "$WORK/u2.txt" & p2=$!
"$WORK/qmerk" u3 < "$M" > "$WORK/u3.txt" & p3=$!
wait "$p2" || fail "u2 run"
wait "$p3" || fail "u3 run"
for u in u2 u3; do
  grep -v '^S ' "$WORK/$u.txt" > "$WORK/$u.sum"
  grep '^S ' "$WORK/$u.txt" | sort | cksum > "$WORK/$u-rest.cksum"
  same "$WORK/$u.sum" "$HERE/ref/$u.sum" "$u summary differs from ref"
  same "$WORK/$u-rest.cksum" "$HERE/ref/$u-rest.cksum" "$u list of surviving classes differs from ref"
done
tally() { awk -F'|' '{ t++; if($0 ~ /pass 0/ || $0 ~ /survivors 0 /) x++; else if($0 ~ /forced/) f++; else e++ }
  END{ printf "models %d, excluded %d, left with the forced class %d, left with a class register %d\n", t, x+0, f+0, e+0 }' "$1"; }
echo "    u = 2: $(tally "$WORK/u2.sum")"
echo "    u = 3: $(tally "$WORK/u3.sum")"
{ tally "$WORK/u2.sum"; tally "$WORK/u3.sum"; } > "$WORK/tally.txt"
same "$WORK/tally.txt" "$HERE/ref/tally.txt" "tally differs from ref"

echo "[4] counter-check A starts in the background: independent recomputation (python)"
"$WORK/qmerk" sample 131 < "$M" | grep '^C ' > "$WORK/sample.txt"
"$PY" -I "$HERE/check/verify.py" "$M" "$WORK/u2.txt" "$WORK/u3.txt" "$WORK/sample.txt" > "$WORK/verify.txt" 2>&1 & pv=$!

echo "[5] counter-check B: value of the form on chi = 1 types left free"
"$WORK/qmerk" u2free < "$M" | grep -v '^S ' > "$WORK/u2free.sum"
"$WORK/qmerk" u3free < "$M" | grep -v '^S ' > "$WORK/u3free.sum"
for u in u2 u3; do
  same "$WORK/${u}free.sum" "$HERE/ref/${u}free.sum" "${u}free differs from its ref"
  if cmp -s "$WORK/${u}free.sum" "$WORK/$u.sum"; then fail "${u}free did not change the result"; fi
  # every forced class must pass once the common n is dropped
  if grep 'forced' "$WORK/${u}free.sum" | grep -v 'best 45 pass 1' | grep -q .; then fail "${u}free: a forced class fails"; fi
  echo "    ${u}free: $(tally "$WORK/${u}free.sum")"
done

echo "[6] counter-check C: orbit sizes of the class representatives against a brute-force count"
{ grep ' | 32 1024 65536 |' "$M" | head -n 1; grep ' | 16 512 32768 |' "$M" | head -n 1; grep ' | 32 1024 32768 |' "$M" | head -n 1; } > "$WORK/cover.in"
"$WORK/qmerk" cover < "$WORK/cover.in" > "$WORK/cover.txt"
same "$WORK/cover.txt" "$HERE/ref/cover.txt" "cover differs from ref"
[ "$(grep -c ' equal$' "$WORK/cover.txt")" -eq 3 ] || fail "orbit cover"
cat "$WORK/cover.txt" | sed 's/^/    /'

echo "    waiting for counter-check A"
wait "$pv" || { cat "$WORK/verify.txt" >&2; fail "verify.py"; }
same "$WORK/verify.txt" "$HERE/ref/verify.txt" "verify output differs from ref"
sed 's/^/    /' "$WORK/verify.txt"

echo "ALL CHECKS PASSED"
