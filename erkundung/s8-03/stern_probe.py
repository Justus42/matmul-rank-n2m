#!/usr/bin/env python3
"""S8-03: random probe of two pieces of general linear algebra used on the path
(not a proof, only a plausibility check of the hand proofs in the report).

Setting: K = GF(p), r indices, diagonal vectors a1, a2 in K^r (acting by
componentwise product), a subspace J of K^r, K' a subspace with
J + a1 J + a2 J <= K', K'' := K' + a1 K' + a2 K',
N0 := {j in J : a1 j in J, a2 j in J},  S0 := {n in N0 : a1 n in N0, a2 n in N0}.
Checked:
 (STAR)  dim K'' + 3 dim J <= 3 dim K' + dim N0
 (DELTA) dim delta(N0^3) = 3 dim N0 - dim S0, delta(N0^3) <= J^3_0 (relation space of J)
 (EQ)    if K' = J + a1 J + a2 J then dim J^3_0 = 3 dim J - dim K'
Exact arithmetic mod p, no dependencies.
"""
import random, sys
P = 10007

def rank(rows):
    M = [list(r) for r in rows if any(r)]
    rk, col, n = 0, 0, (len(M[0]) if M else 0)
    while rk < len(M) and col < n:
        piv = next((i for i in range(rk, len(M)) if M[i][col] % P), None)
        if piv is None:
            col += 1; continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], P - 2, P)
        M[rk] = [x * inv % P for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % P:
                f = M[i][col]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[rk])]
        rk += 1; col += 1
    return rk

def basis(rows):
    out = []
    for v in rows:
        if rank(out + [v]) > len(out):
            out.append(v)
    return out

def mul(a, v): return [x * y % P for x, y in zip(a, v)]

def kernel(cols_rows, n):
    """kernel of the linear map given by rows (list of output-coordinate rows over n inputs)"""
    # Solve M x = 0 where M rows = cols_rows (each row length n)
    M = [list(r) for r in cols_rows]
    piv_cols, rk = [], 0
    for col in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % P), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], P - 2, P)
        M[rk] = [x * inv % P for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % P:
                f = M[i][col]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[rk])]
        piv_cols.append(col); rk += 1
    free = [c for c in range(n) if c not in piv_cols]
    ker = []
    for fc in free:
        x = [0] * n; x[fc] = 1
        for i, pc in enumerate(piv_cols):
            x[pc] = (-M[i][fc]) % P
        ker.append(x)
    return ker

def intersect_pull(Bsub, target_rows, a, r):
    """{x in span(Bsub): a*x in span(target)} as list of vectors"""
    # coefficients c (len Bsub) and d (len target): sum c_i a*B_i - sum d_j T_j = 0
    n1, n2 = len(Bsub), len(target_rows)
    rows = []
    for t in range(r):
        rows.append([mul(a, B)[t] for B in Bsub] + [(-T[t]) % P for T in target_rows])
    ker = kernel(rows, n1 + n2)
    return [[sum(k[i] * Bsub[i][t] for i in range(n1)) % P for t in range(r)] for k in ker]

def sub_N(J, a1, a2, r):
    X1 = basis(intersect_pull(J, J, a1, r))
    if not X1: return []
    return basis(intersect_pull(X1, J, a2, r))

def trial(rng):
    r = rng.randint(14, 30)
    npts = rng.randint(2, r)
    pts = [(rng.randrange(P), rng.randrange(P)) for _ in range(npts)]
    xi = [pts[rng.randrange(npts)] for _ in range(r)]
    a1 = [x[0] for x in xi]; a2 = [x[1] for x in xi]
    # structured J: V0*P2 + random extra
    dv = rng.randint(0, 3)
    V0 = [[rng.randrange(P) if rng.random() < 0.7 else 0 for _ in range(r)] for _ in range(dv)]
    gens = []
    for v in V0:
        for (i, j) in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            w = v
            for _ in range(i): w = mul(a1, w)
            for _ in range(j): w = mul(a2, w)
            gens.append(w)
    for _ in range(rng.randint(0, 4)):
        gens.append([rng.randrange(P) for _ in range(r)])
    J = basis(gens)
    if not J: return None
    Kp0 = basis(J + [mul(a1, j) for j in J] + [mul(a2, j) for j in J])
    extra = [[rng.randrange(P) for _ in range(r)] for _ in range(rng.choice([0, 0, 1, 2]))]
    Kp = basis(Kp0 + extra)
    Kpp = basis(Kp + [mul(a1, x) for x in Kp] + [mul(a2, x) for x in Kp])
    N0 = sub_N(J, a1, a2, r)
    S0 = sub_N(N0, a1, a2, r) if N0 else []
    dJ, dKp, dKpp, dN, dS = len(J), len(Kp), len(Kpp), len(N0), len(S0)
    star = dKpp + 3 * dJ <= 3 * dKp + dN
    # delta(N0^3) as vectors in K^{3r}
    D = []
    for n in N0:
        D.append(mul(a1, n) + [(-x) % P for x in n] + [0] * r)          # n01
        D.append(mul(a2, n) + [0] * r + [(-x) % P for x in n])          # n02
        D.append([0] * r + mul(a2, n) + [(-x) % P for x in mul(a1, n)])  # n12
    ddelta = rank(D) if D else 0
    delta_ok = ddelta == 3 * dN - dS
    # J^3_0 dimension: kernel of J^3 -> K^r
    rows = [[J[i][t] for i in range(dJ)] + [mul(a1, J[i])[t] for i in range(dJ)]
            + [mul(a2, J[i])[t] for i in range(dJ)] for t in range(r)]
    dJ30 = len(kernel(rows, 3 * dJ))
    eq_ok = (dJ30 == 3 * dJ - len(Kp0))
    # delta(N0^3) <= J^3_0: every delta vector has components in J and syzygy sum 0
    incl = True
    for d in D:
        c0, c1, c2 = d[:r], d[r:2*r], d[2*r:]
        s = [(x + y + z) % P for x, y, z in zip(c0, mul(a1, c1), mul(a2, c2))]
        incl &= not any(s)
        for c in (c0, c1, c2):
            incl &= rank(J + [c]) == dJ
    return star, delta_ok, eq_ok, incl, (r, dJ, dKp, dKpp, dN, dS, ddelta, dJ30)

def main():
    rng = random.Random(20261129)
    n = 0; bad = 0; tight = 0; withN = 0
    for _ in range(400):
        res = trial(rng)
        if res is None: continue
        star, dok, eok, incl, data = res
        n += 1
        if not (star and dok and eok and incl):
            bad += 1; print("FAIL", data, star, dok, eok, incl)
        r, dJ, dKp, dKpp, dN, dS, dd, dJ30 = data
        if dN > 0: withN += 1
        if dKpp + 3 * dJ == 3 * dKp + dN: tight += 1
    print(f"trials: {n}, with N0 != 0: {withN}, (STAR) tight: {tight}, failures: {bad}")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
