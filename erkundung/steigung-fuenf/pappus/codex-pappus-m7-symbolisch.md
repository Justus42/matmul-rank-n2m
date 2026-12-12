Außerhalb der Stufen, ungeprüft, kein Status.

# M7 mit 69 Produkten über ℚ und in Charakteristik zwei

**Gerechnet (Programm).** Beide Zertifikate für $\langle 3,2,14\rangle$ verwenden dieselbe Überlappung. Der gemeinsame Term ist die Kante 00 der ersten Kopie und 01 der zweiten. Die Eingabeformen sind ganzzahlig bzw. polynomial. Alle Nenner stehen in den Ausgabematrizen.

| Zertifikat | kgV der gekürzten Nenner | Matrixeinheitenpaare | skalare Differenzen ungleich null |
|---|---|---:|---:|
| [ℚ](3x2x14-r69-q-m7.json) | $4$ | 168 | 0 von 7 056 |
| [Charakteristik zwei](3x2x14-r69-f2t-m7.json) | $t^2(t+1)^2=t^4+t^2$ | 168 | 0 von 7 056 |

**Hergeleitet (Prosa).** Das quadratfreie Ausnahmepolynom ist $f(t)=t(t+1)$. Die Zertifikate gelten bereits über $\mathbb Z[1/2]$ und $\mathbb F_2[t,1/f(t)]$. Damit liefern sie zusammen über jedem Körper außer $\mathbb F_2$ die Obergrenze 69 und durch Wiederholung auf Spaltenblöcken die Steigung höchstens $69/14$. In Charakteristik ungleich zwei ist 4 invertierbar. In Charakteristik zwei genügt jedes Element außer 0 und 1. Über $\mathbb F_2$ scheitert diese Spezialisierung. Daraus folgt keine Untergrenze.

## Kopplung und Ergänzung

Ich verwende die Keime und die Ergänzungsformeln aus [M7](chatgpt-pappus-m7.md) sowie die Polynomdarstellung und die Prüfmethode von [compact](codex-pappus-symbolisch.md). Die beiden folgenden Programme sind Anpassungen der dort enthaltenen Programme. Die Wahl der Überlappung ist neu für diese Rechnung. Eine Übereinstimmung mit den konkreten GF(3)- oder GF(4)-Dateien setze ich nicht voraus.

Die Parameter sind $v=t$, über ℚ mit $t=2$. In der Reihenfolge 0, 1, 2 lauten die drei Punktreihen

$$
\begin{aligned}
A&=((1,0,0),(0,0,1),(t,2t-1,1)),\\
B&=((0,1,0),(1,t,1),(t^2,t^2,1)),\\
C&=((1,1,0),(0,t,1),(t,t^2,1)).
\end{aligned}
$$

Für jede Kante $ij$ wählt der Generator primitive Skalare mit $g=uA_i$, $h=v'B_j$, $g+h=wC_{(i+j)\bmod 3}$. Die Kreuzprodukte im Code liefern die Skalare per Cramerscher Regel. Die Kante 22 entfällt in beiden Kopien. Auf die zweite Kopie wirkt

$$T(x,y,z)=(x-z,-z,y-tz),\qquad \det T=1.$$

Damit wird das Paar $(e_1,-(1,t,1))$ von 01 genau auf $(e_1,e_2)$ von 00 abgebildet. Der Generator prüft die Gleichheit vor dem Zusammenlegen. Für die verbleibenden 15 Tripel kontrolliert er alle 105 Paare auf projektive Verschiedenheit als gefärbte Tripel. Die beiden Indikatorgewichte haben je acht Einsen und genau eine gemeinsame Eins.

Die erste Kopie belegt die Indizes 0 bis 7, die zweite in lexikographischer Kantenfolge die Indizes 8, 0, 9, 10, 11, 12, 13, 14. Für jeden Index beginnt man mit zwei freien Zeilen $r,s$. Je Kopie setzt man die Summen von $s$ bei festem A-Index, von $r$ bei festem B-Index und von $r-s$ bei festem C-Index gleich null. Die 18 Relationen haben Rang 16. Der Quotient hat Dimension 14.

Die Zeilengruppen $g\otimes r$, $g\otimes s$, $h\otimes r$, $(g+h)\otimes(r-s)$ haben Ränge 15, 9, 9, 9 und zusammen Rang 42. Die Basis enthält die erste Gruppe vollständig. Die inverse Transponierte der Basismatrix liefert die dualen Ausgabematrizen. Zu den 15 Kernprodukten kommen je zwei Produkte für jede der 27 ausgewählten Ecken. Die Vorzeichen der Korrekturen stehen in `complete`.

