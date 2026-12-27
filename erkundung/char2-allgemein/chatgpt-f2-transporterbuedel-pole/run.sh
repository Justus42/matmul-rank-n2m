#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
sh run-main.sh
sh run-exceptional.sh
sh run-audits.sh
printf 'all three reference comparisons match\n'
