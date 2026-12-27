#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 1 2 15
python3 -I certificate.py > "$tmp/cert.txt"
diff -u ref/cert.txt "$tmp/cert.txt"
python3 -I -c 'import json,sys;sys.path.insert(0,".");from certificate import R,T; f=json.load(open("factors.json"));assert f["central_types"]==T and f["factors"]==json.loads(json.dumps(R))'
c++ -O3 -std=c++17 deficient.cpp -o "$tmp/deficient"
{
 "$tmp/deficient" 3 1 1 1 1
 "$tmp/deficient" 4 2 1 1 1
 "$tmp/deficient" 4 3 1 1 1
 "$tmp/deficient" 4 2 2 1 1
 "$tmp/deficient" 4 2 1 1 2
 "$tmp/deficient" 5 4 1 1 1
 "$tmp/deficient" 5 3 2 1 1
 "$tmp/deficient" 5 3 1 1 2
 "$tmp/deficient" 5 2 2 2 1
} > "$tmp/search.txt"
diff -u ref/search.txt "$tmp/search.txt"
cat "$tmp/cert.txt" "$tmp/search.txt"
if [ "${1:-}" != --quick ]; then
 "$tmp/deficient" 6 2 2 2 2 > "$tmp/eight.txt"
 diff -u ref/eight.txt "$tmp/eight.txt"
 cat "$tmp/eight.txt"
fi
echo 'Referenzvergleich: OK'