## Ausnahmepolynom mit Vielfachheiten

Wie bei compact zähle ich die Geometrie des Ausgangskeims einmal, da T über dem Grundring invertierbar ist. Für Punkt- und Geradenpaare geht der ggT der drei Kreuzproduktkomponenten ein. Zusätzlich verwende ich für jedes Tripelpaar den ggT aller neun Komponenten aus den drei gleichfarbigen Kreuzprodukten. Er verschwindet genau bei gleichzeitiger projektiver Gleichheit aller drei Farben, sofern die Vertreter nicht verschwinden. Deren Nichtverschwinden sichern die primitiven Skalare und die Einheitskoordinaten der Punkte.

| Beitrag | ℚ, Betrag | Charakteristik zwei |
|---|---:|---:|
| 36 Punktpaare | $2^7$ | $t^7(t+1)^7$ |
| 36 Geradenpaare | $2^{22}$ | $t^{22}(t+1)^{22}$ |
| 27 Skalare | $2^6$ | $t^6(t+1)^6$ |
| 105 Tripelpaare | $2^{12}$ | $t^{12}(t+1)^{12}$ |
| Basisdeterminante | $2^{19}$ | $t^{19}(t+1)^{14}$ |
| Nenner je Eintrag mit Wiederholung | $2^{332}$ | $t^{332}(t+1)^{635}$ |
| Gesamtprodukt | $2^{398}$ | $t^{398}(t+1)^{696}$ |

Die Vielfachheiten hängen von der Zählweise ab. Beide linearen Faktoren sind schon im kgV der gespeicherten Nenner nötig. Der Generator verlangt nach Abdivision der beiden Faktoren den Restfaktor 1.

## Direkter Test und Reproduktion

Der separate Prüfer liest die JSON-Dateien neu. Jedes Produkt enthält die Matrizen u, v, w der Größen 3×2, 2×14 und 3×14 als Zeichenketten pro Eintrag. Der Prüfer fordert gekürzte Brüche und skaliert nur w mit dem jeweiligen kgV D. Für alle $i,j,k,l$ bildet er

$$\sum_b u_b[i,j] v_b[k,l] (D w_b)-\delta_{jk}D E_{il}.$$

Die Rechnung erfolgt über den ganzen Zahlen bzw. durch XOR und Polynomfaltung in $\mathbb F_2[t]$ ohne Auswertung von t. Alle 42 Einträge jeder Differenz werden verglichen. Die Tensorprüfung benötigt keine Rangannahmen aus dem Bau.

Basis `c98f0a6471c9573ce3235fa9ea0a9af9a1d6a9ca`, Python 3.12.14, SymPy 1.14.0. Die beiden Python-Blöcke als `build.py` und `verify.py` in ein leeres Verzeichnis kopieren. Die folgenden Befehle erzeugen dort die Zertifikate und die drei unverändert wiedergegebenen Ausgaben der Zertifikatsläufe.

```sh
timeout 60 python build.py q > q.log
timeout 60 python build.py f2t > f.log
timeout 60 python verify.py > v.log
```

## Unveränderte Rohausgabe

### q.log

```text
points 36 {2: 7}
lines 36 {2: 22}
scales 27 {2: 6}
triple pairs 105 {2: 12}
m 14 Q P1 P2 P3 [15, 9, 9, 9] det factors {2: 19}
basis indices (zero-based) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 21, 23, 25, 26, 28, 30, 31, 32, 33, 34, 38, 39, 40, 41, 45, 46, 47, 49, 50, 53, 54, 56, 57]
denominator product {2: 332} lcm {2: 2}
full product {2: 398}
```

### f.log

```text
points 36 {'t': 7, 't+1': 7}
lines 36 {'t': 22, 't+1': 22}
scales 27 {'t': 6, 't+1': 6}
triple pairs 105 {'t': 12, 't+1': 12}
m 14 Q P1 P2 P3 [15, 9, 9, 9] det factors {'t': 19, 't+1': 14}
basis indices (zero-based) [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 21, 23, 25, 26, 28, 30, 31, 32, 33, 34, 38, 39, 40, 41, 45, 46, 47, 49, 50, 53, 54, 56, 57]
denominator product {'t+1': 635, 't': 332} lcm {'t+1': 2, 't': 2}
full product {'t+1': 696, 't': 398}
```

### v.log

