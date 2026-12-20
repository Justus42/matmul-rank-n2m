#!/bin/sh
set -eu
cd "$(dirname "$0")"
timeout 1700 python3 -B enumerate_fano.py > run.log
cat run.log
