#!/bin/sh
set -eu
cd "$(dirname "$0")"
log=$(mktemp ./run.log.XXXXXX)
trap 'rm -f "$log"' EXIT
timeout 1700 python3 -I -B check.py >"$log"
mv "$log" run.log
cat run.log
