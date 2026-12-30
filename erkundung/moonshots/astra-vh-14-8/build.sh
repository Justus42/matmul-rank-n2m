#!/bin/sh
set -eu
src=../../char2-allgemein/opus-14-8-d2
dir=$1
cp "$src/h6sim.cpp" "$dir/"
awk '/if \(la.rk < need\) return/ {print; print "#include \"prune.inc\""; next} /if \(l.rk >= need\)/ {print "#include \"tight.inc\""; seen++} {print} END {if (seen != 1) exit 1}' "$src/search.hpp" > "$dir/search.hpp"
"${CXX:-c++}" -std=c++17 -O3 -I. -I"$src" "$dir/h6sim.cpp" -o "$dir/test"
