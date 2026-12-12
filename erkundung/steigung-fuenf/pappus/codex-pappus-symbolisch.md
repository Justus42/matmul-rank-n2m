Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus mit einem freien Parameter in Charakteristik zwei

**gerechnet (Programm)** — [compact mit 74 Produkten](3x2x15-r74-f2t.json) und [linked mit 79 Produkten](3x2x16-r79-f2t.json) erfüllen die Matrixmultiplikationsidentität über $\mathbb F_2[t,1/(t(t+1))]$. Bei beiden Verfahren ist der quadratfreie Teil des Ausnahmepolynoms **$t(t+1)$**. Ein zulässiger Parameter existiert über jedem Körper der Charakteristik zwei außer $\mathbb F_2$.

| Verfahren | m | r | Matrixeinheitenpaare | skalare Polynomidentitäten | davon mit Rest ≠ 0 |
|---|---:|---:|---:|---:|---:|
| compact | 15 | 74 | 180 | 8 100 | 0 |
| linked | 16 | 79 | 192 | 9 216 | 0 |

## Polynomprüfung der gespeicherten Verfahren · gerechnet (Programm)

Die JSON enthält je Produkt die drei Matrizen u, v, w der Größen 3×2, 2×m, 3×m. Ein Eintrag ist eine Zeichenkette mit einem Polynom oder einem gekürzten Bruch der Form `(Zähler)/(Nenner)`. Die Potenzschreibweise ist etwa `t^3+t+1`. Alle Koeffizienten liegen in F₂. Die Eingabematrizen u und v sind polynomial. Das kgV der Nenner von w ist bei beiden Verfahren

$$D=t^3(t+1)^2=t^5+t^3.$$

Der separate Prüfer liest die JSON neu ein. Er kontrolliert die Teilerfremdheit, teilt D durch jeden Ausgabenenner mit Restkontrolle und arbeitet danach ausschließlich in F₂[t]. Für jedes Paar $(E_{ij},E_{kl})$ berechnet er die gesamte Matrix

$$\sum_b u_b[i,j]\,v_b[k,l]\,(D w_b) + \delta_{jk} D E_{il}.$$

Addition ist XOR, Multiplikation ist Polynomfaltung ohne Reduktion modulo einem Körperpolynom. Jedes Bit jeder Differenz muss null sein. Es werden keine Werte für t eingesetzt. Die Rechnung umfasst auch alle Ausgabepositionen mit Sollwert null.

## Bau und Bedingungen · gerechnet (Programm)

Der Bau folgt [der Einbettung über GF(8) und GF(32)](codex-pappus-gf8-gf32.md) mit beiden Parametern gleich t. Um Nenner in den Eingaben zu vermeiden, verwende ich polynomiale projektive Vertreter. Die Spalten der Tabelle tragen die Indizes 0, 1, 2.

| Familie | 0 | 1 | 2 |
|---|---|---|---|
| A | (1,0,0) | (0,0,1) | (t,1,1) |
| B | (0,1,0) | (1,t,1) | (t²,t²,1) |
| C | (1,1,0) | (0,t,1) | (t,t²,1) |

Für jede der neun Geraden $L_{ij}=A_i\times B_j$ wählt der Generator eine primitive Relation $uA_i+vB_j=wC_{i+j}$ mit Index modulo drei. Dazu nimmt er die erste Koordinate, an der $L_{ij}$ nicht identisch null ist, aus den drei Kreuzprodukten von je zwei der drei Punkte und kürzt den gemeinsamen Polynomfaktor. Die Identität wird in allen drei Koordinaten kontrolliert. Die beiden linken Spalten sind $g=uA_i$ und $h=vB_j$.

Wie im [Körperbericht](codex-pappus-koerper.md) entfällt danach die Gerade 22. Die rechten Zeilen folgen aus der Quotientenrechnung für die Summen je farbigem Punkt. Hier sind die Relationsmatrizen konstant über F₂. Zwei Kopien haben getrennte rechte Koordinaten. Bei compact setzt der Quotient $e_2+e_{12}$ gleich null. Bei linked kommt der Term mit $g=e_3$, $h=e_2$, $\rho=e_{14}$ und $\sigma=e_2$ hinzu. Diese Koordinaten sind einbasiert.

