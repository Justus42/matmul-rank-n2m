#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp)"
trap 'rm -f "$bin"' EXIT
c++ -std=c++17 -O3 pruefer.cpp -o "$bin"
"$bin"
python3 check_example.py

