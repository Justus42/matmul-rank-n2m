#!/usr/bin/env python3
"""S7-02: numerical sanity check of the linear-algebra steps used in the
replacement for K-23 / K-27 to K-31 (report section 4), on real algorithms.

It reads the stored algorithms verfahren/3x2x{5,6,7}-r*-hk71.json, applies a
random change of basis (S, T) over GF(p), scales (K-12) and computes, exactly
mod p:
  dim K', dim J, dim f0(N), dim f0(S^), dim K'', dim J30,
  dim of the Koszul image kappa(f0(N)^3) and whether it lies in J30,
  dim of the Koszul image kappa(J^3) and whether it lies in ker(sigma),
  whether Theta(kappa(f0(N)^3)) lies in K'',
and checks the identities
  (1) dim K'' <= 3 dim K' - 3m + dim f0(N)      (Koszul bound, new)
  (2) dim K'' >= r - dim K'                     (K-24)
  (3) dim kappa(f0(N)^3) = 3 dim f0(N) - dim f0(S^)  (new)
  (4) f0(N) = W + a1 W + a2 W  with W = f0(S^)  if dim f0(N) = dim W + 2
These are general facts for any scaled algorithm; the HK algorithms are not
in the equality case, so equality in (1), (2) is not expected here.
Usage: python3 linalg_check.py [seed] [trials]
"""
import json, os, random, sys

P = 1000003


def inv(a):
    return pow(a % P, P - 2, P)


