#!/bin/sh
set -eu
cd "$(dirname "$0")"
for f in gale_tail gale_formula moving_pencil10 twist twist_rebuild; do
  printf '\n-- %s --\n' "$f"
  python3 -c 'import runpy,sys;sys.path.insert(0,".");runpy.run_path(sys.argv[1]+".py",run_name="__main__")' "$f"
done