Die Basismatrix enthält zuerst alle $g\otimes\rho$, danach ausgewählte Zeilen aus den drei Gruppen $g\otimes\sigma$, $h\otimes\rho$, $(g+h)\otimes(\rho+\sigma)$. Die Rohausgabe nummeriert die Kandidaten gruppenweise ab null. Für compact sind die Ränge 16, 9, 10, 10 und für linked 17, 10, 10, 11. Die inverse Transponierte liefert die dualen Funktionale für die Ergänzung. Nach Festlegung der Basis genügt ihre Determinante als Invertierbarkeitsbedingung. Die Zwischenpivots der symbolischen Elimination werden bei Spezialisierung der fertigen Formeln nicht benötigt.

### Produkt und irreduzible Faktoren

Für die Vielfachheiten verwende ich folgende Zählweise. Pro Paar von Punkten und pro Paar von Geraden geht der monische ggT der drei Komponenten des Kreuzprodukts einmal ein. Sein Verschwinden bedeutet, dass alle drei Minoren verschwinden. Hierfür werden alle 36 Paare jeder Art erfasst. Jeder Punkt hat eine konstante Eins als Koordinate. Die Geraden sind durch die Verschiedenheit der Punkte definiert. Dazu kommen die 27 Skalare der neun primitiven Relationen, die Basisdeterminante und alle gekürzten Nenner der JSON mit Wiederholung je Eintrag. Die Multiplikation erfolgt je Verfahren getrennt.

| Beitrag | compact | linked |
|---|---|---|
| Punktpaare | $t^7(t+1)^7$ | $t^7(t+1)^7$ |
| Geradenpaare | $t^{22}(t+1)^{22}$ | $t^{22}(t+1)^{22}$ |
| Skalare | $t^6(t+1)^6$ | $t^6(t+1)^6$ |
| Basisdeterminante | $t^{20}(t+1)^{12}$ | $t^{21}(t+1)^{13}$ |
| Produkt der Nenner | $t^{454}(t+1)^{331}$ | $t^{513}(t+1)^{447}$ |
| **Gesamtprodukt f** | **$t^{509}(t+1)^{378}$** | **$t^{569}(t+1)^{495}$** |

Das Programm dividiert jeden Beitrag wiederholt durch die linearen irreduziblen Polynome t und t+1 und verlangt Restfaktor 1. Die Vielfachheiten hängen von den gewählten Vertretern und der Zählweise ab. Für die Lokalisierung genügt in beiden Fällen das Produkt der verschiedenen Faktoren $t(t+1)$. Schon das kgV der tatsächlich gespeicherten Nenner enthält beide Faktoren.

## Spezialisierung · hergeleitet (Prosa)

In einem Körper K der Charakteristik zwei ist $f(a)\ne 0$ genau für $a\notin\{0,1\}$. Für jedes solche a ist $D(a)$ invertierbar. Die nachgerechneten Polynomidentitäten liefern nach Auswertung und Division durch $D(a)$ die verlangten Matrixprodukte. Jeder Körper dieser Charakteristik mit mehr als zwei Elementen enthält einen solchen Parameter. Das gilt auch für unendliche Körper.

**Einziger Ausnahmekörper ist F₂** bis auf Isomorphie. Dort sind 0 und 1 die einzigen Möglichkeiten und beide sind Nullstellen. Diese Aussage betrifft die Spezialisierung der vorliegenden Verfahren.

## Unveränderte Rohausgabe

Basis `75897a2`, Python 3.12.14, SymPy 1.14.0. Beide Blöcke liefen im Verzeichnis dieses Berichts jeweils mit einer Zeitgrenze von 120 Sekunden. Der erste erzeugt die Zertifikate, der zweite liest sie ein. Die symbolische Rechnung dauerte zusammen weniger als zwei Sekunden.

### Konstruktion

