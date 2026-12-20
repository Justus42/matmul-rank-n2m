#!/bin/sh
set -eu
cd "$(dirname "$0")"
timeout 1700 python3 -I test.py >run.log
cat run.log
