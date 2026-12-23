#!/bin/sh
set -eu
BASE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 HUP INT TERM
cp -R "$BASE/linear" "$BASE/quad" "$TMP/"
export PYTHONSAFEPATH=1
cd "$TMP"
{
 cd linear
 python3 search.py
 g++ -std=c++17 -O3 check.cpp -o check
 ./check
 g++ -std=c++17 -O3 joint2.cpp -o joint2
 ./joint2
 awk '{print $1,$2,$3,$4}' joint2-rest.txt > one.txt
 echo 'Register für die gemeinsame Punktwahl:'
 cat joint2-rest.txt
 g++ -std=c++17 -O3 simul.cpp -o simul
 ./simul
 test ! -s one-rest.txt
 cd ../quad
 g++ -std=c++17 -O3 q3.cpp -o q3
 ./q3 > q3.txt 2> q3.log
 cat q3.log
 python3 search3.py
 python3 search4.py
 g++ -std=c++17 -O3 quad.cpp -o quad
 ./quad 3
 ./quad 4
 g++ -std=c++17 -O3 independent.cpp -o independent
 ./independent 3
 ./independent 4
 test ! -s quad3-rest.txt
 test ! -s quad4-rest.txt
} > "$TMP/actual.txt"
if [ "${1-}" = "--make-reference" ]; then
 cat "$TMP/actual.txt"
else
 diff -u "$BASE/ref.txt" "$TMP/actual.txt"
 cat "$TMP/actual.txt"
 echo "Referenzvergleich: identisch"
fi
