#!/usr/bin/env python3
"""S10-05 cross-check on actual algorithms for <4,2,m> (none of them has length 6m + 1).

All computations are exact over the prime field F_p, p = 2^31 - 1. Every algorithm used
here has integer coefficients and is therefore an algorithm over F_p; every statement that
is checked holds over any field, so F_p is a legitimate field for the check (not an
approximation of Q).

Usage: python3 erkundung/s10-05/invarianten_n4.py [trials] [seed]

Checked per algorithm, after a random change of basis (S in GL_4, T in GL_2) and scaling (SC):
  Brent equations before and after the change of basis
  dim K' = r - 4m, dim J = m, J and a_i J inside K'
  rk L, rk H, rho computed twice: in Yang's unscaled normal form and in the scaled form
  dim Z_2 (as defined in erkundung/gemini-frage/antwort/schritt-5.txt) = 3m - rk H
  ker(delta_1 on J^6) has dimension dim Z_2
  sigma o delta_1 = 0 on J^6
  bound with Z_2:  dim K'' + 6m <= 4 dim K' + dim Z_2
  Theta bound:     dim K'' >= dim K' + dim J^4_0 = dim K' + 3m - rk L,
                   Theta(J^4_0) inside K'', Theta(J^4_0) cap K' = 0, Theta injective on J^4_0
  K^r = K'' + b_0 K'
  if rk L = dim Q:  K' = J.P_1 and K'' = J.P_2
  e = sum rk alpha_t - 8m = 2 dim K' - |Y|
  Lemma (A_4) with l in {a_1, a_2, a_3, random}:  dim V_1(l) <= 2e,
         and the lower bound dim V_1(l) >= 2 dim D_l - m >= m - 2 rk F_l
  Inequality (B_4) when (FE) holds:  e <= 2 delta + 2 eta
  Hilbert-type sequence dim J.P_d, dim K'.P_d until it stops growing
"""
import json
import random
import sys
from pathlib import Path

P = 2147483647
REPO = Path(__file__).resolve().parents[2]


def inv(x):
    return pow(x % P, P - 2, P)


# ------------------------------------------------------------- linear algebra over F_p

def rref(rows, ncols):
    A = [[x % P for x in r] for r in rows]
    piv = []
    ri = 0
    for c in range(ncols):
        pr = None
        for i in range(ri, len(A)):
            if A[i][c]:
                pr = i
                break
        if pr is None:
            continue
        A[ri], A[pr] = A[pr], A[ri]
        iv = inv(A[ri][c])
        A[ri] = [x * iv % P for x in A[ri]]
        for i in range(len(A)):
            if i != ri and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % P for x, y in zip(A[i], A[ri])]
        piv.append(c)
        ri += 1
        if ri == len(A):
            break
    return A[:ri], piv


def rank(vecs, dim):
    return len(rref(vecs, dim)[1]) if vecs else 0


def basis(vecs, dim):
    return rref(vecs, dim)[0] if vecs else []


def nullspace(rows, ncols):
    """Basis of {x : rows x = 0}."""
    if not rows:
        return [[int(i == j) for i in range(ncols)] for j in range(ncols)]
    R, piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for i, pc in enumerate(piv):
            x[pc] = (-R[i][f]) % P
        out.append(x)
    return out


def contains(space, vecs, dim):
    return rank(space + vecs, dim) == rank(space, dim)


def mul(x, y):
    return [a * b % P for a, b in zip(x, y)]


def lin(coeffs, vecs, dim):
    out = [0] * dim
    for c, v in zip(coeffs, vecs):
        if c:
            out = [(o + c * x) % P for o, x in zip(out, v)]
    return out


def intersect(A, B, dim):
    """Basis of span(A) cap span(B)."""
    if not A or not B:
        return []
    # solve sum x_i A_i = sum y_j B_j
    cols = A + [[(-x) % P for x in b] for b in B]
    rows = [[c[k] for c in cols] for k in range(dim)]
    ns = nullspace(rows, len(cols))
    return basis([lin(v[:len(A)], A, dim) for v in ns], dim)


