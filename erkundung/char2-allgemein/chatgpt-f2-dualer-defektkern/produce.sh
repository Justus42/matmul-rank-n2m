#!/bin/sh
set -eu
unset PYTHONSAFEPATH PYTHONPATH
cd "$(dirname "$0")"
: "${1:?output directory}"
out=$1
mkdir -p "$out"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
# Copies only, no repo or network access.
cp ./*.py ./*.cpp ./*.json "$work/"
cp -r data "$work/"
cd "$work"
python3 -B catalogue.py > "$out/catalogue.txt"
python3 -B price.py > "$out/price.txt"
python3 -B shapes.py > "$out/shapes.txt"
python3 -B prepare.py > input.txt 2> "$out/prepare.txt"
g++ -std=c++17 -O3 lift.cpp -o lift
./lift < input.txt > lift.txt
cp lift.txt "$out/lift.txt"
python3 -B verify.py > "$out/verify.txt"
python3 -B joint_core.py > "$out/jointcore.txt"
python3 -B pointjoin.py > "$out/pointjoin.txt"
