"""Binary seven-dimensional coefficient models V_H for h=7 with dim V_sat=8.

Normal form (report section 2): X = {(y, s) in A^5 x F2 : tau_k(y) = c_k s, k=1,2},
F_i(y, s) = y_i (i = 0..4), the rank-one maps e*phi with phi(y, s) = s for the
two basis points e of the plane E = ker(nu) in A.  The pencil T0 = <tau_1, tau_2>
is given by its column space M (column i of the pair: u_i | w_i << 3, u_i, w_i in A*).
Two pencil classes survive (normal.py): M = <1, 2, 32> (type I) and
M = <1, 2, 4, 8> (type II).  The seven classes of (M, nu, c) are those of ec.py.

Usage: models8.py [-fault=noc]  (noc: residual c dropped, counter-check only)
Coordinates: 16 bits, bit 3*i + j = (F_i x)_j, bit 15 = s.  Output in the
format of opus-14-8-siebener/models.py: name, number and outer points of the
rank-one maps, the seven maps as three 14-bit row forms on a basis of X, and
the allowed basis shifts F_i -> F_i + (rank-one map j) that keep the equations.
"""


def basis(xs):
    b = {}
    for x in xs:
        while x:
            i = x.bit_length() - 1
            if i in b:
                x ^= b[i]
            else:
                b[i] = x
                break
    return b


def ker(eq, n):
    b = basis(eq)
    out = []
    for i in range(n):
        if i in b:
            continue
        x = 1 << i
        for j in sorted(b):
            if (b[j] & x).bit_count() & 1:
                x |= 1 << j
        out.append(x)
    return out


def dot(x, y):
    return (x & y).bit_count() & 1


import sys

FAULT = next((a[7:] for a in sys.argv[1:] if a.startswith("-fault=")), "")


def model8(M, nu, c):
    if FAULT == "noc":  # counter-check only: drop the residual c
        c = 0
    cols = list(M) + [0] * (5 - len(M))
    eq = [sum(((m >> (3 * k + j)) & 1) << (3 * i + j)
              for i, m in enumerate(cols) for j in range(3)) ^ (((c >> k) & 1) << 15)
          for k in range(2)]
    E = [e for e in range(1, 8) if not dot(e, nu)]
    pts = (E[0], E[1])
    G = [[1 << (3 * i + j) for j in range(3)] for i in range(5)]
    G += [[(1 << 15) if p >> j & 1 else 0 for j in range(3)] for p in pts]
    # shifts b in E^5 with tau_k(b) = 0; coordinate (slot i, basis point j) at bit 2i+j
    cond = []
    for k in range(2):
        w = 0
        for i, m in enumerate(cols):
            u = (m >> (3 * k)) & 7
            for j, p in enumerate(pts):
                if dot(u, p):
                    w |= 1 << (2 * i + j)
        cond.append(w)
    shifts = [[(i, j) for i in range(5) for j in range(2) if s >> (2 * i + j) & 1]
              for s in ker(cond, 10)]
    return 16, eq, G, shifts, pts


def transform(m):
    n, eq, G, sh, pts = m
    X = ker(eq, n)
    assert len(X) == 14
    G = [[sum(dot(y, b) << i for i, b in enumerate(X)) for y in v] for v in G]
    return G, sh, pts


TYPE_I, TYPE_II = (1, 2, 32), (1, 2, 4, 8)
MODELS = [("I-1-0", model8(TYPE_I, 1, 0)), ("I-4-0", model8(TYPE_I, 4, 0)),
          ("I-4-2", model8(TYPE_I, 4, 2)), ("I-5-0", model8(TYPE_I, 5, 0)),
          ("II-1-0", model8(TYPE_II, 1, 0)), ("II-1-2", model8(TYPE_II, 1, 2)),
          ("II-2-0", model8(TYPE_II, 2, 0))]

if __name__ == "__main__":
    print(len(MODELS))
    for name, m in MODELS:
        G, sh, pts = transform(m)
        print(name, len(pts), *pts)
        print(*(x for g in G for x in g))
        print(len(sh))
        for s in sh:
            print(len(s), *(f"{i} {5 + j}" for i, j in s))
