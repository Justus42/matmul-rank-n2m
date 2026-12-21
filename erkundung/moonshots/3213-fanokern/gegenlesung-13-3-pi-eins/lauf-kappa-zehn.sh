#!/usr/bin/env bash
# Runs chatgpt-13-3-kappa-zehn/run.sh unchanged on disjoint orbit ranges.
# Usage: lauf-kappa-zehn.sh LOGDIR < ranges   (one "FIRST LAST" pair per line)
# Up to four ranges run side by side; each range is one call of run.sh with
# JOBS=1. A range passes only if run.sh exits with 0 (all diffs empty).
set -u
d="$(cd "$(dirname "$0")/../chatgpt-13-3-kappa-zehn" && pwd)"
log="${1:?log directory}"
mkdir -p "$log"
one() {
  local a=$1 b=$2 start
  start=$(date +%s)
  FIRST=$a LAST=$b JOBS=1 bash "$d/run.sh" > "$log/chunk-$a-$b.log" 2>&1
  echo "EXIT $? SECONDS $(( $(date +%s) - start ))" >> "$log/chunk-$a-$b.log"
}
export -f one; export d log
timeout 1780 xargs -P4 -L1 bash -c 'one "$0" "$1"'