def preimage_in(space_src, f, target, dim):
    """Basis of {x in span(space_src) : f(x) in span(target)}, f linear on vectors."""
    if not space_src:
        return []
    imgs = [f(x) for x in space_src]
    cols = imgs + [[(-x) % P for x in t] for t in target]
    rows = [[c[k] for c in cols] for k in range(dim)]
    ns = nullspace(rows, len(cols))
    return basis([lin(v[:len(space_src)], space_src, dim) for v in ns], dim)


# ------------------------------------------------------------- algorithms

def load(path):
    d = json.loads(Path(path).read_text())
    prods = []
    for pr in d["products"]:
        u = [[int(x) for x in row] for row in pr["u"]]
        v = [[int(x) for x in row] for row in pr["v"]]
        w = [[int(x) for x in row] for row in pr["w"]]
        prods.append((u, v, w))
    return d["n"], d["m"], prods


def standard(n, m):
    prods = []
    for i in range(n):
        for j in range(2):
            for l in range(m):
                u = [[int(a == i and b == j) for b in range(2)] for a in range(n)]
                v = [[int(a == j and b == l) for b in range(m)] for a in range(2)]
                w = [[int(a == i and b == l) for b in range(m)] for a in range(n)]
                prods.append((u, v, w))
    return n, m, prods


STRASSEN = [  # (A-coefficients 2x2, B-coefficients 2x2, C-coefficients 2x2)
    ([[1, 0], [0, 1]], [[1, 0], [0, 1]], [[1, 0], [0, 1]]),
    ([[0, 0], [1, 1]], [[1, 0], [0, 0]], [[0, 0], [1, -1]]),
    ([[1, 0], [0, 0]], [[0, 1], [0, -1]], [[0, 1], [0, 1]]),
    ([[0, 0], [0, 1]], [[-1, 0], [1, 0]], [[1, 0], [1, 0]]),
    ([[1, 1], [0, 0]], [[0, 0], [0, 1]], [[-1, 1], [0, 0]]),
    ([[-1, 0], [1, 0]], [[1, 1], [0, 0]], [[0, 0], [0, 1]]),
    ([[0, 1], [0, -1]], [[0, 0], [1, 1]], [[1, 0], [0, 0]]),
]


def strassen_blocks(mb):
    """<4,2,2*mb> from Strassen on every 2x2 block product A_i B_j (i = 0,1; j < mb)."""
    n, m = 4, 2 * mb
    prods = []
    for bi in range(2):
        for bj in range(mb):
            for (ua, vb, wc) in STRASSEN:
                u = [[0] * 2 for _ in range(n)]
                v = [[0] * m for _ in range(2)]
                w = [[0] * m for _ in range(n)]
                for a in range(2):
                    for b in range(2):
                        u[2 * bi + a][b] = ua[a][b]
                        v[a][2 * bj + b] = vb[a][b]
                        w[2 * bi + a][2 * bj + b] = wc[a][b]
                prods.append((u, v, w))
    return n, m, prods


def direct_sum_m(A1, A2):
    n1, m1, p1 = A1
    n2, m2, p2 = A2
    assert n1 == n2
    m = m1 + m2
    prods = []
    for (u, v, w) in p1:
        prods.append((u, [row + [0] * m2 for row in v], [row + [0] * m2 for row in w]))
    for (u, v, w) in p2:
        prods.append((u, [[0] * m1 + row for row in v], [[0] * m1 + row for row in w]))
    return n1, m, prods


def split(A, times, rng):
    n, m, prods = A
    prods = list(prods)
    for _ in range(times):
        t = rng.randrange(len(prods))
        u, v, w = prods[t]
        g = [[rng.randint(-2, 2) for _ in range(2)] for _ in range(n)]
        prods[t] = ([[(u[i][j] + g[i][j]) for j in range(2)] for i in range(n)], v, w)
        prods.append(([[-g[i][j] for j in range(2)] for i in range(n)], v, w))
    return n, m, prods


