#!/bin/sh
# Gegenlesung 14.8 (opus-gegenlesung-14-8-teil): reproduction.
# Default: the three report checkers against their ref.txt, then the own programs,
# whole own output compared with ausgabe.txt.  Optional: "sh run.sh --full" also runs
# global.cpp of the Bl report with --full over all 61 keys (4 parallel parts).
# POSIX sh, Python 3 standard library, C++17.  Run time about 8 minutes, about 15 with --full.
set -eu
cd "$(dirname "$0")"
here=$(pwd)
export PYTHONSAFEPATH=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
echo '=== report checkers (each must end with "Referenzvergleich: OK") ==='
bash ../chatgpt-14-8-bueschel/run.sh | tail -n 1
sh ../chatgpt-14-8-rest/run.sh | tail -n 1
sh ../chatgpt-14-8-bloecke/run.sh | tail -n 1
# register of R/Bl rebuilt with their own programs, for the comparisons below
cp ../chatgpt-14-8-bloecke/search.py ../chatgpt-14-8-bloecke/check.cpp ../chatgpt-14-8-bloecke/reduce.py \
   ../chatgpt-14-8-bloecke/orbits.py ../chatgpt-14-8-bloecke/all.cpp ../chatgpt-14-8-bloecke/global.cpp "$work/"
(
  cd "$work"
  python3 search.py > /dev/null
  c++ -O3 -std=c++17 check.cpp -o check && ./check > /dev/null
  python3 reduce.py > /dev/null
  python3 orbits.py > /dev/null
  c++ -O3 -std=c++17 all.cpp -o all && ./all > /dev/null
)
c++ -O3 -std=c++17 syzygien.cpp -o "$work/syzygien"
(
  echo '=== f4_rang_zwei.py ==='
  python3 -I f4_rang_zwei.py
  echo '=== syzygien.cpp ==='
  "$work/syzygien"
  echo '=== modelle.py ==='
  python3 -I modelle.py "$work"
  echo '=== bahnen.py ==='
  python3 -I bahnen.py "$work"
) > "$work/out.txt"
cat "$work/out.txt"
diff -u ausgabe.txt "$work/out.txt"
echo 'own output equal to ausgabe.txt: OK'
if [ "${1:-}" = "--full" ]; then
  echo '=== global.cpp --full over all 61 keys (4 parts) ==='
  c++ -O3 -std=c++17 "$work/global.cpp" -o "$work/global"
  for i in 0 1 2 3; do
    mkdir "$work/full$i"
    awk -v k=$i 'NR%4==k' "$work/product-reps.txt" > "$work/full$i/product-reps.txt"
  done
  for i in 0 1 2 3; do (cd "$work/full$i" && ../global --full > out.txt) & done
  wait
  for i in 0 1 2 3; do head -n 1 "$work/full$i/out.txt"; test ! -s "$work/full$i/global-rest.txt"; done
  echo 'global --full: no key survives'
fi
