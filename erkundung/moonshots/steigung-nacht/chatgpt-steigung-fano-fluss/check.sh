#!/bin/sh
set -eu
cd "$(dirname "$0")"
for f in canonical flow flow_actual scalarflow synthetic; do
  printf '\n-- %s --\n' "$f"
  python3 -c 'import runpy,sys;sys.path.insert(0,".");runpy.run_path(sys.argv[1]+".py",run_name="__main__")' "$f"
done
