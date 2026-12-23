#!/bin/sh
# Reproduction for opus-m15-f2-lage.  Python 3 standard library only.
# About forty seconds (zwoelfer.py takes about thirty).  The outputs are
# compared with the reference outputs ref/*.txt; the return code is 0 only if
# every program succeeds and every output agrees.
# Optional: "sh run.sh --mark15" also reruns mark15.py of
# opus56-moonshot-m14-m15 in a temporary directory (about five minutes with
# four processes) and compares the survivor files with the ones in the repo.
set -eu
cd "$(dirname "$0")"
for p in profile15 bilanz15 rest15 zwoelfer; do
  python3 "$p.py" > "$p.out"
  cmp "$p.out" "ref/$p.txt"
  echo "$p: output agrees with ref/$p.txt"
done
if [ "${1:-}" = "--mark15" ]; then
  src=$(cd ../opus56-moonshot-m14-m15 && pwd)
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  cp "$src/mark15.py" "$tmp/"
  (cd "$tmp" && for i in 0 1 2 3; do python3 mark15.py m15 "$i" > "m15-case$i.out" & done; wait)
  for i in 0 1 2 3; do
    cmp "$tmp/survivors-$i.json" "$src/survivors-$i.json"
    echo "mark15 case $i: survivors-$i.json agrees"
  done
fi
