#!/usr/bin/env python3
"""S7-06: repeatable check of the Koszul count for K'' (S7-02, section 4.3).

Pure linear algebra over GF(p), exact, no dependencies.

Setting (as in the chain, section 1.4): vectors in K^r with pointwise product,
a_1, a_2 in K^r, J = span(q_1..q_m) (independent), K' a subspace with
J + a_1 J + a_2 J <= K', K'' := K' + a_1 K' + a_2 K'.
N_J := {g in J : a_1 g in J and a_2 g in J}   (= f_0(N) by K-21 (c)).

Claims checked on every instance:
  (k1) kappa(J^3) <= K'^3                 kappa(h) = (a1 h01 + a2 h02, -h01 + a2 h12, -h02 - a1 h12)
  (k2) sigma(kappa(h)) = 0                sigma(x0,x1,x2) = x0 + a1 x1 + a2 x2
  (k3) dim kappa(J^3) = 3m - dim N_J
  (k4) dim K'' <= 3 dim K' - 3m + dim N_J
If K' = J + a_1 J + a_2 J, also the form of S7-03 section 4:
  psi : J^3 -> K^r / K', (x,y,z) -> [a1^2 x + a1 a2 y + a2^2 z], im psi = K''/K'
  (p1) (j1, j2, 0) and (0, j1, j2) lie in ker psi for (j0,j1,j2) in J^3_0
  (p2) these span a space of dimension 2 dim J^3_0 - dim N_J
  (p3) rank psi = dim K'' - dim K'

Part B: arithmetic of the equality family m = 5k+2, r = 24k+10.
"""
import random
import sys

P = 1000003
SEED = 20261129


def inv(x):
    return pow(x, P - 2, P)


def mul(u, v):
    return [(x * y) % P for x, y in zip(u, v)]


def add(u, v):
    return [(x + y) % P for x, y in zip(u, v)]


def neg(u):
    return [(-x) % P for x in u]


def scal(c, u):
    return [(c * x) % P for x in u]


def rref(vecs):
    """Row-reduced basis (list of (pivot, row)) of span(vecs)."""
    rows = []
    for v in vecs:
        v = list(v)
        for piv, row in rows:
            if v[piv]:
                c = v[piv]
                v = [(x - c * y) % P for x, y in zip(v, row)]
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is None:
            continue
        c = inv(v[nz])
        v = [(x * c) % P for x in v]
        new = []
        for piv, row in rows:
            if row[nz]:
                d = row[nz]
                row = [(x - d * y) % P for x, y in zip(row, v)]
            new.append((piv, row))
        new.append((nz, v))
        rows = new
    return rows


def rank(vecs):
    return len(rref(vecs))


def in_span(basis, v):
    v = list(v)
    for piv, row in basis:
        if v[piv]:
            c = v[piv]
            v = [(x - c * y) % P for x, y in zip(v, row)]
    return not any(v)


