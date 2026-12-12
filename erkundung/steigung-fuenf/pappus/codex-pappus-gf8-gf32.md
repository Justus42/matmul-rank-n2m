Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus über GF(8), GF(32) und GF(2)

**gerechnet (Programm)** — Über GF(8) und GF(32) gelingen beide Varianten mit t = v = X. Ein Element ω mit ω² + ω + 1 = 0 ist dafür **nicht erforderlich**. Die Suche über alle Elemente findet in keinem der drei Körper eine Nullstelle. Über GF(2) scheitert der Bau bereits an der Einbettung.

| Körper | Verfahren | m | Produkte | Matrixeinheitenpaare | Brent-Gleichungen | Fehler |
|---|---|---:|---:|---:|---:|---:|
| GF(8) | [compact](3x2x15-r74-gf8.json) | 15 | 74 | 180 | 8 100 | 0 |
| GF(8) | [linked](3x2x16-r79-gf8.json) | 16 | 79 | 192 | 9 216 | 0 |
| GF(32) | [compact](3x2x15-r74-gf32.json) | 15 | 74 | 180 | 8 100 | 0 |
| GF(32) | [linked](3x2x16-r79-gf32.json) | 16 | 79 | 192 | 9 216 | 0 |

## Einbettung und Kopplung · gerechnet (Programm)

Die JSON-Dateien kodieren Polynome als Dezimalzahlen in Zeichenketten. Bit i ist der Koeffizient von Xⁱ, insbesondere steht 2 für X und 3 für X+1. Für GF(8) gilt X³ = X+1, für GF(32) gilt X⁵ = X²+1. Der Generator durchläuft mit den Potenzen von X alle 7 bzw. 31 von null verschiedenen Elemente genau einmal.

Wie im [Körperbericht](codex-pappus-koerper.md) stehen auf der Geraden 00 die Punkte e₁, e₂, e₁+e₂. Auf 11 stehen diesmal (0,0,1), (1,X,1) und (X,X²,1). Die Rechnung kontrolliert neun verschiedene Punkte, neun verschiedene Geraden und die Inzidenzen. Erst danach entfällt die Gerade 22. Zwei Kopien des so erhaltenen Kerns verwenden die rechten Koordinaten 1–8 und 9–16.

- Bei **compact** setzt der Quotient e₂ + e₁₂ gleich null.
- Bei **linked** hat der Verbindungsterm die Spalten g = e₃ und h = e₂ sowie die Zeilen ρ = e₁₄ und σₜ = e₂. Alle Indizes sind einbasiert.

Die Tabelle gilt für beide Körper. Die Spalte Gesamt gibt den Rang der Summe aller vier Räume an. Er stimmt jeweils mit der Summe der Einzelränge überein.

| Schritt | ℓ | m | dim P₁, P₂, P₃ | dim Q | Gesamt | ε | σ |
|---|---:|---:|---|---:|---:|---:|---:|
| Ausgangskern | 8 | 8 | 5, 5, 5 | 8 | 23 | 1 | 1 |
| Beide Kopien | 16 | 16 | 10, 10, 10 | 16 | 46 | 2 | 2 |
| compact | 16 | 15 | 9, 10, 10 | 16 | 45 | 2 | 0 |
| linked | 17 | 16 | 10, 10, 11 | 17 | 48 | 2 | 0 |

**GF(2).** Die Aufzählung aller normierten von null verschiedenen Dreiervektoren liefert sieben projektive Punkte. Für die Konfiguration werden neun verschiedene benötigt. Damit endet der Versuch vor Direktheit und Kopplung. Auch der Parameterbereich für t und v außerhalb von {0,1} ist leer. Das Fehlen einer Nullstelle von ω² + ω + 1 ist allen drei Körpern gemeinsam und erklärt den Unterschied nicht.

## Exakte Nachrechnung · gerechnet (Programm)

Der Prüfer liest die gespeicherten Koeffizienten neu ein. Für jedes Paar (Eᵢⱼ, Eₖₗ) berechnet er die gesamte Ausgabematrix Σₜ uₜ[i,j] vₜ[k,l] wₜ und vergleicht jeden Eintrag mit dem von δⱼₖ Eᵢₗ. Der Generator multipliziert über Exponenten und Logarithmen. Der Prüfer multipliziert separat durch Polynomprodukt und Division mit Rest. Die SHA-256-Werte stehen in der Rohausgabe.

## Unveränderte Rohausgabe

Stand `397a7ae`, Python 3.12.14. Der Lauf mit einer Zeitgrenze von 120 Sekunden dauerte unter einer Sekunde.

```text
GF 8 mod X^3+X+1 roots [] projective points 73
t=v=X: ell m P1 P2 P3 total eps sig
seed 8 8 5 5 5 23 1 1
pair 16 16 10 10 10 46 2 2
compact 16 15 9 10 10 45 2 0
3x2x15-r74-gf8.json sha256 9b322623a0c6933a958ce5070333fea5b9cc70dd6ef1247aa9122e6def47b744
unit pairs 180 failed 0 Brent equations 8100 errors 0
linked 17 16 10 10 11 48 2 0
3x2x16-r79-gf8.json sha256 21ac634fd63b5ab3eab5d0804db9f71a8d0880de8ab890cf3ae0de211fc232af
unit pairs 192 failed 0 Brent equations 9216 errors 0
GF 32 mod X^5+X^2+1 roots [] projective points 1057
t=v=X: ell m P1 P2 P3 total eps sig
seed 8 8 5 5 5 23 1 1
pair 16 16 10 10 10 46 2 2
compact 16 15 9 10 10 45 2 0
3x2x15-r74-gf32.json sha256 6d1352089ea5a7c005158d249b08c5b88abdfb0e50a7d4323f377e8c8f763a90
unit pairs 180 failed 0 Brent equations 8100 errors 0
linked 17 16 10 10 11 48 2 0
3x2x16-r79-gf32.json sha256 6e1b4df9a78eedee6343861ff23a7d91c32cb53b0e5b01ed1675a4f6a0968c2a
unit pairs 192 failed 0 Brent equations 9216 errors 0
GF 2 mod X+1 roots [] projective points 7
embedding failed: need 9 distinct points
```

