#!/bin/sh
# Re-runs every computation of opus-c12-j1-lauf. Needs g++ (C++17). About one minute in total.
set -eu
cd "$(dirname "$0")"
T=${TMPDIR:-/tmp}
DOT=../chatgpt-c12-singulaere-projektion
diff -u "$DOT/search4orb.cpp" search4orb-j1.cpp > search4orb-j1.diff || true
diff -u search4orb-j1.cpp search4orb-j1-nur18-19.cpp > nur18-19.diff || true
diff -u search4orb-j1-nur18-19.cpp search4orb-j1-klasse.cpp > klasse.diff || true
g++ -std=c++17 -O3 "$DOT/search4orb.cpp" -o "$T/j1-dot"
g++ -std=c++17 -O3 search4orb-j1.cpp -o "$T/j1-neu"
g++ -std=c++17 -O3 search4orb-j1-nur18-19.cpp -o "$T/j1-zusatz"
# Dot's run, unchanged, for comparison with ../chatgpt-c12-singulaere-projektion/search4.txt
"$T/j1-dot" full > ausgabe-dot-wiederholt.txt 2>/dev/null
cmp ausgabe-dot-wiederholt.txt "$DOT/search4.txt" && echo "Dot reproduced"
# count mode (orbit list only) and full run with bound 18
"$T/j1-neu" > ausgabe-j1-zaehlmodus.txt 2>/dev/null
"$T/j1-neu" full > ausgabe-j1-voll.txt 2> ausgabe-j1-voll.err
# only the additional orbits (sum 18 or 19)
"$T/j1-zusatz" full > ausgabe-j1-zusatz.txt 2> ausgabe-j1-zusatz.err
# breakdown by (h, sum)
for c in "3 19" "4 18" "4 19" "5 18"; do
  set -- $c
  g++ -std=c++17 -O3 -DHH=$1 -DSUMME=$2 search4orb-j1-klasse.cpp -o "$T/j1-k$1$2"
  "$T/j1-k$1$2" full > ausgabe-klasse-h$1-sum$2.txt 2>/dev/null
done
tail -n 2 ausgabe-j1-voll.txt ausgabe-j1-zusatz.txt ausgabe-klasse-*.txt
