#!/bin/sh
set -eu
cd "$(dirname "$0")"
timeout 1700s python3 -B test.py >run.log
cat run.log
