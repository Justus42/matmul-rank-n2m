#!/usr/bin/env python3
"""S7-09: random test of the abstract form of (*) (erkundung/s7-02-restfall-m12.md 4.3,
erkundung/s7-06-zaehlung-k2.md section 2).  Exploration only, proves nothing.

Statement tested (pure linear algebra, no scheme involved): for vectors a1, a2 in F^r
(pointwise product) and subspaces J <= K' of F^r with a1*J <= K' and a2*J <= K',

    dim(K' + a1 K' + a2 K') + 3 dim J  <=  3 dim K' + dim{g in J : a1 g in J, a2 g in J}.

Usage: python3 -I erkundung/s7-09/stern_zufall.py [trials] [seed]
Small primes are used on purpose, so that a-points repeat and subspaces meet often.
"""
import random
import sys


def rref_basis(vecs, p):
    rows = [list(v) for v in vecs]
    basis, piv = [], []
    for v in rows:
        v = v[:]
        for b, c in zip(basis, piv):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % p for x, y in zip(v, b)]
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is None:
            continue
        inv = pow(v[nz], p - 2, p)
        v = [(x * inv) % p for x in v]
        for k, (b, c) in enumerate(zip(basis, piv)):
            if b[nz]:
                f = b[nz]
                basis[k] = [(x - f * y) % p for x, y in zip(b, v)]
        basis.append(v)
        piv.append(nz)
    return basis


def dim(vecs, p):
    return len(rref_basis(vecs, p))


def mul(a, v, p):
    return [(x * y) % p for x, y in zip(a, v)]


def preimage_in(J, a, p):
    """Basis of {g in span J : a*g in span J}: kernel of y -> a*(sum y_i J_i) mod J."""
    n = len(J)
    if n == 0:
        return []
    r = len(J[0])
    Jb = rref_basis(J, p)
    pivs = [next(i for i, x in enumerate(b) if x) for b in Jb]

    def reduce(v):
        v = v[:]
        for b, c in zip(Jb, pivs):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % p for x, y in zip(v, b)]
        return v

    cols = [reduce(mul(a, Jb[i], p)) for i in range(len(Jb))]
    # solve sum y_i cols_i = 0
    M = [[cols[i][t] for i in range(len(Jb))] for t in range(r)]
    # kernel of M (r x n)
    nc = len(Jb)
    A = [row[:] for row in M]
    pivc, rk = [], 0
    for c in range(nc):
        pr = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if pr is None:
            continue
        A[rk], A[pr] = A[pr], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        pivc.append(c)
        rk += 1
    free = [c for c in range(nc) if c not in pivc]
    ker = []
    for fcol in free:
        y = [0] * nc
        y[fcol] = 1
        for i, c in enumerate(pivc):
            y[c] = (-A[i][fcol]) % p
        ker.append([sum(y[i] * Jb[i][t] for i in range(nc)) % p for t in range(r)])
    return ker


def intersect(U, V, p, r):
    """Basis of span U ∩ span V."""
    if not U or not V:
        return []
    # solve sum x_i U_i = sum y_j V_j
    cols = U + [[(-x) % p for x in v] for v in V]
    n = len(cols)
    A = [[cols[i][t] for i in range(n)] for t in range(r)]
    pivc, rk = [], 0
    for c in range(n):
        pr = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if pr is None:
            continue
        A[rk], A[pr] = A[pr], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        pivc.append(c)
        rk += 1
    free = [c for c in range(n) if c not in pivc]
    out = []
    for fcol in free:
        z = [0] * n
        z[fcol] = 1
        for i, c in enumerate(pivc):
            z[c] = (-A[i][fcol]) % p
        out.append([sum(z[i] * U[i][t] for i in range(len(U))) % p for t in range(r)])
    return rref_basis(out, p)


def trial(rng):
    p = rng.choice([2, 3, 5, 7])
    r = rng.randint(4, 14)
    npts = rng.randint(1, r)
    pts = [(rng.randrange(p), rng.randrange(p)) for _ in range(npts)]
    idx = [rng.randrange(npts) for _ in range(r)]
    a1 = [pts[i][0] for i in idx]
    a2 = [pts[i][1] for i in idx]
    # J: random, sometimes built as v*P_d style to get large f0(N)
    if rng.random() < 0.5:
        J = [[rng.randrange(p) for _ in range(r)] for _ in range(rng.randint(1, r // 2 + 1))]
    else:
        gens = [[rng.randrange(p) for _ in range(r)] for _ in range(rng.randint(1, 3))]
        J = []
        for g in gens:
            J += [g, mul(a1, g, p), mul(a2, g, p)]
            if rng.random() < 0.5:
                J += [mul(a1, mul(a1, g, p), p), mul(a1, mul(a2, g, p), p), mul(a2, mul(a2, g, p), p)]
    J = rref_basis(J, p)
    Kp = J + [mul(a1, v, p) for v in J] + [mul(a2, v, p) for v in J]
    Kp += [[rng.randrange(p) for _ in range(r)] for _ in range(rng.randint(0, 3))]
    Kp = rref_basis(Kp, p)
    Kpp = Kp + [mul(a1, v, p) for v in Kp] + [mul(a2, v, p) for v in Kp]
    dKpp = dim(Kpp, p)
    N1 = preimage_in(J, a1, p)
    N2 = preimage_in(J, a2, p)
    dN = len(intersect(N1, N2, p, r)) if N1 and N2 else 0
    lhs = dKpp + 3 * len(J)
    rhs = 3 * len(Kp) + dN
    return p, r, len(J), len(Kp), dN, dKpp, lhs <= rhs, lhs == rhs


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261129
    rng = random.Random(seed)
    ok = tight = 0
    for _ in range(trials):
        p, r, dJ, dKp, dN, dKpp, holds, eq = trial(rng)
        if not holds:
            print("VIOLATION", p, r, dJ, dKp, dN, dKpp)
        ok += holds
        tight += eq
    print(f"seed {seed}, trials {trials}: (*) holds in {ok}, with equality in {tight}")


if __name__ == "__main__":
    main()
