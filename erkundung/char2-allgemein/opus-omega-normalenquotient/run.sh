#!/bin/sh
# Reproduction for opus-omega-normalenquotient.  POSIX sh, Python 3 standard library.
# Every program output is compared byte by byte with ref/.  Exit code 0 iff all agree.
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
# positive control: two Y references reproduce N6 of the normal report
testcase yy-none yy_check.py none
testcase yy-core2 yy_check.py 2
# main test: Y + Omega reference, tuple (1,1,1), pi'=2
testcase omega-none omega111.py 5 none
testcase omega-core0 omega111.py 6 0
testcase omega-absolute absolute.py
testcase omega-plane plane.py
# independent brute-force witnesses at D_N = 6
testcase omega-witness witness.py
# deliberately falsified variants
testcase falsify-free falsify.py free
testcase falsify-noblock falsify.py noblock
testcase falsify-yfix falsify.py yfix
printf 'Alle 10 Referenzvergleiche identisch.\n'
