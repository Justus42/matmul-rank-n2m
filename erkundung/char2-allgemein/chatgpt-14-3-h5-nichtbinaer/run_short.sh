#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
mkdir -p work
python3 -B src/check.py 1 > work/check1.out
cmp work/check1.out ref/check1.out
python3 -B src/theta3_short.py > work/theta3-short.out
cmp work/theta3-short.out ref/theta3-short.out
cat work/theta3-short.out
echo 'short theta=3 reference comparison OK'
