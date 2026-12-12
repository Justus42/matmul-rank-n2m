Außerhalb der Stufen, ungeprüft, kein Status.

# M1 · Kopplung des Fano-Kerns über F₂

**gerechnet (Programm)** — Fables vorgeschlagene Identifikation liefert für ⟨3,2,17⟩ ein [Verfahren mit 84 Produkten](3x2x17-r84-gf2.json) über F₂. Alle 204 Matrixeinheitenpaare stimmen nach dem Einlesen der JSON. Unter den 10 404 Brent-Gleichungen gibt es keine Abweichung. Eine zweite Rechnung summiert die Tensorprodukte über den ganzen Zahlen. Genau die 102 geforderten Koeffizienten sind ungerade.

## Messung

| Kern | ℓ | m | dim P₁ | dim P₂ | dim P₃ | dim Q | dim W | dim(W + Q) | ε | σ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Eine Kopie | 9 | 9 | 6 | 6 | 5 | 9 | 17 | 26 | 1 | 1 |
| Nach Identifikation | 18 | 17 | 12 | 11 | 10 | 18 | 33 | 51 | 2 | 0 |

Alle in M1 vorhergesagten Werte stimmen. Die Blockkontrolle vor jeder Messung löst für die dualen Matrizen Cₜ das System Bᵤ Cₜ Aᵤ = δᵤₜ I₂ und setzt die Lösung wieder ein. Sie erfasst 81 bzw. 324 Blöcke. Der Rang von W + Q erreicht jeweils die Summe der vier Einzelränge. Die Auswertung verwendet ε = ℓ + m − dim W und σ = 3m − ℓ − dim W.

## Bau