```text
3x2x14-r69-q-m7.json sha256 e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec
denominators {'1': 4954, '2': 248, '4': 42}
unit pairs 168 failed 0 scalar residuals 7056 nonzero 0
3x2x14-r69-f2t-m7.json sha256 ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2
denominators {'(t)': 137, '(t+1)': 290, '(t^2)': 28, '(t^2+1)': 100, '(t^2+t)': 93, '(t^3+t)': 18, '(t^3+t^2)': 12, '(t^4+t^2)': 2, '1': 4564}
unit pairs 168 failed 0 scalar residuals 7056 nonzero 0
```

## Programme

### build.py

```python
from collections import Counter
from functools import reduce
from itertools import combinations, product
from pathlib import Path
import json
from sympy import GF

import sys
from sympy import QQ, factorint

assert sys.argv[1] in ('q', 'f2t')
binary = sys.argv[1] == 'f2t'
F = GF(2).frac_field('t') if binary else QQ
t = F.gens[0] if binary else F(2)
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
        if i != k:
            det = -det
        a[i], a[k] = a[k], a[i]
        det *= a[i][j]
        a[i] = scale(I/a[i][j], a[i])
        for k, row in enumerate(a):
            if k != i and row[j]:
                a[k] = plus(row, scale(-row[j], a[i]))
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
        result[p] = [-a[i][j] for j in free]
    return result


def poly(p):
    assert p.denom == I.numer
    return '+'.join('1' if k == 0 else 't' if k == 1 else f't^{k}'
                    for k, in sorted(p.numer.to_dict(), reverse=True)) or '0'


def encode(a):
    if not binary:
        return str(a)
    num = poly(F(a.numer))
    return num if a.denom == I.numer else f'({num})/({poly(F(a.denom))})'


def factors(p):
    if not binary:
        assert p and p.denominator == 1
        return Counter(factorint(abs(int(p))))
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
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]


def content(v):
    if not binary:
        import math
        assert all(x.denominator == 1 for x in v)
        return F(math.gcd(*map(int, v)))
    assert all(x.denom == I.numer for x in v)
    return F(reduce(lambda a, b: a.gcd(b), (x.numer for x in v)))


def differences(vectors):
    return [content(cross(x, y)) for x, y in combinations(vectors, 2)]


def seed():
    a, b, d = eye(3)
    A = [a, d, [t, t+t-I, I]]
    B = [b, [I, t, I], [t*t, t*t, I]]
    C = [plus(a, b), [Z, t, I], [t, t*t, I]]
    # Polynomial representatives g=u*A_i, h=v*B_j, g+h=w*C_(i+j).
    lines, frames, guards = [], [], []
    for k, (i, j) in enumerate(product(range(3), repeat=2)):
        x, y, z = A[i], B[j], C[(i+j) % 3]
        line = cross(x, y)
        lines.append(line)
        rel = next(list(r) for r in transpose([cross(z, y), cross(x, z), line]) if r[2])
        common = content(rel)
        u, v, w = [s/common for s in rel]
        g, h = scale(u, x), scale(v, y)
        assert plus(g, h) == scale(w, z)
        guards.extend([u, v, w])
        if k < 8:
            frames.append((g, h))
    all_guards = []
    for name, group in [('points', differences(A+B+C)), ('lines', differences(lines)),
                        ('scales', guards)]:
        print(name, len(group), dict(sum((factors(x) for x in group), Counter())))
        all_guards.extend(group)
    return frames, all_guards


def couple(frames, all_guards):
    def move(point):
        x, y, z = point
        return [x-z, -z, y-t*z]

    assert tuple(map(move, frames[1])) == frames[0]
    left = frames + [(move(g), move(h)) for k, (g, h) in enumerate(frames) if k != 1]
    # Two colored triples coincide iff all three cross products vanish.
    guards = [content(cross(g, u)+cross(h, v)+cross(plus(g, h), plus(u, v)))
              for (g, h), (u, v) in combinations(left, 2)]
    print('triple pairs', len(guards), dict(sum((factors(x) for x in guards), Counter())))
    all_guards.extend(guards)
    relations = []
    units = eye(30)
    for indices in (range(8), [8, 0, 9, 10, 11, 12, 13, 14]):
        sums = {}
        for k in range(8):
            i, j = divmod(k, 3)
            p = indices[k]
            r, s = units[2*p:2*p+2]
            for key, val in [(i, s), (3+j, r), (6+(i+j) % 3, plus(r, scale(-I, s)))]:
                sums[key] = plus(sums.get(key, [Z]*30), val)
        relations.extend(sums.values())
    basis = quotient(relations)
    assert len(basis[0]) == 14
    return [(g, h, basis[2*k], basis[2*k+1]) for k, (g, h) in enumerate(left)]


def complete(core, m):
    n, d = len(core), 3*m
    groups = transpose([[(g, r), (g, s), (h, r), (plus(g, h), plus(r, scale(-I, s)))]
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
    diff = plus(a, scale(-I, b))
    forms = {1: ((diff, b), (a, c)), 2: ((b, c), (diff, a)), 3: ((b, b), (a, a))}
    for p, z in zip(piv[n:], dual[n:]):
        color = p//n
        x, y = pairs[p]
        adj = scale(-I if color == 1 else I, z)
        for j in range(n):
            adj = plus(adj, scale((I if color == 3 else -I)*dot(z, rows[color*n+j]), dual[j]))
        for (u, v), w in zip(forms[color], (adj, z)):
            terms.append((outer(x, u), outer(v, y), output(w)))
    assert len(terms) == 5*m-1
    return terms, det


def save(m, label, c, guards):
    terms, det = complete(couple(c, guards), m)
    powers = Counter()
    lcm = Counter()
    for term in terms:
        for matrix in term:
            for row in matrix:
                for x in row:
                    exps = factors(F(x.denom if binary else x.denominator))
                    powers += exps
                    lcm |= exps
    print('denominator product', dict(powers), 'lcm', dict(lcm))
    full = powers + sum((factors(x) for x in guards+[det]), Counter())
    print('full product', dict(full))
    name = f'3x2x{m}-r{len(terms)}-{sys.argv[1]}-m7'
    data = dict(format_version=1, id=name, n=3, k=2, m=m, rank=len(terms),
                ring='F2[t,1/(t*(t+1))]' if binary else 'Q',
                origin=dict(source='Pappus t=v', method=label, created_by='Codex',
                            created='2026-12-12'),
                products=[{k: [[encode(x) for x in row] for row in mat]
                           for k, mat in zip('uvw', term)} for term in terms])
    if binary:
        data.update(parameter='t', nonzero=['t', 't+1'])
    path = Path(name+'.json')
    path.write_text(json.dumps(data, indent=2)+'\n')


if __name__ == '__main__':
    core, guards = seed()
    save(14, 'M7', core, guards)
```

