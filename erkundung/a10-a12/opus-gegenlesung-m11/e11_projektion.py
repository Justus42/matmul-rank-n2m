"""Independent recount of the final finite step in chatgpt-e11-f2-letzter-datensatz.md 5:
no choice of the three active quadrics F1,F2,F3 lets the projected products span the
<2,2,3> targets. Own encoding. Python 3, standard library only.

Encoding. Inner space F_2^2 with variables v=(v1,v2). A binary linear form is its
coefficient vector in F_2^2. Left factor of a projected term: 2x2 matrix
(rows: outer forms X,Y; columns: inner), row X = coefficient vector of x, row Y of y.
Right factor: 2x3 matrix (rows: inner, columns: data forms j,k,i). The right value
at the inner argument w=J2 v is J(v) = r_j . (J2 v), so the coefficient vector of
J as a form in v is J2 r_j, and r_j = J2 coeff(J)."""
from itertools import product

FORMS = [(a, b) for a in (0, 1) for b in (0, 1)]          # linear forms in v, incl. 0
def mulpoly(f, g):  # product of two linear forms -> coefficients of v1^2, v1v2, v2^2
    return (f[0] & g[0], (f[0] & g[1]) ^ (f[1] & g[0]), f[1] & g[1])
def add(f, g): return (f[0] ^ g[0], f[1] ^ g[1])
def J2(f): return (f[1], f[0])
ZERO = (0, 0, 0)

def tensor(x, y, J, K, I):
    left = [x, y]                                   # left[o][e]
    right = [J2(J), J2(K), J2(I)]                   # right[d] = column d, entries by inner e'
    vec = []
    for o, e, e2, d in product(range(2), range(2), range(2), range(3)):
        vec.append(left[o][e] & right[d][e2])
    return tuple(vec)
def target(o, d):   # sum_e A[o,e] B[e,d]
    vec = []
    for oo, e, e2, dd in product(range(2), range(2), range(2), range(3)):
        vec.append(1 if (oo == o and dd == d and e == e2) else 0)
    return tuple(vec)

def rank(vecs):
    rows = [int("".join(map(str, v)), 2) for v in vecs]
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)

ALL = list(product(FORMS, repeat=5))
inactive = [t for t in ALL
            if mulpoly(t[0], t[2]) == ZERO and mulpoly(t[1], t[3]) == ZERO
            and mulpoly(add(t[0], t[1]), t[4]) == ZERO]
INACT = [tensor(*t) for t in inactive]
TARGETS = [target(o, d) for o in range(2) for d in range(3)]
print("inactive tuples", len(inactive), "span rank", rank(INACT),
      "with targets", rank(INACT + TARGETS))
quads = sorted({mulpoly(f, g) for f in FORMS for g in FORMS} - {ZERO})
print("nonzero split quadrics", len(quads))
survive, stats = 0, {}
for F in product(quads, repeat=3):
    act = [t for t in ALL if (mulpoly(t[0], t[2]), mulpoly(t[1], t[3]),
                              mulpoly(add(t[0], t[1]), t[4])) == F]
    rows = INACT + [tensor(*t) for t in act]
    r0, r1 = rank(rows), rank(rows + TARGETS)
    stats[(len(act), r0, r1 - r0)] = stats.get((len(act), r0, r1 - r0), 0) + 1
    if r0 == r1:
        survive += 1
print("triples", len(quads) ** 3, "patterns (active, rank, missing)", sorted(stats.items()))
print("surviving triples", survive)
