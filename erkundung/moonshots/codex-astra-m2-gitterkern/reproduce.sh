#!/usr/bin/env bash
set -eu
source env.sh
scratch=$(mktemp -d)
python build.py > "$scratch/search.cpp"
g++ -std=c++17 -O3 -march=native "$scratch/search.cpp" -o "$scratch/search"
run_search() {
    "$scratch/search" "${@:1:5}" > "$scratch/$1.$6"
    if [[ $1.$6 == 38.seq ]]; then
        test ! -s "$scratch/$1.$6"
    else
        cmp "$1.$6" "$scratch/$1.$6"
    fi
}
for mode in dual seq; do
    for n in 13 20 33 38; do
        run_search "$n" 17 300000 1 "$mode" "$mode"
    done
done
for n in 33 38; do
    for k in 2 3; do
        run_search "$n" 71 600000 "$k" dual "d$k"
    done
done
for n in 43 48; do
    run_search "$n" 29 500000 1 dual dual
done
cp *.json "$scratch/"
python measure.py *.dual 13.seq 20.seq 33.seq *.d? > "$scratch/ranks.txt"
cmp ranks.txt "$scratch/ranks.txt"
for path in *.json; do cmp "$path" "$scratch/$path"; done
python check.py *.json
