#!/usr/bin/env python3
"""S10-06: numerical cross-check of the Z_2 bound and the identities of
section 2 of the report on actual algorithms for <4,2,m>.

Exact arithmetic over GF(p), p = 2^31 - 1.  No dependencies.  Written for
S10-06 (does not reuse erkundung/s10-01/gegenprobe.py).

Algorithms: verfahren/4x2x4-r26-s001.json (m = 4, r = 26), the schoolbook
algorithm (r = 8m), and direct sums along the columns of B
(e.g. 26 + 8 = 34 for m = 5).  Each is transformed by random S in GL_4,
T in GL_2 and scaled to (SC).  Length 6m + 1 does not occur (no such
algorithm is known for m = 5, none exists for m = 4 by B-034), so this only
checks statements that hold for every length.
"""
import json, os, random, sys

P = 2147483647


def inv(x):
    return pow(x % P, P - 2, P)


def rref(rows, ncols):
    """Row-reduce a list of rows (lists mod P). Returns (reduced rows, pivots)."""
    M = [list(r) for r in rows]
    piv = []
    rI = 0
    for c in range(ncols):
        p = None
        for i in range(rI, len(M)):
            if M[i][c] % P:
                p = i
                break
        if p is None:
            continue
        M[rI], M[p] = M[p], M[rI]
        iv = inv(M[rI][c])
        M[rI] = [(x * iv) % P for x in M[rI]]
        for i in range(len(M)):
            if i != rI and M[i][c] % P:
                f = M[i][c]
                M[i] = [(a - f * b) % P for a, b in zip(M[i], M[rI])]
        piv.append(c)
        rI += 1
        if rI == len(M):
            break
    return M[:rI], piv


def rank(vecs, n):
    if not vecs:
        return 0
    return len(rref(vecs, n)[0])


def basis(vecs, n):
    return rref(vecs, n)[0] if vecs else []


def nullspace(rows, ncols):
    """Basis of {x : rows . x = 0}."""
    R, piv = rref(rows, ncols) if rows else ([], [])
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for i, pc in enumerate(piv):
            x[pc] = (-R[i][f]) % P
        out.append(x)
    return out


def mul(x, y):
    return [(a * b) % P for a, b in zip(x, y)]


def add(*vs):
    return [sum(c) % P for c in zip(*vs)]


def scal(c, v):
    return [(c * a) % P for a in v]


def in_span(v, B, n):
    return rank(B + [v], n) == rank(B, n)


def intersect(A, B, n):
    """Basis of span(A) cap span(B)."""
    if not A or not B:
        return []
    # solve sum x_i A_i = sum y_j B_j
    cols = A + [scal(P - 1, b) for b in B]
    # matrix with columns = cols : rows indexed by coordinate
    rows = [[c[t] for c in cols] for t in range(n)]
    ns = nullspace(rows, len(cols))
    out = [add(*[scal(x[i], A[i]) for i in range(len(A))]) for x in ns]
    return basis(out, n)


def preimage_in(sub, mult, B, n):
    """{v in span(sub) : mult*v in span(B)} as a basis."""
    if not sub:
        return []
    # v = sum x_i sub_i ; mult*v - sum y_j B_j = 0
    cols = [mul(mult, s) for s in sub] + [scal(P - 1, b) for b in B]
    rows = [[c[t] for c in cols] for t in range(n)]
    ns = nullspace(rows, len(cols))
    out = [add(*[scal(x[i], sub[i]) for i in range(len(sub))]) for x in ns]
    return basis(out, n) if out else []


# ---------------------------------------------------------------- algorithms

def load_json(path):
    d = json.load(open(path))
    prods = []
    for pr in d["products"]:
        conv = lambda M: [[int(x) % P if "/" not in x else
                           (int(x.split("/")[0]) * inv(int(x.split("/")[1]))) % P for x in row] for row in M]
        prods.append((conv(pr["u"]), conv(pr["v"]), conv(pr["w"])))
    return d["n"], d["m"], prods


def schoolbook(n, m):
    prods = []
    for i in range(n):
        for j in range(2):
            for k in range(m):
                u = [[1 if (a, b) == (i, j) else 0 for b in range(2)] for a in range(n)]
                v = [[1 if (a, b) == (j, k) else 0 for b in range(m)] for a in range(2)]
                w = [[1 if (a, b) == (i, k) else 0 for b in range(m)] for a in range(n)]
                prods.append((u, v, w))
    return prods


