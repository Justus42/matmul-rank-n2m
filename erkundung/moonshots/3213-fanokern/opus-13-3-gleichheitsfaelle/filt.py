# Außerhalb der Stufen, ungeprüft, kein Status.
"""Filters on the colour-2 data (R_j, v_j) of the equality colour, w pure dimensions, Ŵ_2 = F_2^8.

(F-B) the eight tensors R_j (x) v_j are independent (B_2 is a basis part),
(N1)  r_i in W_2, r_i != 0, (A/P_i) (x) r_i inside B_2 + P_i (x) Ŵ_2, r_1, r_2 independent,
(Rado) with  Q = (A (x) Ŵ_2)/B_2  (16-dim), V_P = image of P (x) Ŵ_2, U = image of A (x) r_1 + A (x) r_2:
       the images of A (x) r_i are independent (dimension t_1 + t_2 of U), t_i <= m_{P_i},
       and for every set T of points
       dim(sum_{P in T} V_P + U) - dim U >= sum_{P in T} m'_P,   m'_P = m_P - t_i at P = P_i.
       This is Rado's theorem: it is equivalent to the existence of the spaces Y_P
       (dim m_P, Y_{P_i} containing the image of A (x) r_i) with
       A (x) Ŵ_2 = B_2 (+) sum_P P (x) Y_P.
(card) m_P + #{j : R_j = P} <= 8 and the line sums <= 16.
"""
from functools import lru_cache

PTS = range(1, 8)
LINES = [frozenset(P for P in PTS if bin(f & P).count("1") % 2 == 0) for f in range(1, 8)]


def par(x):
    return bin(x).count("1") & 1


def reduce(basis, v):
    for p, b in basis:
        if v >> p & 1:
            v ^= b
    return v


def add(basis, v):
    v = reduce(basis, v)
    if not v:
        return False
    p = v.bit_length() - 1
    for k, (q, c) in enumerate(basis):
        if c >> p & 1:
            basis[k] = (q, c ^ v)
    basis.append((p, v))
    return True


def tens(P, v):
    """P (x) v in A (x) F_2^8, bit a*8 + x."""
    out = 0
    for a in range(3):
        if P >> a & 1:
            out |= v << (8 * a)
    return out


def quot(P):
    fs = [f for f in range(1, 8) if par(f & P) == 0]
    f1 = fs[0]
    f2 = next(f for f in fs if f != f1)
    return lambda R: (par(f1 & R), par(f2 & R))


def NP(P, R, V, w):
    q = quot(P)
    B = []
    for Rj, vj in zip(R, V):
        a1, a2 = q(Rj)
        g = (vj if a1 else 0) | ((vj << 8) if a2 else 0)
        if g:
            add(B, g)
    return [r for r in range(1, 1 << w) if reduce(B, r) == 0 and reduce(B, r << 8) == 0]


def colour2_ok(R, V):
    B = []
    for Rj, vj in zip(R, V):
        if not add(B, tens(Rj, vj)):
            return None
    return B


def rado_data(B2, pp, r):
    caseA = pp[0] != pp[1]
    """Return (t, f) with t[i] = dim image of A (x) r_i, f[T] = dim(sum V_P + U) - dim U,
    or None if the images of A (x) r_1, A (x) r_2 are dependent."""
    U = list(B2)
    t = []
    for i, ri in enumerate(r):
        k = 0
        for a in (1, 2, 4):
            if add(U, tens(a, ri)):
                k += 1
        t.append(k)
    # independence of the two images: dim U' = t1 + t2 holds by construction of sequential adding
    # only if each image alone has dimension t_i; check image of A (x) r_2 alone
    if caseA:
        U2 = list(B2)
        k2 = sum(1 for a in (1, 2, 4) if add(U2, tens(a, r[1])))
        if k2 != t[1]:
            return None
    dimU = len(U) - len(B2)
    VP = {P: [tens(P, 1 << x) for x in range(8)] for P in PTS}
    f = {}
    for T in range(1, 128):
        S = list(U)
        for P in PTS:
            if T >> (P - 1) & 1:
                for g in VP[P]:
                    add(S, g)
        f[T] = len(S) - len(B2) - dimU
    return t, f


def card_ok(R, m):
    if any(m[P] + R.count(P) > 8 for P in PTS):
        return False
    return all(sum(m[P] for P in L) + sum(R.count(P) for P in L) <= 16 for L in LINES)


def rado_ok(t, f, m, pp):
    mm = dict(m)
    for i, P in enumerate(pp if pp[0] != pp[1] else pp[:1]):
        mm[P] -= t[i] if pp[0] != pp[1] else sum(t)
    if any(v < 0 for v in mm.values()):
        return False
    for T in range(1, 128):
        if f[T] < sum(mm[P] for P in PTS if T >> (P - 1) & 1):
            return False
    return True


def r_choices(pp, R, V, w):
    if pp[0] != pp[1]:
        N1 = NP(pp[0], R, V, w)
        if not N1:
            return []
        N2 = NP(pp[1], R, V, w)
        return [(a, b) for a in N1 for b in N2 if a != b]
    N = NP(pp[0], R, V, w)
    return [(a, b) for a in N for b in N if a < b]


def survivors(pp, items, Sm, w):
    """items: iterable of (R, V); Sm: list of (S, m).  Returns list of (S, R, V, r)."""
    out = []
    for R, V in items:
        rc = r_choices(pp, R, V, w)
        if not rc:
            continue
        B2 = colour2_ok(R, V)
        if B2 is None:
            continue
        data = []
        for r in rc:
            d = rado_data(B2, pp, list(r))
            if d is not None:
                data.append((r, d))
        if not data:
            continue
        for S, m in Sm:
            if not card_ok(R, m):
                continue
            for r, (t, f) in data:
                if rado_ok(t, f, m, pp):
                    out.append((S, R, V, r))
                    break
    return out
