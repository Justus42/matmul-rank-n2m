#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for name in search lift; do
    g++ -std=c++17 -O3 -Wall -Wextra "$name.cpp" -o "$work/$name"
    timeout 800 "$work/$name" | tee "$name.txt"
done
