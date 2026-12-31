#!/bin/sh
# opus-f2-14-8-b-gleich-j: modes 32 (u=3, b=j(U)=1) and 42 (u=4, b=j(U)=2)
# in the register of chatgpt-f2-14-8-luecke (adapted copies, deviations in the report).
# POSIX sh, at most two concurrent single-threaded jobs.
# MAKEREF=1 writes the reference files instead of comparing (only for producing ref/).
set -eu
cd "$(dirname "$0")"
ROOT=$(pwd)
if [ "${MAKEREF:-0}" != 1 ]; then sha256sum -c SHA256SUMS >/dev/null; fi
export PYTHONSAFEPATH=1
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
CXX=${CXX:-c++}
mkdir "$TMP/bin"
"$CXX" -O3 -std=c++17 -I"$ROOT" "$ROOT/full.cpp" -o "$TMP/bin/full"
"$CXX" -O3 -std=c++17 -I"$ROOT" "$ROOT/key.cpp" -o "$TMP/bin/key"
DOTREF="$ROOT/../chatgpt-f2-14-8-luecke/ref"
# digest FILE: all non-PASS lines literally, then number and sha256 of the PASS lines
digest() {
 { grep -v '^PASS' "$1" || true; } > "$1.dig"
 printf 'PASS-Zeilen %s sha256 %s\n' "$(grep -c '^PASS' "$1" || true)" "$(grep '^PASS' "$1" | sha256sum | cut -d' ' -f1)" >> "$1.dig"
}
# cmpref OUT NAME [big]: compare with ref/NAME.txt (big outputs via digest); alt-* against Dot's references
cmpref() {
 F=$1
 if [ "${3:-}" = big ]; then digest "$1"; F=$1.dig; fi
 case $2 in
  alt-*) cmp "$1" "$DOTREF/${2#alt-}.txt"; printf '%s: identisch mit Dots Referenz\n' "$2";;
  *) if [ "${MAKEREF:-0}" = 1 ]; then mkdir -p "$ROOT/ref"; cp "$F" "$ROOT/ref/$2.txt"; printf '%s: geschrieben\n' "$2"
     else cmp "$F" "$ROOT/ref/$2.txt"; printf '%s: identisch\n' "$2"; fi;;
 esac
}
# pipeline DIR PREFIX MODES...: card generator, full lift on two jobs, refine, key search
pipeline() {
 D=$1; X=$2; shift 2
 mkdir "$TMP/$D"
 cp "$ROOT"/*.py "$TMP/$D"/
 cd "$TMP/$D"
 export PYTHONPATH="$TMP/$D"
 python3 fullgen.py "$@" > fullgen.out
 cmpref fullgen.out "${X}fullgen"
 "$TMP/bin/full" 2 0 > full0.out 2> full0.log & P=$!
 "$TMP/bin/full" 2 1 > full1.out 2> full1.log & Q=$!
 wait "$P"
 wait "$Q"
 cmpref full0.out "${X}full0" big
 cmpref full1.out "${X}full1" big
 python3 refine.py > refine.out
 cmpref refine.out "${X}refine"
 "$TMP/bin/key" > key.out
 cmpref key.out "${X}key" big
 cd "$ROOT"
}
# 1. regression: Dot's modes 31/40/41 with the adapted programs reproduce Dot's references
pipeline alt alt- 31 40 41
# 2. the new modes
pipeline neu "" 32 42
cd "$TMP/neu"
# 3. counter-check with a deliberately false condition: b <= j(U)-1 in modes 32/42
"$TMP/bin/key" strict-b > key-strict-b.out
cmpref key-strict-b.out key-strict-b
if grep -q '^PASS' key-strict-b.out; then echo 'strict-b: unerwarteter Treffer' >&2; exit 1; fi
# 4. independent literal lift of the first surviving key space of each new mode
python3 witness.py > witness.out
cmpref witness.out witness
N32=$(awk '$1=="SUMMARY"&&$3==32{s+=$5}END{print s+0}' key.out)
N42=$(awk '$1=="SUMMARY"&&$3==42{s+=$5}END{print s+0}' key.out)
printf 'Referenzvergleich identisch; Register-Ueberlebende: Modus 32 %s, Modus 42 %s (kein Ausschluss durch das LUE-Register).\n' "$N32" "$N42"
