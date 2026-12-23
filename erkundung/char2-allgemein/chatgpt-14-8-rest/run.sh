#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
cp search.py check.cpp lift.cpp pairlift.cpp triplelift.cpp "$work/"
(
  cd "$work"
  python3 search.py
  for stage in check lift pairlift triplelift; do
    c++ -O3 -std=c++17 "$stage.cpp" -o "$stage"
    echo "=== $stage ==="
    "./$stage"
  done
) > "$work/out.txt"
cat "$work/out.txt"
diff -u ref.txt "$work/out.txt"
echo "Referenzvergleich: OK"