def brent_ok(n, m, prods):
    for i in range(n):
        for j in range(2):
            for j2 in range(2):
                for l in range(m):
                    for i2 in range(n):
                        for l2 in range(m):
                            s = 0
                            for (u, v, w) in prods:
                                s += u[i][j] * v[j2][l] * w[i2][l2]
                            want = int(i == i2 and j == j2 and l == l2)
                            if (s - want) % P:
                                return False
    return True


def matmul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) % P for j in range(len(Y[0]))]
            for i in range(len(X))]


def transpose(X):
    return [list(r) for r in zip(*X)]


def matinv(X):
    k = len(X)
    R, piv = rref([X[i] + [int(i == j) for j in range(k)] for i in range(k)], 2 * k)
    assert piv == list(range(k))
    return [r[k:] for r in R]


def transform(n, m, prods, rng):
    while True:
        S = [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n)]
        T = [[rng.randint(-3, 3) for _ in range(2)] for _ in range(2)]
        if rank(S, n) < n or rank(T, 2) < 2:
            continue
        Si, Ti = matinv(S), matinv(T)
        new = []
        for (u, v, w) in prods:
            u2 = matmul(matmul(transpose(S), u), transpose(T))  # alpha'(A) = alpha(S A T)
            v2 = matmul(transpose(Ti), v)                         # beta'(B) = beta(T^-1 B)
            w2 = matmul(Si, w)                                    # C' = S^-1 C
            new.append((u2, v2, w2))
        if all(u[0][0] % P for (u, _, _) in new):
            return new


# ------------------------------------------------------------- invariants