```text
points 36 {'t': 7, 't+1': 7}
lines 36 {'t': 22, 't+1': 22}
scales 27 {'t': 6, 't+1': 6}
m 15 Q P1 P2 P3 [16, 9, 10, 10] det factors {'t': 20, 't+1': 12}
basis indices (zero-based) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 22, 24, 25, 27, 30, 32, 33, 34, 35, 36, 40, 41, 42, 43, 44, 48, 49, 50, 52, 53, 56, 57, 58, 60, 61]
denominator product {'t': 454, 't+1': 331} lcm {'t': 3, 't+1': 2}
full product {'t': 509, 't+1': 378}
m 16 Q P1 P2 P3 [17, 10, 10, 11] det factors {'t': 21, 't+1': 13}
basis indices (zero-based) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 23, 25, 26, 28, 29, 31, 34, 35, 36, 37, 38, 42, 43, 44, 45, 46, 51, 52, 53, 55, 56, 59, 60, 61, 63, 64, 67]
denominator product {'t': 513, 't+1': 447} lcm {'t': 3, 't+1': 2}
full product {'t': 569, 't+1': 495}
```

### Polynomprüfung

```text
3x2x15-r74-f2t.json sha256 6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15
denominator exponents t,t+1: sum [454, 331] max [3, 2]
unit pairs 180 failed 0 polynomial residuals 8100 nonzero 0
3x2x16-r79-f2t.json sha256 830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d
denominator exponents t,t+1: sum [513, 447] max [3, 2]
unit pairs 192 failed 0 polynomial residuals 9216 nonzero 0
```

## Reproduktion

### Generator mit SymPy

Dieser Block schreibt beide JSON-Dateien neu.

