#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
g++ -O3 -std=c++17 image.cpp -o out/image
out/image >out/image.txt
PYTHONSAFEPATH=1 python3 profiles.py >out/profiles.txt
diff -u image.out out/image.txt
diff -u profiles.out out/profiles.txt
echo "All reference outputs match."
