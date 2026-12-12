Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus mit Verbindungsterm über ℚ für ⟨3,2,16⟩

**gerechnet (Programm)** — Das [Zertifikat mit 79 Produkten](3x2x16-r79-q.json) erfüllt über ℚ alle 9 216 Brent-Gleichungen. Für jedes der 192 Matrixeinheitenpaare stimmen alle 48 Ausgabeeinträge. Es gilt r − 5m = −1. Die Koeffizienten haben die Nenner 1, 2, 4 und 8.

## Konstruktion · gerechnet (Programm)

Die Einbettung aus [Pappus-Verfahren über weiteren Körpern](codex-pappus-koerper.md) mit t = v = 2 genügte im ersten Lauf. Ich verwendete zwei Kopien mit getrennten rechten Koordinaten 1–8 und 9–16. Der **17. Term** verbindet beide Kopien. In einbasierter Zählung hat er

$$u=[e_3\ e_2],\qquad v=\begin{bmatrix}-e_{14}^{\mathsf T}\\ e_2^{\mathsf T}\end{bmatrix}.$$

Die Spalten von u heißen g, h und die Zeilen von v heißen ρ, σₜ. Die ersten beiden Ecken g ⊗ σₜ und h ⊗ ρ liegen in den bisherigen Farbräumen P₁ und P₂. Die dritte Ecke (g+h) ⊗ (ρ−σₜ) und q = g ⊗ ρ bringen je eine zusätzliche Dimension. Unter den ersten 17 Produkten verwendet nur der Verbindungsterm beide Koordinatenblöcke in v.

| Schritt | ℓ | m | dim Q | dim P₁, P₂, P₃ | dim W | dim(W + Q) | ε | σ |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| Gekürzter Pappus-Kern | 8 | 8 | 8 | 5, 5, 5 | 15 | 23 | 1 | 1 |
| Beide Kopien | 16 | 16 | 16 | 10, 10, 10 | 30 | 46 | 2 | 2 |
| Mit Verbindungsterm | 17 | 16 | 17 | 10, 10, 11 | 31 | 48 | 2 | 0 |

Für die Reproduktion stehen die Geraden in lexikographischer Reihenfolge 00 bis 21 ohne 22. Die Punktvertreter sind im ersten von null verschiedenen Eintrag auf 1 normiert. Pro Gerade bleibt g der Vertreter von Aᵢ und h wird so skaliert, dass g+h den Punkt Cᵢ₊ⱼ vertritt. Die formalen rechten Koordinaten stehen paarweise in der Reihenfolge σₜ, −ρₜ. Die Summen je farbigem Punkt für σₜ, −ρₜ und ρₜ−σₜ liefern die Relationsmatrix. Die acht Spalten ihrer Nullraumbasis in der Reihenfolge der freien Variablen liefern die Zeilenkoordinaten.

Für die Ergänzung wählt der Generator zuerst die 17 q und dann je Farbe in Termreihenfolge die jeweils unabhängigen Ecken. Die 48 Basisvektoren stehen zeilenweise abgeflacht in den Zeilen einer Matrix. Die Zeilen ihrer inversen Transponierten liefern die dualen Funktionale. Die ersten 17 heißen cₜ und bilden die Ausgabematrizen der Kernprodukte.

Für jede gewählte Ecke x ⊗ y der Farbe i mit Dualvektor d berechnet der Generator a = Σₜ d(Eckeᵢₜ) cₜ. Die beiden Produkte verwenden die Eingabematrizen x pᵀ und z y für die Rang-eins-Zerlegungen p zᵀ der folgenden beiden Matrizen. Die zweite Ausgabematrix ist jeweils d.

| Farbe | Erste Matrix F | Zweite Matrix | Erste Ausgabe |
|---|---|---|---|
| 1 | ((0,−1),(0,1)) | I₂ − F | d + a |
| 2 | ((0,0),(1,1)) | I₂ − F | d − a |
| 3 | ((0,0),(0,1)) | I₂ − F | d + a |

