#!/bin/sh
set -eu
cd "$(dirname "$0")"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
py() {
 python3 -I -B -c 'import os,runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,os.path.dirname(os.path.abspath(p))); sys.argv[0]=p; runpy.run_path(p,run_name="__main__")' "$@"
}
testcase() {
 name=$1
 shift
 py "$@" > "$TMP/$name.txt"
 cmp "$TMP/$name.txt" "ref/$name.txt"
 printf '%s: identisch\n' "$name"
}
testcase absolute absolut.py
testcase universal small_tests.py universal
testcase core2 small_tests.py core2
testcase plane small_tests.py plane
testcase pure small_tests.py pure
testcase pure-independent pure_ref.py
testcase external-independent allslots.py
testcase models normal.py
testcase probes probes.py
"${CXX:-g++}" -std=c++17 -O3 m15code.cpp -o "$TMP/m15code"
"$TMP/m15code" > "$TMP/m15code.txt"
cmp "$TMP/m15code.txt" ref/m15code.txt
printf 'm15code: identisch\n'
testcase m15lift m15lift.py "$TMP/m15code.txt"
printf 'Alle 11 Referenzvergleiche identisch.\n'
