#!/usr/bin/env bash
# Runs Dot's four run.sh scripts unchanged (each writes only to a temp dir) and logs time and exit code.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
base="$(dirname "$here")"
for d in chatgpt-13-3-pi-drei-null-eins-eins-hebung chatgpt-13-3-pi-drei-null-eins-eins chatgpt-13-3-pi-drei-nebentupel chatgpt-13-3-pi-drei-eins-eins-eins; do
  log="$here/lauf-$d.txt"
  start=$(date -u +%s)
  echo "start $(date -u +%FT%TZ)" > "$log"
  ( cd "$base/$d" && PYTHONSAFEPATH=1 timeout 1800 ./run.sh ) >> "$log" 2>&1
  rc=$?
  end=$(date -u +%s)
  echo "exit $rc, wall $((end-start)) s" >> "$log"
done