```python
from collections import Counter
from functools import reduce
from itertools import combinations, product
from pathlib import Path
import json
from sympy import GF

F = GF(2).frac_field('t')
t, = F.gens
Z, I = F.zero, F.one


def eye(n):
    return [[I if i == j else Z for j in range(n)] for i in range(n)]


def plus(x, y):
    return [a+b for a, b in zip(x, y, strict=True)]


def scale(a, x):
    return [a*b for b in x]


def transpose(rows):
    return list(map(list, zip(*rows, strict=True)))


def outer(x, y):
    return [scale(a, y) for a in x]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y, strict=True) if a and b), Z)


def gauss(rows):
    a = [list(row) for row in rows]
    det, piv = I, []
    for j in range(len(a[0])):
        i = len(piv)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        det *= a[i][j]
        a[i] = scale(I/a[i][j], a[i])
        for k, row in enumerate(a):
            if k != i and row[j]:
                a[k] = plus(row, scale(row[j], a[i]))
        piv.append(j)
        if len(piv) == len(a):
            break
    return a, piv, det


def quotient(relations):
    a, piv, _ = gauss(relations)
    n = len(a[0])
    free = [j for j in range(n) if j not in piv]
    result = [[row[j] for j in free] for row in eye(n)]
    for i, p in enumerate(piv):
        result[p] = [a[i][j] for j in free]
    return result


def poly(p):
    assert p.denom == I.numer
    return '+'.join('1' if k == 0 else 't' if k == 1 else f't^{k}'
                    for k, in sorted(p.numer.to_dict(), reverse=True)) or '0'


def encode(a):
    num = poly(F(a.numer))
    return num if a.denom == I.numer else f'({num})/({poly(F(a.denom))})'


def factors(p):
    assert p and p.denom == I.numer
    a = p.numer
    powers = Counter()
    for x in (t, t+I):
        while True:
            q, r = a.div(x.numer)
            if r:
                break
            a = q
            powers[poly(x)] += 1
    assert a == I.numer, a
    return powers


def cross(x, y):
    return [x[i-2]*y[i-1]+x[i-1]*y[i-2] for i in range(3)]


def content(v):
    assert all(x.denom == I.numer for x in v)
    return F(reduce(lambda a, b: a.gcd(b), (x.numer for x in v)))


def differences(vectors):
    return [content(cross(x, y)) for x, y in combinations(vectors, 2)]


def seed():
    a, b, d = eye(3)
    A = [a, d, [t, I, I]]
    B = [b, [I, t, I], [t*t, t*t, I]]
    C = [plus(a, b), [Z, t, I], [t, t*t, I]]
    # Polynomial representatives g=u*A_i, h=v*B_j, g+h=w*C_(i+j).
    lines, frames, sums, guards = [], [], {}, []
    rows = eye(16)
    for k, (i, j) in enumerate(product(range(3), repeat=2)):
        x, y, z = A[i], B[j], C[(i+j) % 3]
        line = cross(x, y)
        lines.append(line)
        rel = next(list(r) for r in transpose([cross(y, z), cross(x, z), line]) if r[2])
        common = content(rel)
        u, v, w = [s/common for s in rel]
        g, h = scale(u, x), scale(v, y)
        assert plus(g, h) == scale(w, z)
        guards.extend([u, v, w])
        if k < 8:
            frames.append((g, h))
            p, q = rows[2*k:2*k+2]
            for key, val in [(i, p), (3+j, q), (6+(i+j) % 3, plus(p, q))]:
                sums[key] = plus(sums.get(key, [Z]*16), val)
    all_guards = []
    for name, group in [('points', differences(A+B+C)), ('lines', differences(lines)),
                        ('scales', guards)]:
        print(name, len(group), dict(sum((factors(x) for x in group), Counter())))
        all_guards.extend(group)
    basis = quotient(list(sums.values()))
    assert len(basis[0]) == 8
    return [(g, h, basis[2*k+1], basis[2*k]) for k, (g, h) in enumerate(frames)], all_guards


def couple(c, m):
    if m == 15:
        basis = quotient([plus(eye(16)[1], eye(16)[11])])
    else:
        basis = eye(16)
    core = []
    for block in (basis[:8], basis[8:]):
        for g, h, r, s in c:
            core.append((g, h, [dot(r, col) for col in transpose(block)],
                         [dot(s, col) for col in transpose(block)]))
    if m == 16:
        core.append((eye(3)[2], eye(3)[1], eye(16)[13], eye(16)[1]))
    return core


def complete(core, m):
    n, d = len(core), 3*m
    groups = transpose([[(g, r), (g, s), (h, r), (plus(g, h), plus(r, s))]
                        for g, h, r, s in core])
    pairs = sum(groups, [])
    rows = [sum(outer(x, y), []) for x, y in pairs]
    ranks = [len(gauss(rows[i*n:(i+1)*n])[1]) for i in range(4)]
    piv = gauss(transpose(rows))[1]
    assert len(piv) == sum(ranks) == d and piv[:n] == list(range(n))
    aug, cols, det = gauss([rows[p]+unit for p, unit in zip(piv, eye(d))])
    assert cols == list(range(d))
    print('m', m, 'Q P1 P2 P3', ranks, 'det factors', dict(factors(det)))
    print('basis indices (zero-based)', piv)
    dual = transpose([row[d:] for row in aug])

    def output(z):
        return [z[i:i+m] for i in range(0, d, m)]

    terms = [(transpose([g, h]), [r, s], output(z)) for (g, h, r, s), z in zip(core, dual)]
    a, b = eye(2)
    c = plus(a, b)
    forms = {1: ((c, b), (a, c)), 2: ((b, c), (c, a)), 3: ((b, b), (a, a))}
    for p, z in zip(piv[n:], dual[n:]):
        color = p//n
        x, y = pairs[p]
        adj = z[:]
        for j in range(n):
            adj = plus(adj, scale(dot(z, rows[color*n+j]), dual[j]))
        for (u, v), w in zip(forms[color], (adj, z)):
            terms.append((outer(x, u), outer(v, y), output(w)))
    assert len(terms) == 5*m-1
    return terms, det


def save(m, label, c, guards):
    terms, det = complete(couple(c, m), m)
    powers = Counter()
    lcm = Counter()
    for term in terms:
        for matrix in term:
            for row in matrix:
                for x in row:
                    exps = factors(F(x.denom))
                    powers += exps
                    lcm |= exps
    print('denominator product', dict(powers), 'lcm', dict(lcm))
    full = powers + sum((factors(x) for x in guards+[det]), Counter())
    print('full product', dict(full))
    name = f'3x2x{m}-r{len(terms)}-f2t'
    data = dict(format_version=1, id=name, n=3, k=2, m=m, rank=len(terms),
                ring='F2[t,1/(t*(t+1))]', parameter='t', nonzero=['t', 't+1'],
                origin=dict(source='Pappus t=v', method=label, created_by='Codex',
                            created='2026-12-12'),
                products=[{k: [[encode(x) for x in row] for row in mat]
                           for k, mat in zip('uvw', term)} for term in terms])
    path = Path(name+'.json')
    path.write_text(json.dumps(data, indent=2)+'\n')


if __name__ == '__main__':
    core, guards = seed()
    for m, label in [(15, 'compact'), (16, 'linked')]:
        save(m, label, core, guards)
```

