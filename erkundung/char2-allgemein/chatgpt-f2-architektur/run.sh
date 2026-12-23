#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
mkdir -p out
python3 architecture.py >out/architecture.txt
python3 partial_image.py >out/partial_image.txt
g++ -O3 -std=c++17 m19-image.cpp -o out/m19-image
out/m19-image >out/m19-image.txt
diff -u architecture.out out/architecture.txt
diff -u partial_image.out out/partial_image.txt
diff -u m19-image.out out/m19-image.txt
echo 'All reference outputs match.'
