#!/bin/sh
# Counter-checks for opus-gegenlesung-c12-nr1.md. Needs g++ (C++17) and Python 3.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT HUP INT TERM
cd "$w"
python3 "$here/dump.py" "$here/../chatgpt-c12-nr1-drei-rahmen/pruefer.cpp" line.cpp line
python3 "$here/dump.py" "$here/../chatgpt-c12-nr1-rest/projection.cpp" hits.cpp hits
g++ -std=c++17 -O3 line.cpp -o line && ./line > line.txt
g++ -std=c++17 -O3 hits.cpp -o hits && ./hits > hits.txt
grep '^FOUR ' hits.txt > four.txt
g++ -std=c++17 -O2 -I"$here" "$here/budget.cpp" -o budget
./budget four.txt > budget.out
python3 "$here/dreier.py" line.txt > dreier.out
python3 "$here/gradfilter.py" > gradfilter.out
python3 "$here/geraden.py" hits.txt > geraden.out
for o in budget dreier gradfilter geraden; do diff -u "$here/$o.out" "$o.out"; done
echo "Alle vier Gegenpruefer stimmen mit den abgelegten Ausgaben."
