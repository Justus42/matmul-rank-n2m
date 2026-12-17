#!/bin/bash
set -eu
for file in "$@"; do
    case "$file" in
        *_q.json) p= ;;
        *_gf*.json) p=${file##*_gf}; p=${p%.json} ;;
        *) exit 2 ;;
    esac
    python "$(dirname "$0")/verify.py" "$file" $p
    python "$PYTHONPATH/check_json.py" "$file" $p
done
