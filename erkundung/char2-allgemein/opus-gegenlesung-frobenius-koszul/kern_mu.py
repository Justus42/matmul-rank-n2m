# Independent check of the kernel claim for mu : T (x) P1 -> J (x) P2.
# Pure linear algebra over a prime field GF(p), coordinatewise products in F^r.
# Checks on random instances (with planted H):
#   (a) mu(T (x) P1) lies in ker(eval : J (x) P2 -> F^r),
#   (b) dim ker mu == dim H, H = {h in J : a1 h, a2 h in J},
#   (c) dim J P2 <= 6m - 3 rho + n, rho = dim T.
import random, sys

def rref_rank(rows, p):
    rows = [list(r) for r in rows]
    rank, ncol = 0, (len(rows[0]) if rows else 0)
    for c in range(ncol):
        piv = next((i for i in range(rank, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c], p - 2, p)
        rows[rank] = [x * inv % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank, rows[:rank]

def nullspace(cols, nvars, p):
    # cols: list of nvars column vectors (length N); return basis of {x : sum x_i col_i = 0}
    N = len(cols[0])
    A = [[cols[j][i] for j in range(nvars)] for i in range(N)]
    rank, R = rref_rank(A, p)
    pivots = []
    for row in R:
        pivots.append(next(c for c in range(nvars) if row[c] % p))
    free = [c for c in range(nvars) if c not in pivots]
    basis = []
    for f in free:
        x = [0] * nvars; x[f] = 1
        for row, pc in zip(R, pivots):
            x[pc] = (-row[f]) % p
        basis.append(x)
    return basis

def mul(u, v, p): return [x * y % p for x, y in zip(u, v)]
def lin(cs, vs, p, r):
    out = [0] * r
    for c, v in zip(cs, vs):
        if c:
            out = [(o + c * x) % p for o, x in zip(out, v)]
    return out

def instance(p, r, m, nh, seed):
    rnd = random.Random(seed)
    a = [[1] * r, [rnd.randrange(p) for _ in range(r)], [rnd.randrange(p) for _ in range(r)]]
    gens = []
    for _ in range(nh):
        h = [rnd.randrange(p) for _ in range(r)]
        gens += [h, mul(a[1], h, p), mul(a[2], h, p)]
    while True:
        cand = gens + [[rnd.randrange(p) for _ in range(r)] for _ in range(max(0, m - len(gens)))]
        rk, _ = rref_rank(cand, p)
        if rk == len(cand): return a, cand[:]
        gens = gens[:-3] if len(gens) >= 3 else gens

def check(p, r, m, nh, seed):
    a, J = instance(p, r, m, nh, seed)
    m = len(J)
    # H: coefficients y with a1 Jy, a2 Jy in J  <=> exist z1,z2 with a_i Jy = J z_i
    cols = [lin([1 if k == j else 0 for k in range(m)], J, p, r) for j in range(m)]
    # unknowns (y, z1, z2): a1*J y - J z1 = 0, a2*J y - J z2 = 0
    big = []
    for j in range(m):
        big.append(mul(a[1], J[j], p) + mul(a[2], J[j], p))
    for j in range(m):
        big.append([(-x) % p for x in J[j]] + [0] * r)
    for j in range(m):
        big.append([0] * r + [(-x) % p for x in J[j]])
    NH = nullspace(big, 3 * m, p)
    n = rref_rank([v[:m] for v in NH], p)[0] if NH else 0
    # T = {(y0,y1,y2) : sum a_i J y_i = 0}
    Tcols = [mul(a[i], J[j], p) for i in range(3) for j in range(m)]
    T = nullspace(Tcols, 3 * m, p)
    rho = len(T)
    # J (x) P2: monomials X_iX_j (i<=j), index 6; coordinates (mono, j) -> 6m vector
    monos = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    mid = {mo: k for k, mo in enumerate(monos)}
    def mu(t, i):  # t in T (3m vector: t[k*m + j] = coeff of J_j in slot X_k), times X_i
        v = [0] * (6 * m)
        for k in range(3):
            mo = mid[tuple(sorted((i, k)))]
            for j in range(m):
                v[mo * m + j] = (v[mo * m + j] + t[k * m + j]) % p
        return v
    images = [mu(t, i) for t in T for i in range(3)]
    rank_mu = rref_rank(images, p)[0] if images else 0
    ker_mu = 3 * rho - rank_mu
    # eval: J (x) P2 -> F^r
    def ev(v):
        out = [0] * r
        for (i, k), mo in mid.items():
            w = mul(a[i], a[k], p)
            for j in range(m):
                c = v[mo * m + j]
                if c: out = [(o + c * x) % p for o, x in zip(out, mul(w, J[j], p))]
        return out
    assert all(not any(ev(v)) for v in images), "mu image not in ker eval"
    evcols = []
    for (i, k), mo in mid.items():
        for j in range(m):
            evcols.append(mul(mul(a[i], a[k], p), J[j], p))
    dimJP2 = rref_rank(evcols, p)[0]
    assert ker_mu == n, (ker_mu, n)
    assert dimJP2 <= 6 * m - 3 * rho + n
    return (p, r, m, n, rho, ker_mu, dimJP2, 6 * m - 3 * rho + n)

if __name__ == "__main__":
    cnt = 0
    for p in (2, 3, 5):
        for seed in range(40):
            rnd = random.Random(1000 * p + seed)
            r = rnd.randrange(8, 22); m = rnd.randrange(3, min(r, 12)); nh = rnd.randrange(0, 3)
            res = check(p, r, m, nh, seed)
            cnt += 1
            if seed < 3: print("p r m n rho kermu dimJP2 bound", *res)
    print("instances", cnt, "all passed: ker mu == n, im mu in ker eval, dim JP2 <= 6m-3rho+n")