def direct_sum(n, m1, pr1, m2, pr2):
    out = []
    for u, v, w in pr1:
        out.append((u, [row + [0] * m2 for row in v], [row + [0] * m2 for row in w]))
    for u, v, w in pr2:
        out.append((u, [[0] * m1 + row for row in v], [[0] * m1 + row for row in w]))
    return out


def with_cancelling_pairs(n, m, prods, k, rng):
    """Append k pairs (alpha, beta, C), (alpha, beta, -C) with random small entries."""
    out = list(prods)
    for _ in range(k):
        u = [[rng.randint(-2, 2) % P for _ in range(2)] for _ in range(n)]
        v = [[rng.randint(-2, 2) % P for _ in range(m)] for _ in range(2)]
        w = [[rng.randint(-2, 2) % P for _ in range(m)] for _ in range(n)]
        out.append((u, v, w))
        out.append((u, v, [[(-x) % P for x in row] for row in w]))
    return out


def brent_ok(n, m, prods):
    for i in range(n):
        for j in range(2):
            for k in range(2):
                for l in range(m):
                    acc = [[0] * m for _ in range(n)]
                    for u, v, w in prods:
                        c = u[i][j] * v[k][l] % P
                        if c:
                            for a in range(n):
                                for b in range(m):
                                    acc[a][b] = (acc[a][b] + c * w[a][b]) % P
                    for a in range(n):
                        for b in range(m):
                            want = 1 if (j == k and a == i and b == l) else 0
                            if acc[a][b] % P != want:
                                return False
    return True


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % P for j in range(len(B[0]))]
            for i in range(len(A))]


def matinv(A):
    n = len(A)
    M = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    R, piv = rref(M, 2 * n)
    assert piv[:n] == list(range(n))
    return [row[n:] for row in R]


def transpose(A):
    return [list(r) for r in zip(*A)]


def transform(n, m, prods, rng):
    """alpha'(A) = alpha(S A T), beta'(B) = beta(T^-1 B), C' = S^-1 C."""
    while True:
        S = [[rng.randrange(P) for _ in range(n)] for _ in range(n)]
        T = [[rng.randrange(P) for _ in range(2)] for _ in range(2)]
        try:
            Si, Ti = matinv(S), matinv(T)
        except AssertionError:
            continue
        break
    out = []
    for u, v, w in prods:
        # alpha(A) = sum u_ij A_ij = tr(u^T A); alpha(SAT) = tr(u^T S A T) = tr((S^T u T^T)^T A)
        u2 = matmul(matmul(transpose(S), u), transpose(T))
        # beta(B) = tr(v^T B); beta(T^-1 B) = tr((Ti^T v)^T B)
        v2 = matmul(transpose(Ti), v)
        w2 = matmul(Si, w)
        out.append((u2, v2, w2))
    return out


# ---------------------------------------------------------------- analysis

