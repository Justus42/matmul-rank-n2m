#!/bin/sh
set -eu
cd "$(dirname "$0")"
for f in y_structure inner_degree outdegree local_modes singer_universal glue3; do
  printf '\n-- %s --\n' "$f"
  python3 -c 'import runpy,sys;sys.path.insert(0,".");runpy.run_path(sys.argv[1]+".py",run_name="__main__")' "$f"
done
