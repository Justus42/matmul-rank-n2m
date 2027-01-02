#!/bin/sh
set -eu
cd "$(dirname "$0")"
for f in line_tables colour_rigidity hilbert_transpose local_transporter; do
    printf '\n-- %s --\n' "$f"
    python3 -c 'import runpy,sys; sys.path.insert(0,"."); runpy.run_path(sys.argv[1]+".py",run_name="__main__")' "$f"
done