### Eigenständiger Prüfer mit der Python-Standardbibliothek

```python
import hashlib
import json
from itertools import product
from pathlib import Path


def parse(s):
    # Bit i represents the coefficient of t^i.
    if s == '0':
        return 0
    p = 0
    for term in s.split('+'):
        if term == '1':
            degree = 0
        elif term == 't':
            degree = 1
        else:
            assert term.startswith('t^') and term[2:].isdigit()
            degree = int(term[2:])
        p ^= 1 << degree
    return p


def mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        b >>= 1
        a <<= 1
    return p


def divrem(a, b):
    assert b
    q = 0
    while a.bit_length() >= b.bit_length():
        k = a.bit_length()-b.bit_length()
        a ^= b << k
        q ^= 1 << k
    return q, a


def split(s):
    if '/' not in s:
        return parse(s), 1
    assert s[0] == '(' and s[-1] == ')'
    a, b = map(parse, s[1:-1].split(')/('))
    assert b
    x, y = a, b
    while y:
        x, y = y, divrem(x, y)[1]
    assert x == 1
    return a, b


def check(m, rank):
    path = Path(f'3x2x{m}-r{rank}-f2t.json')
    raw = path.read_bytes()
    data = json.loads(raw)
    print(path.name, 'sha256', hashlib.sha256(raw).hexdigest())
    assert [data[k] for k in ('n', 'k', 'm', 'rank')] == [3, 2, m, rank]
    assert len(data['products']) == rank
    # D = t^5 + t^3. Only the output is multiplied by D.
    D = (1 << 5) ^ (1 << 3)
    totals = [0, 0]
    maxima = [0, 0]

    def read(s, scale):
        a, b = split(s)
        q, r = divrem(scale, b)
        assert not r
        for i, factor in enumerate((2, 3)):
            power = 0
            while True:
                u, v = divrem(b, factor)
                if v:
                    break
                b = u
                power += 1
            totals[i] += power
            maxima[i] = max(maxima[i], power)
        assert b == 1
        return mul(a, q)

    def matrix(rows, nr, nc, scale=1):
        assert len(rows) == nr and all(len(row) == nc for row in rows)
        result = [[read(x, scale) for x in row] for row in rows]
        assert any(map(any, result))
        return result

    terms = [(matrix(p['u'], 3, 2), matrix(p['v'], 2, m), matrix(p['w'], 3, m, D))
             for p in data['products']]
    print('denominator exponents t,t+1: sum', totals, 'max', maxima)
    pairs = failed = errors = 0
    for i, j, k, l in product(range(3), range(2), range(2), range(m)):
        out = [[0]*m for _ in range(3)]
        for u, v, w in terms:
            coeff = mul(u[i][j], v[k][l])
            if coeff:
                for s, h in product(range(3), range(m)):
                    out[s][h] ^= mul(coeff, w[s][h])
        if j == k:
            out[i][l] ^= D
        bad = sum(bool(x) for row in out for x in row)
        pairs += 1
        failed += bad > 0
        errors += bad
    print('unit pairs', pairs, 'failed', failed, 'polynomial residuals', pairs*3*m,
          'nonzero', errors)
    assert pairs == 12*m and errors == 0


if __name__ == '__main__':
    check(15, 74)
    check(16, 79)
```
