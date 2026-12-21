#!/bin/sh
set -eu
cd "$(dirname "$0")"
g++ -O3 -std=c++17 capuniv.cpp -o capuniv
./capuniv > cap.neu
cmp capuniv-final.out cap.neu
python3 mark14.py > mark14.neu
cmp mark14.out mark14.neu
cat cap.neu mark14.neu