def rref(rows, ncols):
    """Row-reduce a list of rows (lists mod P). Returns (basis rows, pivots)."""
    M = [list(r) for r in rows]
    piv = []
    rk = 0
    for c in range(ncols):
        pr = None
        for i in range(rk, len(M)):
            if M[i][c] % P:
                pr = i
                break
        if pr is None:
            continue
        M[rk], M[pr] = M[pr], M[rk]
        iv = inv(M[rk][c])
        M[rk] = [(x * iv) % P for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % P:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    return M[:rk], piv


def span(vecs, n):
    return rref(vecs, n)[0] if vecs else []


def dim(vecs, n):
    return len(span(vecs, n))


def contains(basis, vecs, n):
    d = len(basis)
    return dim(basis + list(vecs), n) == d


def nullspace(rows, ncols):
    """Basis of {x : rows * x = 0}."""
    R, piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for i, c in enumerate(piv):
            x[c] = (-R[i][f]) % P
        basis.append(x)
    return basis


def intersect(A, B, n):
    """Intersection of spans of A and B (lists of vectors)."""
    if not A or not B:
        return []
    # solve sum x_i A_i - sum y_j B_j = 0
    cols = [list(a) for a in A] + [[(-b) % P for b in bb] for bb in B]
    rows = [[cols[k][i] for k in range(len(cols))] for i in range(n)]
    ns = nullspace(rows, len(cols))
    out = []
    for x in ns:
        v = [0] * n
        for k in range(len(A)):
            if x[k]:
                v = [(vi + x[k] * ai) % P for vi, ai in zip(v, A[k])]
        out.append(v)
    return span(out, n)


def mul(a, v):
    return [(x * y) % P for x, y in zip(a, v)]


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % P
             for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inv2(T):
    a, b = T[0]
    c, d = T[1]
    det = (a * d - b * c) % P
    i = inv(det)
    return [[d * i % P, (-b) * i % P], [(-c) * i % P, a * i % P]]


def inv3(S):
    # adjugate / det
    def minor(i, j):
        m = [[S[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    det = sum(((-1) ** j) * S[0][j] * minor(0, j) for j in range(3)) % P
    if det == 0:
        return None
    i = inv(det)
    return [[((-1) ** (r + c)) * minor(c, r) * i % P for c in range(3)]
            for r in range(3)]


def coef(x):
    """Coefficient string 'a' or 'a/b' -> element of GF(P)."""
    if "/" in x:
        num, den = x.split("/")
        return int(num) * inv(int(den)) % P
    return int(x) % P


def check(path, rng):
    D = json.load(open(path))
    n, k, m, r = D["n"], D["k"], D["m"], D["rank"]
    assert n == 3 and k == 2
    prods = D["products"]
    while True:
        S = [[rng.randrange(P) for _ in range(3)] for _ in range(3)]
        T = [[rng.randrange(P) for _ in range(2)] for _ in range(2)]
        Si = inv3(S)
        if Si is None or (T[0][0] * T[1][1] - T[0][1] * T[1][0]) % P == 0:
            continue
        Ti = inv2(T)
        us, vs, ws = [], [], []
        ok = True
        for pr in prods:
            u = [[coef(x) for x in row] for row in pr["u"]]
            v = [[coef(x) for x in row] for row in pr["v"]]
            w = [[coef(x) for x in row] for row in pr["w"]]
            u2 = matmul(matmul(transpose(S), u), transpose(T))  # S^T u T^T
            v2 = matmul(transpose(Ti), v)                         # T^{-T} v
            w2 = matmul(Si, w)                                    # S^{-1} w
            s = u2[0][0]
            if s == 0:
                ok = False
                break
            si = inv(s)
            us.append([[x * si % P for x in row] for row in u2])
            vs.append(v2)
            ws.append([[x * s % P for x in row] for row in w2])
        if ok:
            break
    # verify the Brent equations of the transformed, scaled algorithm
    for i in range(3):
        for j in range(2):
            for j2 in range(2):
                for l in range(m):
                    for i2 in range(3):
                        for l2 in range(m):
                            val = sum(us[t][i][j] * vs[t][j2][l] * ws[t][i2][l2]
                                      for t in range(r)) % P
                            exp = 1 if (j == j2 and i == i2 and l == l2) else 0
                            assert val == exp, "Brent equation fails"
    a = [[us[t][i][0] for t in range(r)] for i in range(3)]
    b = [[us[t][i][1] for t in range(r)] for i in range(3)]
    q = [[vs[t][1][kk] for t in range(r)] for kk in range(m)]
    assert all(x == 1 for x in a[0])
    # K' = ker W, W(v) = sum_t v_t C_t  (3m linear forms)
    Wrows = [[ws[t][i][l] for t in range(r)] for i in range(3) for l in range(m)]
    Kp = nullspace(Wrows, r)
    J = span(q, r)
    a1, a2 = a[1], a[2]
    # f0(N) = {j in J : a1 j, a2 j in J}; parametrize j = sum y_k q_k
    def sub_module(Bvecs, target):
        # {x in span(Bvecs) : a1 x, a2 x in span(target)}
        out = Bvecs
        for ai in (a1, a2):
            img = [mul(ai, x) for x in out]
            # solve: sum c_k img_k in span(target)
            # use complement: pick linear functionals vanishing on target
            ann = nullspace(target, r) if target else [[1 if i == j else 0 for i in range(r)] for j in range(r)]
            # rows: ann functionals applied to img_k
            rows = [[sum(f[t] * im[t] for t in range(r)) % P for im in img] for f in ann]
            cs = nullspace(rows, len(out)) if rows else [[1 if i == j else 0 for i in range(len(out))] for j in range(len(out))]
            new = []
            for c in cs:
                v = [0] * r
                for kk, ck in enumerate(c):
                    if ck:
                        v = [(vi + ck * xi) % P for vi, xi in zip(v, out[kk])]
                new.append(v)
            out = span(new, r)
        return out
    f0N = sub_module(J, J)
    W = sub_module(f0N, f0N)
    Kpp = span(Kp + [mul(a1, x) for x in Kp] + [mul(a2, x) for x in Kp], r)
    # J30 inside J^3 (vectors of length 3r)
    # J30 = {(j0,j1,j2) in J^3 : j0 + a1 j1 + a2 j2 = 0}
    # parametrize by coefficient vectors in J-basis
    Jb = J
    nJ = len(Jb)
    gens = [Jb[i] for i in range(nJ)] + [mul(a1, Jb[i]) for i in range(nJ)] + [mul(a2, Jb[i]) for i in range(nJ)]
    rows = [[g[t] for g in gens] for t in range(r)]
    cs = nullspace(rows, 3 * nJ)
    J30 = []
    for c in cs:
        trip = []
        for blk in range(3):
            v = [0] * r
            for kk in range(nJ):
                ck = c[blk * nJ + kk]
                if ck:
                    v = [(vi + ck * xi) % P for vi, xi in zip(v, Jb[kk])]
            trip.extend(v)
        J30.append(trip)
    J30 = span(J30, 3 * r)

    def kappa(h01, h02, h12):
        j0 = [(x + y) % P for x, y in zip(mul(a1, h01), mul(a2, h02))]
        j1 = [(-x + y) % P for x, y in zip(h01, mul(a2, h12))]
        j2 = [(-x - y) % P for x, y in zip(h02, mul(a1, h12))]
        return j0 + j1 + j2
    z = [0] * r
    def koszul_image(B):
        out = []
        for h in B:
            out.append(kappa(h, z, z))
            out.append(kappa(z, h, z))
            out.append(kappa(z, z, h))
        return span(out, 3 * r)
    KosN = koszul_image(f0N)
    KosJ = koszul_image(J)
    # Koszul(J) inside K'^3 and in ker sigma
    KpB = Kp
    inKp3 = all(contains(KpB, [v[0:r], v[r:2*r], v[2*r:3*r]], r) for v in KosJ)
    sig0 = all(all(((v[t] + a1[t] * v[r + t] + a2[t] * v[2 * r + t]) % P) == 0
                   for t in range(r)) for v in KosJ)
    # Theta(kappa(f0N^3)) in K''
    def theta(v):
        return [(b[0][t] * v[t] + b[1][t] * v[r + t] + b[2][t] * v[2 * r + t]) % P
                for t in range(r)]
    thK = all(contains(Kpp, [theta(v)], r) for v in KosN)
    dK, dJ, dN, dW, dKpp, dJ30 = len(Kp), len(J), len(f0N), len(W), len(Kpp), len(J30)
    WP1 = span(W + [mul(a1, x) for x in W] + [mul(a2, x) for x in W], r)
    rk_alpha = []
    for t in range(r):
        c1 = (b[1][t] - a[1][t] * b[0][t]) % P
        c2 = (b[2][t] - a[2][t] * b[0][t]) % P
        rk_alpha.append(1 if (c1 == 0 and c2 == 0) else 2)
    res = {
        "file": os.path.basename(path), "m": m, "r": r,
        "dimK'": dK, "dimJ": dJ, "dimf0N": dN, "dimf0S": dW,
        "dimK''": dKpp, "dimJ30": dJ30,
        "dimKos(f0N)": len(KosN), "Kos(f0N)<=J30": contains(J30, KosN, 3 * r),
        "dimKos(J)": len(KosJ), "Kos(J)<=K'^3": inKp3, "sigma(Kos(J))=0": sig0,
        "Theta(Kos(f0N))<=K''": thK,
        "(1) dimK''<=3dimK'-3m+dimf0N": dKpp <= 3 * dK - 3 * m + dN,
        "bound(1)": 3 * dK - 3 * m + dN,
        "(2) dimK''>=r-dimK'": dKpp >= r - dK,
        "(3) dimKos(f0N)=3dimf0N-dimf0S": len(KosN) == 3 * dN - dW,
        "(4) f0N=W*P1 (if dimf0N=dimW+2)": (dN != dW + 2) or (len(WP1) == dN and contains(f0N, WP1, r)),
        "#rank1": rk_alpha.count(1), "#rank2": rk_alpha.count(2),
    }
    return res


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261129
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.normpath(os.path.join(here, "..", ".."))
    rng = random.Random(seed)
    print(f"p = {P}, seed = {seed}, trials = {trials}")
    for name in ["3x2x5-r25-hk71.json", "3x2x6-r30-hk71.json", "3x2x7-r35-hk71.json"]:
        for _ in range(trials):
            res = check(os.path.join(root, "verfahren", name), rng)
            print(res)
