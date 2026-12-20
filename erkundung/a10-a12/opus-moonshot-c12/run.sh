#!/bin/sh
# Python 3.10+, standard library only. One block, measured about 85 s (limit 1700 s).
set -eu
cd "$(dirname "$0")"
timeout 1700 python3 -I lokal.py > lokal.log
cat lokal.log