def analyse(n, m, prods, rng, ntries_rho=25):
    assert n == 4
    r = len(prods)
    res = {"r": r, "m": m}
    viol = []

    def need(cond, name):
        if not cond:
            viol.append(name)

    # Yang's unscaled normal form: f_i(x)_t = alpha_t(e_i0) beta_t(x); J_Y = f_0(U)
    qv = [[v[1][k] % P for (_, v, _) in prods] for k in range(m)]
    pv = [[v[0][k] % P for (_, v, _) in prods] for k in range(m)]
    Wrows = [[w[i][l] % P for (_, _, w) in prods] for i in range(n) for l in range(m)]
    KpY = nullspace(Wrows, r)
    fY = [[u[i][0] % P for (u, _, _) in prods] for i in range(n)]
    JY = basis([mul(fY[0], q) for q in qv], r)
    FY = [[mul(fY[i], q) for q in qv] for i in range(n)]  # f_i on basis of U
    rkLY = rank(JY + [x for i in range(1, n) for x in FY[i]], r) - m
    # H_Y: c = (c12, c13, c23) in U^3; component i: sum_j F_j(c_ij)
    HY_cols = []
    for pos, (i, j) in enumerate([(1, 2), (1, 3), (2, 3)]):
        for k in range(m):
            # c_ij = e_k, c_ji = -e_k
            comp = {1: [0] * r, 2: [0] * r, 3: [0] * r}
            comp[i] = [(a + b) % P for a, b in zip(comp[i], FY[j][k])]
            comp[j] = [(a - b) % P for a, b in zip(comp[j], FY[i][k])]
            HY_cols.append(comp[1] + comp[2] + comp[3])
    J3Y = [x + [0] * (2 * r) for x in JY] + [[0] * r + x + [0] * r for x in JY] + \
          [[0] * (2 * r) + x for x in JY]
    rkHY = rank(J3Y + HY_cols, 3 * r) - 3 * m
    rhoY = 0
    for _ in range(ntries_rho):
        g = [rng.randrange(P) for _ in range(3)]
        Fg = [lin(g, [FY[1][k], FY[2][k], FY[3][k]], r) for k in range(m)]
        rhoY = max(rhoY, rank(JY + Fg, r) - m)

    # scaling (SC)
    sc = []
    for (u, v, w) in prods:
        lam = u[0][0] % P
        il = inv(lam)
        sc.append(([[x * il % P for x in row] for row in u], v, [[x * lam % P for x in row] for row in w]))
    need(brent_ok(n, m, sc), "Brent after scaling")
    a = [[u[i][0] for (u, _, _) in sc] for i in range(n)]
    b = [[u[i][1] for (u, _, _) in sc] for i in range(n)]
    c = [None] + [[(b[i][t] - a[i][t] * b[0][t]) % P for t in range(r)] for i in range(1, n)]
    need(all(x == 1 for x in a[0]), "a_0 = 1")
    Wrows = [[w[i][l] % P for (_, _, w) in sc] for i in range(n) for l in range(m)]
    Kp = nullspace(Wrows, r)
    J = basis(qv, r)
    dimKp = len(Kp)
    need(dimKp == r - 4 * m, "dim K' = r - 4m")
    need(len(J) == m, "dim J = m")
    need(contains(Kp, J, r), "J in K'")
    for i in range(1, n):
        need(contains(Kp, [mul(a[i], x) for x in qv], r), f"a_{i} J in K'")
    q = dimKp - m
    aJ = [[mul(a[i], x) for x in qv] for i in range(n)]
    rkL = rank(J + aJ[1] + aJ[2] + aJ[3], r) - m
    # H in the scaled form, Z_2 directly
    Hcols = []
    for (i, j) in [(1, 2), (1, 3), (2, 3)]:
        for k in range(m):
            comp = {1: [0] * r, 2: [0] * r, 3: [0] * r}
            comp[i] = [(x + y) % P for x, y in zip(comp[i], aJ[j][k])]
            comp[j] = [(x - y) % P for x, y in zip(comp[j], aJ[i][k])]
            Hcols.append(comp[1] + comp[2] + comp[3])
    J3 = [x + [0] * (2 * r) for x in J] + [[0] * r + x + [0] * r for x in J] + [[0] * (2 * r) + x for x in J]
    rkH = rank(J3 + Hcols, 3 * r) - 3 * m
    # Z_2: (h12,h13,h23) in J^3 with a2h12+a3h13, -a1h12+a3h23, -a1h13-a2h23 in J
    cols = Hcols + [[(-x) % P for x in y] for y in J3]
    rows = [[col[k] for col in cols] for k in range(3 * r)]
    dimZ2 = len(nullspace(rows, len(cols)))
    rho = 0
    rk_single = []
    for i in range(1, n):
        rk_single.append(rank(J + aJ[i], r) - m)
    for _ in range(ntries_rho):
        g = [rng.randrange(P) for _ in range(3)]
        lv = lin(g, a[1:], r)
        rho = max(rho, rank(J + [mul(lv, x) for x in qv], r) - m)
    res.update(q=q, rkL=rkL, rkH=rkH, rho=rho, dimZ2=dimZ2, rkF_i=rk_single)
    need((rkLY, rkHY, rhoY) == (rkL, rkH, rho), "Yang form = scaled form (rkL, rkH, rho)")
    need(dimZ2 == 3 * m - rkH, "dim Z_2 = 3m - rk H")

    # delta_1 on J^6 and sigma o delta_1 = 0
    def delta1(h):  # h = (h01,h02,h03,h12,h13,h23) vectors
        h01, h02, h03, h12, h13, h23 = h
        x0 = [(a[1][t] * h01[t] + a[2][t] * h02[t] + a[3][t] * h03[t]) % P for t in range(r)]
        x1 = [(-h01[t] + a[2][t] * h12[t] + a[3][t] * h13[t]) % P for t in range(r)]
        x2 = [(-h02[t] - a[1][t] * h12[t] + a[3][t] * h23[t]) % P for t in range(r)]
        x3 = [(-h03[t] - a[1][t] * h13[t] - a[2][t] * h23[t]) % P for t in range(r)]
        return x0, x1, x2, x3

    d1cols = []
    sig_ok = True
    for slot in range(6):
        for k in range(m):
            h = [[0] * r for _ in range(6)]
            h[slot] = J[k]
            x = delta1(h)
            s = [(x[0][t] + a[1][t] * x[1][t] + a[2][t] * x[2][t] + a[3][t] * x[3][t]) % P for t in range(r)]
            sig_ok = sig_ok and not any(s)
            d1cols.append(x[0] + x[1] + x[2] + x[3])
    need(sig_ok, "sigma o delta_1 = 0")
    rk_d1 = rank(d1cols, 4 * r)
    need(6 * m - rk_d1 == dimZ2, "dim ker(delta_1 on J^6) = dim Z_2")
    # K''
    Kpp = basis(Kp + [mul(a[i], x) for i in range(1, n) for x in Kp], r)
    dimKpp = len(Kpp)
    need(dimKpp + 6 * m <= 4 * dimKp + dimZ2, "bound with Z_2")
    # sigma kernel: dim ker sigma = 4 dim K' - dim K''
    need(4 * dimKp - dimKpp >= rk_d1, "delta_1(J^6) inside ker sigma (dimension)")
    # J^4_0 and Theta
    # (j1,j2,j3) in J^3 with a1j1+a2j2+a3j3 in J ; j0 = -(...)
    cols = [[*(mul(a[i], x))] for i in range(1, n) for x in J] + [[(-y) % P for y in x] for x in J]
    rows = [[col[k] for col in cols] for k in range(r)]
    ns = nullspace(rows, len(cols))
    dimJ40 = len(ns)
    need(dimJ40 == 3 * m - rkL, "dim J^4_0 = 3m - rk L")
    Th = []
    for v in ns:
        js = [lin(v[i * m:(i + 1) * m], J, r) for i in range(3)]
        Th.append(lin([1, 1, 1], [mul(c[i + 1], js[i]) for i in range(3)], r))
        # also via b: Theta = b0 j0 + sum b_i j_i with j0 = -sum a_i j_i
        j0 = [(-x) % P for x in lin([1, 1, 1], [mul(a[i + 1], js[i]) for i in range(3)], r)]
        th2 = lin([1, 1, 1, 1], [mul(b[0], j0)] + [mul(b[i + 1], js[i]) for i in range(3)], r)
        need(th2 == Th[-1], "Theta = sum c_i j_i on J^4_0")
    need(rank(Th, r) == dimJ40, "Theta injective on J^4_0")
    need(contains(Kpp, Th, r), "Theta(J^4_0) in K''")
    need(rank(Kp + Th, r) == dimKp + dimJ40, "Theta(J^4_0) cap K' = 0")
    need(dimKpp >= dimKp + 3 * m - rkL, "Theta bound")
    need(rank(Kpp + [mul(b[0], x) for x in Kp], r) == r, "K^r = K'' + b_0 K'")
    delta = dimKpp - 4 * m
    need(q - rkL <= delta <= 4 * r - 23 * m - rkH, "delta window")
    # module closure M and the sequences J.P_d, K'.P_d
    def grow(start):
        seq = [len(start)]
        cur = basis(start, r)
        while True:
            nxt = basis(cur + [mul(a[i], x) for i in range(1, n) for x in cur], r)
            if len(nxt) == len(cur):
                return seq, cur
            cur = nxt
            seq.append(len(cur))
    seqJ, _ = grow(J)
    seqK, M = grow(Kp)
    eta = len(M) - dimKpp
    if rkL == q:
        JP1 = basis(J + [mul(a[i], x) for i in range(1, n) for x in J], r)
        need(rank(JP1, r) == dimKp and contains(Kp, JP1, r), "rkL = q => K' = J.P_1")
        need(seqJ[min(2, len(seqJ) - 1)] == dimKpp, "rkL = q => K'' = J.P_2")
    # ranks of alpha_t, e, Y
    Y = [t for t in range(r) if all(c[i][t] == 0 for i in range(1, n))]
    sumrk = len(Y) + 2 * (r - len(Y))
    e = sumrk - 8 * m
    need(e == 2 * dimKp - len(Y), "e = 2 dim K' - |Y|")
    # (FE)
    FE = True
    for t in range(r):
        for t2 in range(t + 1, r):
            if all(a[i][t] == a[i][t2] for i in range(1, n)):
                same = sc[t][0] == sc[t2][0]
                both1 = t in Y and t2 in Y
                if not (same or both1):
                    FE = False
    if FE:
        need(e <= 2 * delta + 2 * eta, "(B_4) e <= 2 delta + 2 eta")
    # Lemma (A_4) for several l, and the lower bound
    ells = [("a1", a[1]), ("a2", a[2]), ("a3", a[3])]
    for _ in range(3):
        g = [rng.randrange(P) for _ in range(3)]
        ells.append(("rand", lin(g, a[1:], r)))
    v1dims = []
    for name, lv in ells:
        f = lambda x, lv=lv: mul(lv, x)
        Dl = preimage_in(J, f, J, r)
        V1 = preimage_in(Dl, f, Dl, r)
        rkFl = rank(J + [mul(lv, x) for x in J], r) - m
        need(len(V1) <= 2 * e, f"(A_4) dim V_1({name}) <= 2e")
        need(len(V1) >= 2 * len(Dl) - m and len(Dl) >= m - rkFl, f"lower bound V_1({name})")
        v1dims.append(len(V1))
    # D_N, V_0
    DN = J
    for i in range(1, n):
        DN = preimage_in(DN, lambda x, i=i: mul(a[i], x), J, r)
    V0 = DN
    for i in range(1, n):
        V0 = preimage_in(V0, lambda x, i=i: mul(a[i], x), DN, r)
    res.update(dimKp=dimKp, dimKpp=dimKpp, delta=delta, eta=eta, dimJ40=dimJ40, e=e, Y=len(Y),
               FE=FE, dimDN=len(DN), dimV0=len(V0), V1=v1dims, seqJ=seqJ, seqK=seqK,
               delta_window=(q - rkL, 4 * r - 23 * m - rkH))
    return res, viol


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261130
    rng = random.Random(seed)
    r26 = load(REPO / "verfahren" / "4x2x4-r26-s001.json")
    base = [
        ("4x2x4-r26-s001", r26),
        ("strassen 4x2x2 (r=14)", strassen_blocks(1)),
        ("strassen 4x2x4 (r=28)", strassen_blocks(2)),
        ("r26 + std 4x2x1 (4x2x5, r=34)", direct_sum_m(r26, standard(4, 1))),
        ("strassen 4x2x2 + r26? no: 4x2x2+4x2x2+std (4x2x5, r=36)",
         direct_sum_m(direct_sum_m(strassen_blocks(1), strassen_blocks(1)), standard(4, 1))),
        ("std 4x2x2 (r=16)", standard(4, 2)),
    ]
    algs = []
    for name, A in base:
        algs.append((name, A))
        algs.append((name + ", split x1", split(A, 1, rng)))
        algs.append((name + ", split x3", split(A, 3, rng)))
    total_viol = 0
    for name, (n, m, prods) in algs:
        assert brent_ok(n, m, prods), name
        for tr in range(trials):
            new = transform(n, m, prods, rng)
            assert brent_ok(n, m, new), name
            res, viol = analyse(n, m, new, rng)
            total_viol += len(viol)
            keys = ["m", "r", "q", "rho", "rkL", "rkH", "dimZ2", "rkF_i", "dimKp", "dimKpp", "delta",
                    "delta_window", "eta", "dimJ40", "e", "Y", "FE", "dimDN", "dimV0", "V1", "seqJ", "seqK"]
            print(f"{name} | trial {tr} | " + " ".join(f"{k}={res[k]}" for k in keys)
                  + f" | violations={viol}")
    print(f"TOTAL violations: {total_viol}")


if __name__ == "__main__":
    main()
