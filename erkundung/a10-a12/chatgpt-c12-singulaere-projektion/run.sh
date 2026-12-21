#!/bin/sh
set -eu
cd "$(dirname "$0")"
g++ -std=c++17 -O3 search.cpp -o /tmp/c12-proj3
/tmp/c12-proj3 > search.txt
g++ -std=c++17 -O3 search4orb.cpp -o /tmp/c12-proj4
/tmp/c12-proj4 full > search4.txt
tail -n 2 search.txt
tail -n 2 search4.txt
python3 beweglich-exakt.py > beweglich-ausgabe.txt
