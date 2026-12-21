#!/usr/bin/env bash
set -euo pipefail
g++ -O3 -std=c++17 trio.cpp -o trio
g++ -O3 -std=c++17 zwei.cpp -o zwei
g++ -O3 -std=c++17 tl_fast.cpp -o tl_fast
./trio
./zwei
python3 grad2.py
./tl_fast "$@"