def analyse(name, n, m, prods, rng):
    assert n == 4
    r = len(prods)
    assert brent_ok(n, m, prods), "Brent fails before"
    for _ in range(50):
        pr = transform(n, m, prods, rng)
        if all(u[0][0] % P for u, v, w in pr):
            break
    else:
        raise RuntimeError("no (SC) transform")
    assert brent_ok(n, m, pr), "Brent fails after"
    # unscaled Yang objects: f_i(x) = D(e_i0) B(x);  scaled: a_i, b_i, p_k, q_k
    lam = [u[0][0] for u, v, w in pr]
    a = [[u[i][0] * inv(u[0][0]) % P for u, v, w in pr] for i in range(n)]
    b = [[u[i][1] * inv(u[0][0]) % P for u, v, w in pr] for i in range(n)]
    p = [[v[0][k] * lam[t] % P for t, (u, v, w) in enumerate(pr)] for k in range(m)]
    q = [[v[1][k] * lam[t] % P for t, (u, v, w) in enumerate(pr)] for k in range(m)]
    c = [None] + [add(b[i], scal(P - 1, mul(a[i], b[0]))) for i in range(1, n)]
    # W as rows: coordinate (i,k) -> row over t
    Wrows = [[w[i][k] for (u, v, w) in pr] for i in range(n) for k in range(m)]
    Kp = nullspace(Wrows, r)
    J = basis(q, r)
    res = {"name": name, "m": m, "r": r}
    res["dimKp"] = len(Kp)
    res["dimJ"] = len(J)
    assert len(Kp) == r - 4 * m and len(J) == m
    for j in q:
        assert in_span(j, Kp, r)
        for i in range(1, n):
            assert in_span(mul(a[i], j), Kp, r)
    Kpp = basis(Kp + [mul(a[i], x) for i in range(1, n) for x in Kp], r)
    res["dimKpp"] = len(Kpp)
    JL = basis(q + [mul(a[i], x) for i in range(1, n) for x in q], r)
    l = len(JL) - m
    res["rkL"] = l
    # Z_2 from its definition (scaled vectors)
    # unknown: coefficient vectors x12, x13, x23 in K^m; h_ij = sum x q
    # annihilator of J: functionals y with y.j = 0 for j in J
    ann = nullspace(J, r)
    def proj(v):  # coordinates in K^r / J via annihilator
        return [sum(y[t] * v[t] for t in range(r)) % P for y in ann]
    # build constraint matrix: for each of 3 components, proj(...) = 0
    cols = []
    idx = {}
    for pi, pair in enumerate([(1, 2), (1, 3), (2, 3)]):
        for k in range(m):
            cols.append((pair, k))
    def Hcomp(pair_vals):
        h12, h13, h23 = pair_vals
        comp1 = add(mul(a[2], h12), mul(a[3], h13))
        comp2 = add(scal(P - 1, mul(a[1], h12)), mul(a[3], h23))
        comp3 = add(scal(P - 1, mul(a[1], h13)), scal(P - 1, mul(a[2], h23)))
        return comp1, comp2, comp3
    zero = [0] * r
    colvecs = []
    for (pair, k) in cols:
        vals = [zero, zero, zero]
        vals[[(1, 2), (1, 3), (2, 3)].index(pair)] = q[k]
        h = Hcomp(vals)
        colvecs.append(proj(h[0]) + proj(h[1]) + proj(h[2]))
    nrows = len(colvecs[0])
    Cmat = [[cv[i] for cv in colvecs] for i in range(nrows)]
    Z2 = nullspace(Cmat, 3 * m)
    res["dimZ2"] = len(Z2)
    # rk H from Yang's unscaled definition: F_i(x) = D(e_i0) B(x) + J, x in U
    # U basis: e_{1k}; B(e_1k)_t = v[1][k] (unscaled), D(e_i0)_t = u[i][0]
    fU = [[[pr[t][0][i][0] * pr[t][1][1][k] % P for t in range(r)] for k in range(m)] for i in range(n)]
    Jy = basis(fU[0], r)
    annY = nullspace(Jy, r)
    def projY(v):
        return [sum(y[t] * v[t] for t in range(r)) % P for y in annY]
    # H(c)_i = sum_j F_j(c_ij), c alternating 3x3 over U  (indices 1..3)
    Hcols = []
    for (i0, j0) in [(1, 2), (1, 3), (2, 3)]:
        for k in range(m):
            comps = [[0] * r for _ in range(3)]
            # c_{i0 j0} = e_1k, c_{j0 i0} = -e_1k
            comps[i0 - 1] = add(comps[i0 - 1], fU[j0][k])
            comps[j0 - 1] = add(comps[j0 - 1], scal(P - 1, fU[i0][k]))
            Hcols.append(projY(comps[0]) + projY(comps[1]) + projY(comps[2]))
    rkH = rank(Hcols, len(Hcols[0]))
    res["rkH_yang"] = rkH
    # rk L from Yang's definition
    Lcols = [projY(fU[i][k]) for i in range(1, n) for k in range(m)]
    res["rkL_yang"] = rank(Lcols, len(Lcols[0]))
    # rho: generic rank of sum gamma_i F_i (max over random gammas)
    rho = 0
    minrk = m
    for _ in range(12):
        g = [rng.randrange(P) for _ in range(3)]
        Fg = [projY(add(*[scal(g[i - 1], fU[i][k]) for i in range(1, n)])) for k in range(m)]
        rk = rank(Fg, len(Fg[0]))
        rho = max(rho, rk)
    for i in range(1, n):
        Fi = [projY(fU[i][k]) for k in range(m)]
        minrk = min(minrk, rank(Fi, len(Fi[0])))
    res["rho"] = rho
    res["min_rk_Fi"] = minrk
    # kernel of delta_1 on J^6 and image dimension; sigma o delta_1 = 0
    def delta1(h):
        h01, h02, h03, h12, h13, h23 = h
        x0 = add(mul(a[1], h01), mul(a[2], h02), mul(a[3], h03))
        x1 = add(scal(P - 1, h01), mul(a[2], h12), mul(a[3], h13))
        x2 = add(scal(P - 1, h02), scal(P - 1, mul(a[1], h12)), mul(a[3], h23))
        x3 = add(scal(P - 1, h03), scal(P - 1, mul(a[1], h13)), scal(P - 1, mul(a[2], h23)))
        return x0, x1, x2, x3
    dcols = []
    for slot in range(6):
        for k in range(m):
            h = [zero] * 6
            h = list(h)
            h[slot] = q[k]
            x = delta1(h)
            s = add(x[0], mul(a[1], x[1]), mul(a[2], x[2]), mul(a[3], x[3]))
            assert s == zero, "sigma o delta_1 != 0"
            for comp in x:
                assert in_span(comp, Kp, r)
            dcols.append(x[0] + x[1] + x[2] + x[3])
    res["rk_delta1"] = rank(dcols, 4 * r)
    res["dimker_delta1"] = 6 * m - res["rk_delta1"]
    # ker sigma on K'^4
    sig_cols = [x for x in Kp] + [mul(a[i], x) for i in range(1, n) for x in Kp]
    res["dimker_sigma"] = 4 * len(Kp) - rank(sig_cols, r)
    # J^4_0 and Theta
    # (j0..j3) in J^4 with j0 + sum a_i j_i = 0
    cols4 = [q[k] for k in range(m)] + [mul(a[i], q[k]) for i in range(1, n) for k in range(m)]
    rows4 = [[cv[t] for cv in cols4] for t in range(r)]
    J40 = nullspace(rows4, 4 * m)
    res["dimJ40"] = len(J40)
    Th = []
    for x in J40:
        js = [add(*[scal(x[s * m + k], q[k]) for k in range(m)]) for s in range(4)]
        th = add(*[mul(b[i], js[i]) for i in range(4)])
        th2 = add(*[mul(c[i], js[i]) for i in range(1, 4)])
        assert th == th2, "Theta != sum c_i j_i on J_0"
        assert in_span(th, Kpp, r), "Theta(J_0) not in K''"
        Th.append(th)
    res["dim_Kp_plus_Theta"] = rank(Kp + Th, r)
    assert res["dim_Kp_plus_Theta"] == len(Kp) + len(J40), "Theta not injective mod K'"
    res["dim_Kpp_plus_b0Kp"] = rank(Kpp + [mul(b[0], x) for x in Kp], r)
    # D, D_2, Kos(D)
    D = J
    for i in range(1, n):
        D = preimage_in(D, a[i], J, r)
    res["dimD"] = len(D)
    D2 = D
    for i in range(1, n):
        D2 = preimage_in(D2, a[i], D, r) if D2 else []
    res["dimD2"] = len(D2)
    # check D^3 + Kos(D) inside Z_2: build as J-coordinate vectors
    # Z_2 above was computed in q-coordinates; convert J basis coords to q coords
    def coords_q(v):
        cols_ = [q[s] for s in range(m)] + [scal(P - 1, v)]
        rows_ = [[cv[t] for cv in cols_] for t in range(r)]
        ns = nullspace(rows_, m + 1)
        for x in ns:
            if x[m] % P:
                iv = inv(x[m])
                return [(y * iv) % P for y in x[:m]]
        raise ValueError("not in J")
    sub = []
    for w in D:
        cw = coords_q(w)
        z = [0] * m
        sub += [cw + z + z, z + cw + z, z + z + cw]
        sub.append(coords_q(mul(a[3], w)) + [(P - y) % P for y in coords_q(mul(a[2], w))] + coords_q(mul(a[1], w)))
    res["dim_D3_plus_KosD"] = rank(sub, 3 * m) if sub else 0
    if sub:
        assert rank(Z2 + sub, 3 * m) == len(Z2), "D^3 + Kos(D) not in Z_2"
    # module closure eta
    M = Kpp
    while True:
        M2 = basis(M + [mul(a[i], x) for i in range(1, n) for x in M], r)
        if len(M2) == len(M):
            break
        M = M2
    res["eta"] = len(M) - len(Kpp)
    # e
    rk_alpha = sum(1 if all((u[i][1] * u[0][0] - u[i][0] * u[0][1]) % P == 0 for i in range(n)) else 2
                   for u, v, w in pr)
    res["e"] = rk_alpha - 8 * m
    # V_1(ell) for gamma = e_1, e_2, e_3 and random
    v1 = []
    for g in [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [tuple(rng.randrange(P) for _ in range(3)) for _ in range(3)]:
        ell = add(*[scal(g[i - 1], a[i]) for i in range(1, n)])
        D1 = preimage_in(J, ell, J, r)
        V1 = preimage_in(D1, ell, D1, r) if D1 else []
        v1.append(len(V1))
    res["dimV1"] = v1
    # the checks of section 2
    res["chk_star4"] = res["dimKpp"] + 6 * m <= 4 * res["dimKp"] + res["dimZ2"]
    res["chk_Z2_eq_3m_minus_h"] = res["dimZ2"] == 3 * m - rkH
    res["chk_kerdelta_eq_Z2"] = res["dimker_delta1"] == res["dimZ2"]
    res["chk_rkL"] = res["rkL_yang"] == l
    res["chk_lower"] = res["dimKpp"] >= r - m - l
    res["chk_J40"] = res["dimJ40"] == 3 * m - l
    res["chk_Kr"] = res["dim_Kpp_plus_b0Kp"] == r
    res["chk_D_bound"] = res["dim_D3_plus_KosD"] <= res["dimZ2"]
    res["slack_star4"] = 4 * res["dimKp"] + res["dimZ2"] - res["dimKpp"] - 6 * m
    res["slack_kersigma"] = res["dimker_sigma"] - res["rk_delta1"]
    assert res["slack_star4"] == res["slack_kersigma"]
    return res


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.abspath(os.path.join(here, "..", ".."))
    n, m4, V26 = load_json(os.path.join(root, "verfahren", "4x2x4-r26-s001.json"))
    S1 = schoolbook(4, 1)
    algs = [
        ("V26 (4x2x4-r26-s001)", 4, V26),
        ("school 4x2x4", 4, schoolbook(4, 4)),
        ("V26 + school 4x2x1", 5, direct_sum(4, 4, V26, 1, S1)),
        ("school 4x2x5", 5, schoolbook(4, 5)),
        ("V26 + school 4x2x2", 6, direct_sum(4, 4, V26, 2, schoolbook(4, 2))),
        ("V26 + V26", 8, direct_sum(4, 4, V26, 4, V26)),
        ("V26 + 1 cancelling pair", 4, with_cancelling_pairs(4, 4, V26, 1, rng)),
        ("V26 + 3 cancelling pairs", 4, with_cancelling_pairs(4, 4, V26, 3, rng)),
        ("V26+school4x2x1 + 2 pairs", 5, with_cancelling_pairs(4, 5, direct_sum(4, 4, V26, 1, S1), 2, rng)),
    ]
    keys = ["m", "r", "dimKp", "dimKpp", "rkL", "rkH_yang", "rho", "dimZ2", "dimker_delta1",
            "dimJ40", "dimD", "dimD2", "dim_D3_plus_KosD", "eta", "e", "slack_star4", "dimV1"]
    allok = True
    for rep in range(2):
        for name, m, pr in algs:
            res = analyse(name, 4, m, pr, rng)
            checks = {k: v for k, v in res.items() if k.startswith("chk_")}
            ok = all(checks.values())
            allok &= ok
            print(f"[{rep}] {name}: " + ", ".join(f"{k}={res[k]}" for k in keys)
                  + f"  checks={'all ok' if ok else checks}")
    print("ALL CHECKS OK" if allok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
