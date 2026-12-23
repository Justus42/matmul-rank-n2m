#!/bin/sh
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cp -R "$src/sat" "$src/h6lin" "$src/h6quad" "$src/h7" "$src/h6other" "$tmp/"
(
 cd "$tmp/sat"
 python3 gen.py
 c++ -O3 -std=c++17 enum.cpp -o enum
 ./enum
 c++ -O3 -std=c++17 sat.cpp -o sat
 ./sat
 c++ -O3 -std=c++17 joint.cpp -o joint
 ./joint
 python3 classify.py joint-high.txt
 python3 formal.py
 python3 jformal.py
 python3 canonical.py
 cd "$tmp/h6lin"
 python3 search.py
 c++ -O3 -std=c++17 check.cpp -o check
 ./check
 test ! -s pure-rest.txt
 cd "$tmp/h6quad"
 c++ -O3 -std=c++17 q3.cpp -o q3
 ./q3 > q3.txt
 python3 search3.py
 python3 search4.py
 c++ -O3 -std=c++17 quad.cpp -o quad
 ./quad 3
 ./quad 4
 cat quad3-rest.txt
 test "$(wc -l < quad3-rest.txt | tr -d ' ')" = 12
 test ! -s quad4-rest.txt
 c++ -O3 -std=c++17 lift.cpp -o lift
 ./lift 3
 test ! -s lift-rest.txt
 cd "$tmp/h7"
 python3 rankone2.py
 c++ -O3 -std=c++17 check.cpp -o check
 ./check 7 7 0 0
 for a in 0 4; do
  for b in 0 2; do ./check 3 5 "$a" "$b"; test ! -s "rest-3-5-$a-$b.txt"; done
  ./check 3 7 "$a" 0; test ! -s "rest-3-7-$a-0.txt"
 done
 test "$(wc -l < rest-7-7-0-0.txt | tr -d ' ')" = 108
 c++ -O3 -std=c++17 point.cpp -o point
 ./point
 cd "$tmp/h6other"
 cp "$tmp/h6lin/models.txt" .
 c++ -O3 -std=c++17 check.cpp -o check
 ./check
 c++ -O3 -std=c++17 full-output.cpp -o full-output
 ./full-output
 cp product-rest.txt product-reps.txt
 python3 orbits.py
 c++ -O3 -std=c++17 simcost.cpp -o simcost
 ./simcost
) > "$tmp/out.txt"
if [ "${1-}" = "--make-reference" ]; then
 cp "$tmp/out.txt" "$src/ref.txt"
 echo "Reference written."
else
 diff -u "$src/ref.txt" "$tmp/out.txt"
 echo "Referenzvergleich identisch; (2,2,4): Rest leer; h6-Filter fuer u<=3: Teilregister."
fi
