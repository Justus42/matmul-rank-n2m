#!/bin/sh
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
cp -R "$HERE/linear" "$HERE/quad" "$TMP/"
export PYTHONSAFEPATH=1
export PYTHONHASHSEED=0
(
 cd "$TMP/linear"
 python3 search.py
 g++ -O3 -std=c++17 check.cpp -o check
 ./check
 g++ -O3 -std=c++17 full-output.cpp -o full-output
 ./full-output
 awk '{print $1,$2,$3,$4}' full-output-rest.txt > product-reps.txt
 python3 orbits.py
 g++ -O3 -std=c++17 simcost.cpp -o simcost
 ./simcost
 test ! -s simcost-rest.txt
 cd "$TMP/quad"
 g++ -O3 -std=c++17 q3.cpp -o q3
 ./q3 > q3.txt 2>q3.log
 cat q3.log
 python3 search3.py
 python3 search4.py
 g++ -O3 -std=c++17 quad.cpp -o quad
 ./quad 3
 ./quad 4
 test ! -s quad3-rest.txt
 test ! -s quad4-rest.txt
 g++ -O3 -std=c++17 independent.cpp -o independent
 ./independent 3
 ./independent 4
) > "$TMP/result.txt"
if [ "${1-}" = "--make-reference" ]; then
 cp "$TMP/result.txt" "$HERE/ref.txt"
else
 diff -u "$HERE/ref.txt" "$TMP/result.txt"
 echo "Referenzvergleich identisch, beide Restlisten leer."
fi
