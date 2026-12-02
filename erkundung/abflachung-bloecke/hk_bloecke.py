"""Ganzzahliger Koeffiziententest und vollständiges Produkt der Abflachungen."""
import json
from itertools import product
from math import gcd
from pathlib import Path


def factor(A):
    """A = X Y über Z. Die erste von null verschiedene Spalte wird primitiv."""
    c, d = zip(*A)
    if any(c[i]*d[j] != d[i]*c[j] for i, j in ((0, 1), (0, 2), (1, 2))):
        return A, [[1, 0], [0, 1]]
    v = c if any(c) else d
    if not any(v):
        raise ValueError("Nullsummand")
    g = gcd(*v)
    x = [v_i // g for v_i in v]
    pivot = next(i for i, value in enumerate(x) if value)
    y = [a // x[pivot] for a in A[pivot]]
    if any(A[i][j] != x[i]*y[j] for i, j in product(range(3), range(2))):
        raise ArithmeticError("Rangfaktorisierung")
    return [[a] for a in x], [y]


def eliminate(rows, certificate=False):
    """Exakte Zeilenelimination; optional die erste ganzzahlige Abhängigkeit."""
    basis = []
    relation = None
    for index, row in enumerate(rows):
        width = len(row)
        if certificate:
            row = row + [int(index == j) for j in range(len(rows))]
        for pivot, other in basis:
            if row[pivot]:
                row = [other[pivot]*a - row[pivot]*b for a, b in zip(row, other)]
                divisor = gcd(*row)
                if divisor:
                    row = [a // divisor for a in row]
        pivot = next((i for i in range(width) if row[i]), None)
        if pivot is not None:
            basis.append((pivot, row))
        elif certificate and relation is None:
            relation = row[width:]
            assert any(relation)
            assert all(sum(a*b for a, b in zip(relation, col)) == 0 for col in zip(*rows))
    return len(basis), relation


def check(path):
    data = json.loads(path.read_text())
    m = data["m"]
    assert (data["n"], data["k"]) == (3, 2)
    terms = [tuple([list(map(int, row)) for row in term[key]] for key in ("u", "v", "w"))
             for term in data["products"]]
    r = len(terms)
    assert r == data["rank"]
    assert all([len(M) for M in term] == [3, 2, 3] and
               all(len(row) == n for M,n in zip(term, (2,m,m)) for row in M)
               for term in terms)
    # Links (i,b,k), rechts (a,h,s). Pi paart (i,b,k) mit (b,i,k).
    left = list(product(range(3), range(2), range(m)))
    right = list(product(range(2), range(3), range(m)))
    for i,b,k in left:
        for a,h,s in right:
            value = sum(A[i][a]*B[b][k]*G[h][s] for A,B,G in terms)
            expected = int((a,h,s) == (b,i,k))
            if value != expected:
                raise ArithmeticError(f"{path.name} Tensor {(i,a,b,k,h,s)}: {value} statt {expected}")
    ranks, Lcols, Rrows = [], [], []
    slices = []
    alternating = []
    for A,B,G in terms:
        X,Y = factor(A)
        ranks.append(len(Y))
        if len(Y) == 1:
            slices.extend([x[0]*b for x in X for b in brow] for brow in B)
        else:
            ca = [[sum(G[h][k]*A[h][j] for h in range(3)) for j in range(2)]
                  for k in range(m)]
            alternating.append([A[i][0]*ca[k][1] - A[i][1]*ca[k][0]
                                for i,k in product(range(3), range(m))])
        for z,y in enumerate(Y):
            Lcols.append([X[i][z]*B[b][k] for i,b,k in left])
            Rrows.append([y[a]*G[h][s] for a,h,s in right])
    for i, row in enumerate(left):
        for j, col in enumerate(right):
            value = sum(L[i]*R[j] for L,R in zip(Lcols, Rrows))
            if value != int(col == (row[1],row[0],row[2])):
                raise ArithmeticError(f"{path.name} LR {row,col}: {value}")
    # R Pi^{-1} kehrt die beiden ersten Indizes zurück.
    right_pos = {v: i for i,v in enumerate(right)}
    perm = [right_pos[b,i,k] for i,b,k in left]
    indices = [(t, z) for t, rank in enumerate(ranks) for z in range(rank)]
    for h, row in enumerate(Rrows):
        aligned = [row[i] for i in perm]
        for j, col in enumerate(Lcols):
            value = sum(a*b for a,b in zip(aligned, col))
            if value != int(h == j):
                raise ArithmeticError(f"{path.name} Blockeintrag {indices[h],indices[j]}: "
                                      f"{value} statt {int(h == j)}")
    n1, n2 = ranks.count(1), ranks.count(2)
    print(f"{path.name}: r={r}, N={len(indices)}, p={len(indices)-6*m}; "
          f"Rang 1/2: {n1}/{n2}")
    print(f"  Tensor und LR=Pi: je {(6*m)**2} Einträge bestätigt; "
          f"R Pi^-1 L=I: {len(indices)**2} Einträge bestätigt.")
    print(f"  Blöcke nach (rho_t,rho_u): (1,1)={n1*n1}, (1,2)={n1*n2}, "
          f"(2,1)={n2*n1}, (2,2)={n2*n2}.")
    dim, _ = eliminate(slices)
    assert dim == 3*m-n2
    print(f"  Spann der Rang-eins-Matrizen aus beiden B-Zeilen: {dim} = 3m-l über Q.")
    rank, relation = eliminate(alternating, certificate=True)
    print(f"  Rang der alternierenden Vektoren über Q: {rank} von {n2}.")
    if relation is not None:
        terms2 = [t for t, rho in enumerate(ranks, 1) if rho == 2]
        print("  Nullrelation (JSON-Produkt ab 1, Koeffizient):",
              [(t, c) for t, c in zip(terms2, relation) if c])


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2] / "verfahren"
    for m in (5, 6, 7, 8):
        paths = sorted(root.glob(f"3x2x{m}-*-hk71.json"))
        if not paths:
            raise FileNotFoundError(f"HK71 für m={m}")
        for path in paths:
            check(path)