def nullspace(cols):
    """Kernel of the matrix whose columns are `cols` (each a list of length n)."""
    k = len(cols)
    n = len(cols[0])
    # rows of the augmented system: transpose to rows of the matrix
    A = [[cols[j][i] for j in range(k)] for i in range(n)]
    piv_cols = []
    r = 0
    for c in range(k):
        pr = next((i for i in range(r, n) if A[i][c]), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = inv(A[r][c])
        A[r] = [(x * iv) % P for x in A[r]]
        for i in range(n):
            if i != r and A[i][c]:
                d = A[i][c]
                A[i] = [(x - d * y) % P for x, y in zip(A[i], A[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(k) if c not in piv_cols]
    basis = []
    for f in free:
        x = [0] * k
        x[f] = 1
        for i, c in enumerate(piv_cols):
            x[c] = (-A[i][f]) % P
        basis.append(x)
    return basis


def comb(coeffs, vecs, r):
    out = [0] * r
    for c, v in zip(coeffs, vecs):
        if c:
            out = [(x + c * y) % P for x, y in zip(out, v)]
    return out


def mono_vecs(a1, a2, d):
    """All monomials a1^i a2^j with i + j <= d, as vectors in K^r."""
    r = len(a1)
    out = []
    for tot in range(d + 1):
        for i in range(tot + 1):
            j = tot - i
            out.append([(pow(a1[t], i, P) * pow(a2[t], j, P)) % P for t in range(r)])
    return out


def times_P(v, a1, a2, d):
    return [mul(v, mo) for mo in mono_vecs(a1, a2, d)]


def check(name, a1, a2, Q, extra=(), out=print):
    r = len(a1)
    m = len(Q)
    assert rank(Q) == m, "q_k must be independent"
    Jb = rref(Q)
    Kp_gen = list(Q) + [mul(a1, q) for q in Q] + [mul(a2, q) for q in Q] + list(extra)
    Kpb = rref(Kp_gen)
    Kp = [row for _, row in Kpb]
    dimKp = len(Kp)
    Kpp_gen = Kp + [mul(a1, x) for x in Kp] + [mul(a2, x) for x in Kp]
    dimKpp = rank(Kpp_gen)
    # N_J: y with a1*Qy in J and a2*Qy in J. Unknowns (y, z1, z2), columns of
    # [[a1 Q, -Q, 0], [a2 Q, 0, -Q]] stacked to length 2r.
    cols = []
    for q in Q:
        cols.append(mul(a1, q) + mul(a2, q))
    for q in Q:
        cols.append(neg(q) + [0] * r)
    for q in Q:
        cols.append([0] * r + neg(q))
    ns = nullspace(cols)
    NJ = [comb(x[:m], Q, r) for x in ns]
    dimN = rank(NJ)
    # sanity of N_J
    assert all(in_span(Jb, mul(a1, g)) and in_span(Jb, mul(a2, g)) for g in NJ)
    # kappa on a basis of J^3
    zero = [0] * r
    kap = []
    k1 = True
    k2 = True
    for slot in range(3):
        for q in Q:
            h = [zero, zero, zero]
            h[slot] = q
            h01, h02, h12 = h
            x0 = add(mul(a1, h01), mul(a2, h02))
            x1 = add(neg(h01), mul(a2, h12))
            x2 = add(neg(h02), neg(mul(a1, h12)))
            k1 = k1 and all(in_span(Kpb, x) for x in (x0, x1, x2))
            s = add(add(x0, mul(a1, x1)), mul(a2, x2))
            k2 = k2 and not any(s)
            kap.append(x0 + x1 + x2)
    dimkap = rank(kap)
    k3 = dimkap == 3 * m - dimN
    bound = 3 * dimKp - 3 * m + dimN
    k4 = dimKpp <= bound
    res = dict(name=name, m=m, r=r, dimJ=m, dimKp=dimKp, dimN=dimN, dimKpp=dimKpp,
               bound=bound, k1=k1, k2=k2, k3=k3, k4=k4)
    if not extra:
        # J^3_0 = kernel of (j0,j1,j2) -> j0 + a1 j1 + a2 j2 on J^3
        cols = [q for q in Q] + [mul(a1, q) for q in Q] + [mul(a2, q) for q in Q]
        ns = nullspace(cols)
        J30 = [(comb(x[:m], Q, r), comb(x[m:2 * m], Q, r), comb(x[2 * m:], Q, r)) for x in ns]
        dimJ30 = len(J30)
        assert dimJ30 == 3 * m - dimKp

        def psi(x, y, z):
            return add(add(mul(mul(a1, a1), x), mul(mul(a1, a2), y)), mul(mul(a2, a2), z))

        kv = []
        p1 = True
        for j0, j1, j2 in J30:
            for trip in ((j1, j2, zero), (zero, j1, j2)):
                p1 = p1 and in_span(Kpb, psi(*trip))
                kv.append(trip[0] + trip[1] + trip[2])
        dimkv = rank(kv)
        p2 = dimkv == 2 * dimJ30 - dimN
        # rank psi on J^3, modulo K'
        img = Kp + [psi(*(q if s == i else zero for i in range(3))) for s in range(3) for q in Q]
        rkpsi = rank(img) - dimKp
        p3 = rkpsi == dimKpp - dimKp
        res.update(dimJ30=dimJ30, kerpsi_lower=dimkv, rkpsi=rkpsi, p1=p1, p2=p2, p3=p3)
    out(res)
    return res


def rnd(r, rng):
    return [rng.randrange(P) for _ in range(r)]


def conic_points(n, rng):
    """n distinct points on a1^2 + a2^2 = 1 (rational parametrisation)."""
    pts = []
    seen = set()
    while len(pts) < n:
        s = rng.randrange(P)
        d = (1 + s * s) % P
        if d == 0:
            continue
        di = inv(d)
        pt = ((2 * s * di) % P, ((1 - s * s) * di) % P)
        if pt not in seen:
            seen.add(pt)
            pts.append(pt)
    return pts


def main():
    rng = random.Random(SEED)
    print(f"p = {P}, seed = {SEED}")
    print("== Part A: instances ==")
    allres = []
    # A1: generic random J
    for (m, r) in [(3, 20), (4, 10), (5, 30), (7, 34), (12, 58)]:
        a1, a2 = rnd(r, rng), rnd(r, rng)
        Q = [rnd(r, rng) for _ in range(m)]
        allres.append(check(f"generic m={m} r={r}", a1, a2, Q))
    # A2: generic random J and K' larger than J + a1 J + a2 J
    a1, a2 = rnd(40, rng), rnd(40, rng)
    Q = [rnd(40, rng) for _ in range(5)]
    allres.append(check("generic m=5 r=40, K' with 4 extra vectors", a1, a2, Q,
                        extra=[rnd(40, rng) for _ in range(4)]))
    # A3: shape of K-28 (e = 3), m = 7, r = 34: J = w P_2 + K u
    r = 34
    a1, a2 = rnd(r, rng), rnd(r, rng)
    w, u = rnd(r, rng), rnd(r, rng)
    Q = times_P(w, a1, a2, 2) + [u]
    allres.append(check("shape e=3 (K-28) m=7 r=34", a1, a2, Q))
    # A4: shape of K-30 (e = 2), m = 7, r = 34: supp w on a conic, J = w P_2 + K u1 + K u2
    pts = conic_points(20, rng)
    a1 = [p[0] for p in pts] + rnd(14, rng)
    a2 = [p[1] for p in pts] + rnd(14, rng)
    w = rnd(20, rng) + [0] * 14
    wP2 = times_P(w, a1, a2, 2)
    assert rank(wP2) == 5
    Q = [row for _, row in rref(wP2)] + [rnd(r, rng), rnd(r, rng)]
    allres.append(check("shape e=2 (K-30) m=7 r=34", a1, a2, Q))
    # A5: structured, m = 12, r = 58: J = w1 P_2 + w2 P_2 (so dim N_J >= 6)
    r = 58
    a1, a2 = rnd(r, rng), rnd(r, rng)
    w1, w2 = rnd(r, rng), rnd(r, rng)
    Q = times_P(w1, a1, a2, 2) + times_P(w2, a1, a2, 2)
    allres.append(check("structured m=12 r=58, J = w1 P2 + w2 P2", a1, a2, Q))
    # A6: structured, m = 12, r = 58: J = w P_3 + 2 random (dim N_J >= 6)
    w = rnd(r, rng)
    Q = times_P(w, a1, a2, 3) + [rnd(r, rng), rnd(r, rng)]
    allres.append(check("structured m=12 r=58, J = w P3 + 2 random", a1, a2, Q))
    # A7: structured, m = 12, r = 58, few distinct a-points (fibres of size 2)
    base1, base2 = rnd(29, rng), rnd(29, rng)
    a1, a2 = base1 + base1, base2 + base2
    w1, w2 = rnd(r, rng), rnd(r, rng)
    Q = times_P(w1, a1, a2, 2) + times_P(w2, a1, a2, 2)
    allres.append(check("structured m=12 r=58, 29 a-points, J = w1 P2 + w2 P2", a1, a2, Q))
    ok = all(all(v for k, v in x.items() if k in ("k1", "k2", "k3", "k4", "p1", "p2", "p3"))
             for x in allres)
    print("all checks true:", ok)

    print("== Part B: equality family m = 5k+2, r = 24k+10 (residual case values) ==")
    print(f"{'k':>3} {'m':>4} {'r':>5} {'dimK1':>6} {'dimN':>5} {'3m-dimN':>8} {'upper':>6} {'lower':>6} {'3m':>5}")
    okB = True
    for k in range(1, 11):
        m, r = 5 * k + 2, 24 * k + 10
        assert 5 * r == 24 * m + 2
        dimK1 = r - 3 * m          # (T3)
        dimN = 3 * k               # residual case, = 3(m-2)/5
        upper = 3 * dimK1 - (3 * m - dimN)
        lower = r - dimK1          # K-24
        okB = okB and upper == lower == 3 * m
        print(f"{k:>3} {m:>4} {r:>5} {dimK1:>6} {dimN:>5} {3 * m - dimN:>8} {upper:>6} {lower:>6} {3 * m:>5}")
    print("upper == lower == 3m for k = 1..10:", okB)
    return 0 if (ok and okB) else 1


if __name__ == "__main__":
    sys.exit(main())
