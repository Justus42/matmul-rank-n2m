#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 - <<'PY'
import json
terms=json.load(open('input.json'))['terms']
with open('factors.txt','w') as f,open('output.txt','w') as o:
 for a,b,c in terms:
  print(''.join(map(str,a)), ''.join(map(str,b)),file=f)
  print(''.join(map(str,c)),file=o)
PY
CXX=${CXX:-g++}
"$CXX" -O3 -std=c++20 circuit.cpp -o circuit
"$CXX" -O3 -std=c++20 graph.cpp -o graph
./circuit output.txt four.txt five.txt > six.txt
./graph factors.txt > graph.txt
node verify.js