Somit enthält die Datei 17 + 2·31 = 79 Produkte. Der Aufbau mit Python 3.12.14 und SymPy 1.14.0 auf Basis von `29b7f20` dauerte unter einer Sekunde.

## Unveränderte Rohausgabe des Aufbaus

```text
ell m Q P1 P2 P3 W total eps sig
8 8 8 5 5 5 15 23 1 1
16 16 16 10 10 10 30 46 2 2
17 16 17 10 10 11 31 48 2 0
```

## Exakte Nachrechnung der JSON · gerechnet (Programm)

Der folgende Python-Code benötigt nur die Standardbibliothek und die JSON-Datei im Arbeitsverzeichnis. Er liest die Koeffizienten neu ein und wertet die 79 Produkte auf allen Paaren (Eᵢⱼ, Eₖₗ) aus. Eine zweite Rechnung multipliziert jede der drei Matrizen pro Produkt mit 8 und vergleicht den ganzzahligen Tensor mit dem 512-Fachen des Zieltensors. Für beide Rechnungen zusammen galt eine Zeitgrenze von 120 Sekunden.

```python
import hashlib, json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

path = Path('3x2x16-r79-q.json')
raw = path.read_bytes()
data = json.loads(raw)
assert [data[k] for k in ('n', 'k', 'm', 'rank', 'ring')] == [3, 2, 16, 79, 'Q']
assert len(data['products']) == 79
print(path.name, 'sha256', hashlib.sha256(raw).hexdigest())

def matrix(rows, n, m):
    assert len(rows) == n and all(len(row) == m for row in rows)
    a = [[Fraction(x) for x in row] for row in rows]
    assert any(map(any, a))
    return a

def rank(a):
    return 1 + int(any(a[i][k]*a[j][l] != a[i][l]*a[j][k]
                       for i, j in combinations(range(len(a)), 2)
                       for k, l in combinations(range(len(a[0])), 2)))

terms = [(matrix(p['u'], 3, 2), matrix(p['v'], 2, 16), matrix(p['w'], 3, 16))
         for p in data['products']]
types = Counter((rank(u), rank(v)) for u, v, w in terms)
print('types', sorted(types.items()))
print('denominators', sorted({x.denominator for t in terms for a in t for row in a for x in row}))
assert types == {(1, 1): 62, (2, 2): 17}
pairs = errors = failed = 0
for i, j, k, l in product(range(3), range(2), range(2), range(16)):
    factors = [(u[i][j]*v[k][l], w) for u, v, w in terms if u[i][j] and v[k][l]]
    bad = 0
    for s, t in product(range(3), range(16)):
        actual = sum(a*w[s][t] for a, w in factors)
        bad += actual != int(j == k and i == s and l == t)
    pairs += 1
    errors += bad
    failed += bad > 0
print('unit pairs', pairs, 'failed', failed, 'Brent equations', pairs*48, 'errors', errors)
assert pairs == 192 and errors == 0

def scaled(a):
    flat = [8*x for row in a for x in row]
    assert all(x.denominator == 1 for x in flat)
    return list(map(int, flat))

tensor = Counter()
for term in terms:
    u, v, w = map(scaled, term)
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                if y:
                    for k, z in enumerate(w):
                        tensor[i, j, k] += x*y*z
target = {(2*i+j, 16*j+l, 16*i+l): 512
          for i, j, l in product(range(3), range(2), range(16))}
assert {p: x for p, x in tensor.items() if x} == target
print('integer tensor scale 512 nonzero', len(target), 'errors 0')
```

## Unveränderte Rohausgabe der Nachrechnung

```text
3x2x16-r79-q.json sha256 2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93
types [((1, 1), 62), ((2, 2), 17)]
denominators [1, 2, 4, 8]
unit pairs 192 failed 0 Brent equations 9216 errors 0
integer tensor scale 512 nonzero 96 errors 0
```
