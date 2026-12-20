#!/bin/sh
set -eu
cd "$(dirname "$0")"
timeout 1700s python3 -I -B check.py >run.log
cat run.log
