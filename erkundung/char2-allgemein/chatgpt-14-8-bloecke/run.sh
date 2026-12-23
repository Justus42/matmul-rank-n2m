#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
cp search.py check.cpp count.py reduce.py orbits.py blocks.cpp all.cpp global.cpp "$work/"
(
 cd "$work"
 python3 search.py
 echo '=== check ==='
 c++ -O3 -std=c++17 check.cpp -o check
 ./check
 test "$(wc -l < product-rest.txt | tr -d ' ')" = 2477
 echo '=== independent rank check ==='
 python3 count.py
 echo '=== reduce ==='
 python3 reduce.py
 echo '=== orbits ==='
 python3 orbits.py
 echo '=== blocks ==='
 c++ -O3 -std=c++17 blocks.cpp -o blocks
 ./blocks
 echo '=== simultaneous local ==='
 c++ -O3 -std=c++17 all.cpp -o all
 ./all
 test "$(wc -l < all-rest.txt | tr -d ' ')" = 48
 echo '=== exact global ==='
 c++ -O3 -std=c++17 global.cpp -o global
 ./global
 test ! -s global-rest.txt
 echo '=== ablated global shift (control) ==='
 ./global --control
 test "$(wc -l < global-control-rest.txt | tr -d ' ')" = 1
) > "$work/out.txt"
cat "$work/out.txt"
diff -u ref.txt "$work/out.txt"
echo 'Referenzvergleich: OK'