### verify.py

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


def check(label):
    from fractions import Fraction
    from collections import Counter
    binary = label == 'f2t'
    m, rank = 14, 69
    path = Path(f'3x2x{m}-r{rank}-{label}-m7.json')
    raw = path.read_bytes()
    data = json.loads(raw)
    print(path.name, 'sha256', hashlib.sha256(raw).hexdigest())
    assert [data[k] for k in ('n', 'k', 'm', 'rank')] == [3, 2, m, rank]
    assert len(data['products']) == rank
    assert data['ring'] == ('F2[t,1/(t*(t+1))]' if binary else 'Q')
    D = (1 << 4) ^ (1 << 2) if binary else 4
    denominators = Counter()

    def read(s, scale):
        assert isinstance(s, str)
        if binary:
            a, b = split(s)
            q, r = divrem(scale, b)
            assert not r
            denominators[s.split('/')[-1] if '/' in s else '1'] += 1
            return mul(a, q)
        x = Fraction(s)
        assert str(x) == s and scale % x.denominator == 0
        denominators[str(x.denominator)] += 1
        return int(x*scale)

    def matrix(rows, nr, nc, scale=1):
        assert len(rows) == nr and all(len(row) == nc for row in rows)
        result = [[read(x, scale) for x in row] for row in rows]
        assert any(map(any, result))
        return result

    terms = [(matrix(p['u'], 3, 2), matrix(p['v'], 2, m), matrix(p['w'], 3, m, D))
             for p in data['products']]
    print('denominators', dict(sorted(denominators.items())))
    assert ('(t^4+t^2)' if binary else '4') in denominators
    multiply = mul if binary else int.__mul__
    add = int.__xor__ if binary else int.__add__
    pairs = failed = errors = 0
    for i, j, k, l in product(range(3), range(2), range(2), range(m)):
        out = [[0]*m for _ in range(3)]
        for u, v, w in terms:
            coeff = multiply(u[i][j], v[k][l])
            if coeff:
                for s, h in product(range(3), range(m)):
                    out[s][h] = add(out[s][h], multiply(coeff, w[s][h]))
        if j == k:
            out[i][l] = add(out[i][l], D if binary else -D)
        bad = sum(bool(x) for row in out for x in row)
        pairs += 1
        failed += bad > 0
        errors += bad
    print('unit pairs', pairs, 'failed', failed, 'scalar residuals', pairs*3*m,
          'nonzero', errors)
    assert pairs == 12*m and errors == 0


if __name__ == '__main__':
    check('q')
    check('f2t')

```
