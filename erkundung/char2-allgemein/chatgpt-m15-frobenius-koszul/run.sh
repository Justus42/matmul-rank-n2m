#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 profilecheck.py
python3 make.py >/dev/null
python3 omegainput.py >/dev/null
g++ -O3 -std=c++17 exact.cpp -o exact
for x in 0.2 2.11 2.4 2.8; do
  ./exact "$x.omega" 1000000 2001 > "$x.log"
  grep 'complete 1' "$x.log"
  cp "$x.omega.sol" "$x.txt.sol"
done
python3 realize.py 2.11 2.4 2.8
python3 checkcuts.py
python3 - <<'PY'
import json
from pathlib import Path
assert not Path('0.2.txt.sol').read_text().strip()
for name,n in [('2.11',544),('2.4',544),('2.8',30)]:
 out=json.loads(Path(name+'.real').read_text())
 assert len(out)==n and all(row[0] in ('dim','span','linear-only') for row in out)
 left={i for i,row in enumerate(out) if row[0]=='linear-only'}
 supplied={i for i,*_ in json.loads(Path(name+'.verified').read_text())} if left else set()
 assert supplied==left
print('Vier Fenster ausgeschlossen.')
PY
