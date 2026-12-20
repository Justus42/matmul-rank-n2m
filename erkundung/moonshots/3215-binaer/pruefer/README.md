# Reproduktion: 79er auf m = 15 über F₂

Linux, Python 3.10+; für Dimension 4/5 NumPy und SciPy; für den optionalen Flip-Lauf ein C++17-Compiler. Alle Skripte im Verzeichnis dieses ZIPs ausführen:

```sh
python3 cut.py s0.json s1.json s2.json s3.json s4.json s5.json
python3 rawcheck.py
python3 pencil.py
python3 all3.py
python3 all4.py
python3 pilot5.py
OPENBLAS_NUM_THREADS=1 python3 pilot5counts.py
python3 local.py
python3 starts.py
g++ -O3 -std=c++17 walk.cpp -o walk
./walk 3000000
```

Der 3D- und 4D-Hauptlauf prüft alle 150 besten Schnittpaare (mit Dateivielfachheit). Dimension 4 benutzt in `all4.py` / `exact4.py` nur ganzzahlige Propagation und Verzweigung, keinen Aufruf eines MILP-Solvers. Der Pilot in Dimension 5 benutzt SciPy-MILP, prüft die positiven ganzzahligen Zeugen danach exakt und ist kein unabhängiger Nachweis für dessen negative Meldungen. In `*.5sol` steht pro Fenster jeweils ein Belegungsvektor, nicht die Liste aller Vektoren. Die Positionsreihenfolge ist die Reihenfolge der 31 Masken im gespeicherten Fenster.

Die `*.best` enthalten [u,v,w] in F₂-Bitkodierung, Zeile für Zeile, niedrigstes Bit zuerst. Je Term sind es 6, 30, 45 Bits bei m=15. Prüfen:

```sh
python3 - <<'PY'
import glob,json
from cut import verify
for fn in sorted(glob.glob('*.best')):
    p=json.load(open(fn))
    assert len(p)==75
    verify(p,15)
    print(fn, 'Brent OK')
PY
```

## Eingabequellen

Alle sechs Eingaben sind umkodierte Termlisten aus [Commit 38f765f](https://github.com/Justus42/matmul-rank-n2m/tree/38f765ffecca39a05fc4ea747ae65f2f47fd1783); s3–s5 wurden aus Bitstrings in dieselben Matrixlisten wie s0–s2 konvertiert.

| Datei | Pfad |
|---|---|
| s0.json | erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json |
| s1.json | erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json |
| s2.json | erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2-codex.json |
| s3.json | erkundung/a10-a12/opus-flip-bewertung/treffer/c-m16/s3k4b4-s3-r79.txt |
| s4.json | erkundung/a10-a12/opus-flip-bewertung/treffer/c-m16/zufall-s2-r79.txt |
| s5.json | erkundung/a10-a12/opus-flip-bewertung/treffer/c-m16/zufall-s7-r79.txt |
