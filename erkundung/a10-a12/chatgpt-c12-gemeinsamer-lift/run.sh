#!/usr/bin/env bash
set -euo pipefail
g++ -O3 -std=c++17 projection.cpp -o projection
g++ -O3 -std=c++17 lift.cpp -o lift
./projection
./lift "$@"