## Reproduktion

Der folgende Python-Block läuft im Verzeichnis dieses Berichts und schreibt die vier JSON-Dateien neu. Er lädt aus `codex-pappus-koerper.py` nur die Funktionen ab `eye` und die Klasse `Field`. Für die Ergänzung ersetzt er im Arbeitsspeicher die feste Längenkontrolle 74 durch 2d − n mit d = 3m und n = ℓ. Die Quelldatei bleibt unverändert. Die Körperoperationen stehen in `Binary`.

```python
import hashlib
import json
from itertools import product
from pathlib import Path

# Load only the field operations and the construction from the named source.
src = Path('codex-pappus-koerper.py').read_text()
src = src[src.index('def eye('):src.index('def other_fields(')]
assert src.count('assert len(terms) == 74') == 1
exec(src.replace('assert len(terms) == 74', 'assert len(terms) == 2*d-n'))

class Binary(Field):
    def __init__(self, q, modulus):
        self.q = q
        self.exp = []
        a = 1
        for _ in range(q-1):
            self.exp.append(a)
            a <<= 1
            if a >= q:
                a ^= modulus
        assert a == 1 and sorted(self.exp) == list(range(1, q))
        self.log = {x: i for i, x in enumerate(self.exp)}

    def add(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def mul(self, a, b):
        if not a or not b:
            return 0
        return self.exp[(self.log[a]+self.log[b]) % (self.q-1)]

    def inv(self, a):
        return self.exp[-self.log[a]]


def verify(path, q, modulus):
    # Polynomial convolution and long division, independent of exp/log.
    def mul(a, b):
        p = 0
        for bit in range(b.bit_length()):
            if (b >> bit) & 1:
                p ^= a << bit
        while p >= q:
            p ^= modulus << (p.bit_length()-q.bit_length())
        return p

    raw = path.read_bytes()
    data = json.loads(raw)
    print(path.name, 'sha256', hashlib.sha256(raw).hexdigest())
    m = data['m']
    assert (data['n'], data['k'], m) in [(3, 2, 15), (3, 2, 16)]
    assert len(data['products']) == data['rank'] == 5*m-1
    assert data['ring'].startswith(f'GF({q}),')

    def matrix(rows, nr, nc):
        assert len(rows) == nr and all(len(row) == nc for row in rows)
        a = [[int(x) for x in row] for row in rows]
        assert any(map(any, a)) and all(0 <= x < q for row in a for x in row)
        return a

    terms = [(matrix(p['u'], 3, 2), matrix(p['v'], 2, m), matrix(p['w'], 3, m))
             for p in data['products']]
    pairs = failed = errors = 0
    for i, j, k, l in product(range(3), range(2), range(2), range(m)):
        out = [[0]*m for _ in range(3)]
        for u, v, w in terms:
            a = mul(u[i][j], v[k][l])
            if a:
                for s, t in product(range(3), range(m)):
                    out[s][t] ^= mul(a, w[s][t])
        bad = sum(out[s][t] != int(i == s and j == k and l == t)
                  for s, t in product(range(3), range(m)))
        pairs += 1
        failed += bad > 0
        errors += bad
    print('unit pairs', pairs, 'failed', failed, 'Brent equations', pairs*3*m, 'errors', errors)
    assert pairs == 12*m and errors == 0


def run(q, modulus, polynomial):
    f = Binary(q, modulus)
    roots = [x for x in range(q) if (f.mul(x, x) ^ x ^ 1) == 0]
    points = {f.point(x) for x in product(range(q), repeat=3) if any(x)}
    print('GF', q, 'mod', polynomial, 'roots', roots, 'projective points', len(points))
    if len(points) < 9:
        print('embedding failed: need 9 distinct points')
        return
    triples, frames = f.frames(2, 2)
    c = f.seed(triples, frames)
    pair = ([(g, h, r+[0]*8, s+[0]*8) for g, h, r, s in c] +
            [(g, h, [0]*8+r, [0]*8+s) for g, h, r, s in c])
    link = (eye(3)[2], eye(3)[1], eye(16)[13], eye(16)[1])
    print('t=v=X: ell m P1 P2 P3 total eps sig')
    print('seed', *f.measure(c))
    print('pair', *f.measure(pair))
    for label, core in [('compact', f.compact(c, 1, 3)), ('linked', pair+[link])]:
        print(label, *f.measure(core))
        terms = f.complete(core)
        m = len(core[0][2])
        name = f'3x2x{m}-r{len(terms)}-gf{q}'
        ring = f'GF({q}), F2[X]/({polynomial}), bit i = coefficient of X^i, 2 = X'
        origin = dict(source='codex-pappus-koerper.py, Pappus t=v=X',
                      method=label, created='2026-12-12', created_by='Codex')
        products = [{k: [list(map(str, row)) for row in a] for k, a in zip('uvw', term)}
                    for term in terms]
        data = dict(format_version=1, id=name, n=3, k=2, m=m, rank=len(terms),
                    ring=ring, origin=origin, products=products)
        path = Path(name+'.json')
        path.write_text(json.dumps(data, indent=2)+'\n')
        verify(path, q, modulus)


for args in [(8, 0b1011, 'X^3+X+1'), (32, 0b100101, 'X^5+X^2+1'), (2, 0b11, 'X+1')]:
    run(*args)
```