Quelle sind §4 und §6 von [Fables Pappus-Mechanismus](https://github.com/Justus42/matmul-rank-n2m/blob/4aef9d40390aa0388b4f752a1b4864d1f8b5c3fd/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md). Die Datei lag auf dem Zweig `fable-pappus-mechanismus` und fehlte auf der Abgabebasis `main` bei `ae3f452`.

Die neun Terme stehen in lexikographischer Reihenfolge (i,j) von (0,0) bis (2,2). Die Spalten von A sind g = aᵢ und h = bⱼ mit a = (100, 010, 110) und b = (101, 011, 111). Rechts stehen die formalen Zeilen ρ, σ je Term. Der Generator setzt an jedem farbigen Punkt die Summe der dortigen Eckzeilen null. Die Zuordnung lautet (1,g) ↦ σ, (2,h) ↦ ρ und (3,g+h) ↦ ρ+σ. Die zehn Summen haben zusammen Rang neun.

Im direkten Zeilenraum zweier Kopien setzt der Generator die Summe von ρ₍₀,₀₎ der ersten und ρ₍₁,₀₎ der zweiten Kopie gleich null. Beide gehören zum Punkt (2,101). Nur der zweite Farbrang fällt gegenüber der direkten Summe um eins. Die Ergänzung verwendet 18 Kernprodukte und je zwei Produkte für 33 unabhängige farbige Ecken. Das ergibt 18 + 66 = 84 und r − 5m = −1.

**offen** — Die Einordnung der in §4 erwähnten Lesart von HK71 bleibt offen. Das Original lag außerhalb der Leseliste. Dieser Bericht trifft keine Aussage zum Inhalt der Arbeit oder zur Minimalität von 84.

## Unveränderte Rohausgabe

Python 3.12.14, je Block `timeout 120 python3 -B` mit dem jeweiligen Skript im Arbeitsverzeichnis dieser Datei. Die Rechnungen dauerten zusammen unter einer Sekunde.

### Aufbau und Blockkontrollen

```text
seed blocks 81 scalar checks 324 errors 0
seed ell m P1 P2 P3 Q W total eps sig 9 9 6 6 5 9 17 26 1 1
coupled blocks 324 scalar checks 1296 errors 0
coupled ell m P1 P2 P3 Q W total eps sig 18 17 12 11 10 18 33 51 2 0
products 84
```

### Nachrechnung der JSON

```text
3x2x17-r84-gf2.json sha256 88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70
types [((1, 1), 66), ((2, 2), 18)]
unit pairs 204 failed 0 Brent equations 10404 errors 0
integer tensor nonzero 2657 odd 102 mismatches 0
```

## Reproduktion

### Generator

Der Block lädt aus `codex-pappus-koerper.py` nur die Funktionen ab `eye` und die Klasse `Field`. Die feste Längenkontrolle 74 ersetzt er im Arbeitsspeicher durch 2d − n mit d = 3m und n = ℓ. Der Lauf schreibt die JSON neu.

```python
from itertools import product
from pathlib import Path
import json

src = Path('codex-pappus-koerper.py').read_text()
src = src[src.index('def eye('):src.index('def other_fields(')]
assert src.count('assert len(terms) == 74') == 1
exec(src.replace('assert len(terms) == 74', 'assert len(terms) == 2*d-n'))
f = Field(2)


def xor(x, y):
    return [a ^ b for a, b in zip(x, y, strict=True)]


def seed():
    a = [[1, 0, 0], [0, 1, 0], [1, 1, 0]]
    b = [xor(x, [0, 0, 1]) for x in a]
    left = list(product(a, b))
    sums = {}
    for k, (g, h) in enumerate(left):
        r, s = eye(18)[2*k:2*k+2]
        for j, (x, y) in enumerate([(g, s), (h, r), (xor(g, h), xor(r, s))]):
            key = j, tuple(x)
            sums[key] = xor(sums.get(key, [0]*18), y)
    assert len(sums) == 10
    basis = f.quotient(list(sums.values()))
    return [(g, h, basis[2*k], basis[2*k+1]) for k, (g, h) in enumerate(left)]


def couple(c):
    rel = c[0][2] + c[3][2]
    basis = f.quotient([rel])
    return [(g, h, f.combine(r, rows), f.combine(s, rows))
            for rows in (basis[:9], basis[9:]) for g, h, r, s in c]


def measure(label, core):
    n, m = len(core), len(core[0][2])
    # Solve B_u C_t A_u = delta_ut I_2 directly for all t.
    system = []
    for i, (g, h, r, s) in enumerate(core):
        assert any(g) and any(h) and g != h
        assert any(r) and any(s) and r != s
        for j, x in enumerate((g, h)):
            for k, y in enumerate((r, s)):
                system.append(f.flat((x, y)) + [int(i == t and j == k) for t in range(n)])
    red, piv = f.reduce(system)
    dual = [[0]*n for _ in range(3*m)]
    for row, p in zip(red, piv):
        assert p < 3*m
        dual[p] = row[3*m:]
    for row in system:
        assert f.combine(row[:3*m], dual) == row[3*m:]
    print(label, 'blocks', n*n, 'scalar checks', 4*n*n, 'errors 0')
    groups = [list(map(f.flat, z)) for z in transpose(f.blocks(core))]
    ranks = [f.rank(rows) for rows in groups]
    w = f.rank(sum(groups[1:], []))
    total = f.rank(sum(groups, []))
    dr = f.rank([v for term in core for v in term[2:]])
    print(label, 'ell m P1 P2 P3 Q W total eps sig', n, dr, *ranks[1:], ranks[0],
          w, total, n+dr-w, 3*dr-n-w)
    assert dr == m and ranks[0] == n and total == sum(ranks)


c = seed()
measure('seed', c)
pair = couple(c)
measure('coupled', pair)
terms = f.complete(pair)
print('products', len(terms))
assert len(terms) == 84
name = '3x2x17-r84-gf2'
data = dict(format_version=1, id=name, n=3, k=2, m=17, rank=84, ring='GF(2)',
            origin=dict(source='fable-pappus-mechanismus.md, sections 4 and 6, M1',
                        method='Identify rho(0,0) in copy one with rho(1,0) in copy two',
                        created='2026-12-12', created_by='Codex'),
            products=[{key: [list(map(str, row)) for row in matrix]
                       for key, matrix in zip('uvw', term)} for term in terms])
Path(name+'.json').write_text(json.dumps(data, indent=2)+'\n')
```

### Eigenständiger Prüfer

Dieser Block benötigt nur die JSON und die Python-Standardbibliothek. Er berechnet für jedes Paar (Eᵢⱼ, Eₖₗ) die Summe der w-Matrizen aller Terme mit u[i,j] = v[k,l] = 1 und vergleicht jeden Eintrag mit δⱼₖ Eᵢₗ. Danach vergleicht er den Träger der ungeraden ganzzahligen Tensorwerte mit dem Sollträger. Für die Faktorränge zählt er die unterschiedlichen Spalten von u bzw. Zeilen von v ohne den Nullvektor. Über F₂ sind zwei verschiedene, von null verschiedene Vektoren linear unabhängig.

```python
from collections import Counter
from itertools import product
from pathlib import Path
import hashlib
import json

path = Path('3x2x17-r84-gf2.json')
raw = path.read_bytes()
data = json.loads(raw)
assert [data[k] for k in ('n', 'k', 'm', 'rank', 'ring')] == [3, 2, 17, 84, 'GF(2)']
assert len(data['products']) == 84
print(path.name, 'sha256', hashlib.sha256(raw).hexdigest())


def matrix(rows, nr, nc):
    assert len(rows) == nr and all(len(row) == nc for row in rows)
    assert all(x in ('0', '1') for row in rows for x in row)
    result = [[int(x) for x in row] for row in rows]
    assert any(map(any, result))
    return result


terms = [(matrix(p['u'], 3, 2), matrix(p['v'], 2, 17), matrix(p['w'], 3, 17))
         for p in data['products']]
types = Counter((len(set(zip(*u)) - {(0, 0, 0)}),
                 len(set(map(tuple, v)) - {(0,)*17})) for u, v, w in terms)
print('types', sorted(types.items()))
assert types == {(2, 2): 18, (1, 1): 66}
pairs = errors = failed = 0
for i, j, k, l in product(range(3), range(2), range(2), range(17)):
    out = [[0]*17 for _ in range(3)]
    for u, v, w in terms:
        if u[i][j] and v[k][l]:
            for a, b in product(range(3), range(17)):
                out[a][b] ^= w[a][b]
    bad = sum(out[a][b] != int(i == a and j == k and l == b)
              for a, b in product(range(3), range(17)))
    pairs += 1
    errors += bad
    failed += bad > 0
print('unit pairs', pairs, 'failed', failed, 'Brent equations', pairs*51, 'errors', errors)
assert pairs == 204 and errors == 0

# Accumulate the outer products over the integers before reducing modulo two.
def support(rows):
    return [i for i, x in enumerate(sum(rows, [])) if x == 1]


coeff = Counter()
for term in terms:
    coeff.update(product(*map(support, term)))
odd = {pos for pos, count in coeff.items() if count % 2}
target = {(2*i+j, 17*j+l, 17*i+l) for i, j, l in product(range(3), range(2), range(17))}
print('integer tensor nonzero', len(coeff), 'odd', len(odd), 'mismatches', len(odd ^ target))
assert odd == target and len(odd) == 102
```
