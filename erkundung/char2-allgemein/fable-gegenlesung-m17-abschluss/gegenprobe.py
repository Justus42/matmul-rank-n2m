# Außerhalb der Stufen, ungeprüft, kein Status.
"""Cross-check of the cubic lemma 3s - w <= u_S <= d + q <= g + 2d on real
binary decompositions of <3,2,m>.

For a binary scheme (u_t, v_t, w_t) we build a scaled frame over GF(2^16):
u' = M u G, v' = G^{-1} v, w' = M^{-T} w with random M in GL3, G in GL2
(this is the moving frame of the sources, specialised at random constants;
the shear by z is part of G), then divide u'_t by u'_t[0][0].  All spaces
J, K', S, C, H, W, I, U_S are computed by linear algebra over GF(2^16) with
the definitions of chatgpt-restprofile-9-11.md, section 0.

Usage: python3 gegenprobe.py SEED FILE [FILE...]
"""
import sys, json, random
import numpy as np

# ---------- GF(2^16), primitive polynomial x^16+x^12+x^3+x+1 ----------
NB = 16; Q = 1 << NB; POLY = 0x1100B
EXP = np.zeros(2 * Q, dtype=np.int64); LOG = np.zeros(Q, dtype=np.int64)
x = 1
for i in range(Q - 1):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x & Q: x ^= POLY
assert x == 1, "polynomial not primitive"
EXP[Q - 1:2 * Q - 2] = EXP[:Q - 1]

def mul(a, b):
    a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
    r = EXP[LOG[a] + LOG[b]]
    return np.where((a == 0) | (b == 0), 0, r)

def inv(a):
    a = np.asarray(a, dtype=np.int64)
    assert np.all(a != 0)
    return EXP[(Q - 1 - LOG[a]) % (Q - 1)]

def matmul(A, B):
    A = np.asarray(A, dtype=np.int64); B = np.asarray(B, dtype=np.int64)
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    for k in range(A.shape[1]):
        out ^= mul(A[:, k:k + 1], B[k:k + 1, :])
    return out

def rref(A):
    """Row-reduced basis of the row space and pivot columns."""
    A = np.array(A, dtype=np.int64).reshape(-1, np.shape(A)[-1] if np.size(A) else 0)
    rows, cols = A.shape; piv = []; r = 0
    for c in range(cols):
        if r == rows: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        p = r + nz[0]
        if p != r: A[[r, p]] = A[[p, r]]
        A[r] = mul(A[r], inv(A[r, c]))
        f = A[:, c].copy(); f[r] = 0
        A ^= mul(f[:, None], A[r][None, :])
        piv.append(c); r += 1
    return A[:r], piv

def rank(A):
    return len(rref(A)[1]) if np.size(A) else 0

def nullspace(A, ncols):
    """Basis (rows) of {x : A x = 0}."""
    if np.size(A) == 0: return np.eye(ncols, dtype=np.int64)
    R, piv = rref(A)
    free = [c for c in range(ncols) if c not in piv]
    N = np.zeros((len(free), ncols), dtype=np.int64)
    for k, f in enumerate(free):
        N[k, f] = 1
        for i, p in enumerate(piv):
            N[k, p] = R[i, f]            # char 2: -x = x
    return N

def span(*Bs):
    Bs = [np.asarray(B, dtype=np.int64) for B in Bs if np.size(B)]
    return rref(np.vstack(Bs))[0]

def mult(vec, B):
    """Coordinatewise product of a vector with every row of B."""
    return mul(np.asarray(vec)[None, :], B) if np.size(B) else B

def stable_part(X, Jb, vecs, r):
    """{h in X : vec*h in J for all vec in vecs}, X and J given by row bases."""
    if len(X) == 0: return X
    ann = nullspace(Jb, r)                       # rows: functionals vanishing on J
    cond = [matmul(mult(v, X), ann.T) for v in vecs]   # dim X x codim
    coef = nullspace(np.hstack(cond).T, len(X))
    return span(matmul(coef, X)) if len(coef) else np.zeros((0, r), dtype=np.int64)

def contained(X, Yb):
    return rank(np.vstack([Yb, X])) == rank(Yb) if len(X) else True

# ---------- input ----------
def load(path):
    if path.endswith('.json'):
        d = json.load(open(path)); m = d['format'][2]
        T = [(np.array(t['u'], dtype=np.int64), np.array(t['v'], dtype=np.int64),
              np.array(t['w'], dtype=np.int64)) for t in d['summanden']]
    else:
        L = open(path).read().split('\n'); m, p, r = map(int, L[0].split())
        assert p == 2
        T = []
        for l in L[1:]:
            if not l.strip(): continue
            u, v, w = l.split()
            T.append((np.array(list(map(int, u))).reshape(3, 2),
                      np.array(list(map(int, v))).reshape(2, m),
                      np.array(list(map(int, w))).reshape(3, m)))
    for u, v, w in T:
        assert set(np.unique(u)) | set(np.unique(v)) | set(np.unique(w)) <= {0, 1}
    return m, T

def brent_ok(m, U, V, Wt):
    """sum_t u[i][j] v[j'][l] w[i'][l'] == delta; U: r x 6, V: r x 2m, Wt: r x 3m."""
    for a in range(6):
        i, j = divmod(a, 2)
        A = mul(U[:, a:a + 1], V)                       # r x 2m
        P = matmul(A.T, Wt)                             # 2m x 3m
        want = np.zeros((2 * m, 3 * m), dtype=np.int64)
        for l in range(m): want[j * m + l, i * m + l] = 1
        if not np.array_equal(P, want): return False
    return True

def randinv(n, rng):
    while True:
        A = np.array([[rng.randrange(Q) for _ in range(n)] for _ in range(n)], dtype=np.int64)
        if rank(A) == n:
            return A, nullspace(np.hstack([A, np.eye(n, dtype=np.int64)]), 2 * n)

def inverse(A):
    n = len(A)
    R, piv = rref(np.hstack([A, np.eye(n, dtype=np.int64)]))
    assert piv == list(range(n))
    return R[:, n:]

def analyse(path, seed):
    rng = random.Random(seed)
    m, T = load(path); r = len(T)
    U0 = np.array([u.reshape(6) for u, v, w in T]); V0 = np.array([v.reshape(2 * m) for u, v, w in T])
    W0 = np.array([w.reshape(3 * m) for u, v, w in T])
    assert brent_ok(m, U0, V0, W0), "input is not a decomposition"
    while True:
        M = randinv(3, rng)[0]; G = randinv(2, rng)[0]
        Mi = inverse(M); Gi = inverse(G)
        us = [matmul(matmul(M, u), G) for u, v, w in T]
        if all(u[0, 0] != 0 for u in us) and G[0, 0] != 0 and mul(G[1, 0], inv(G[0, 0])) not in (0, 1):
            break
    tau = int(mul(G[1, 0], inv(G[0, 0])))
    vs = [matmul(Gi, v) for u, v, w in T]
    ws = [matmul(Mi.T, w) for u, v, w in T]
    lam = np.array([u[0, 0] for u in us])               # = G00 * (M(alpha+tau beta))_0
    us = [mul(u, inv(l)) for u, l in zip(us, lam)]
    ws = [mul(w, l) for w, l in zip(ws, lam)]
    U = np.array([u.reshape(6) for u in us]); V = np.array([v.reshape(2 * m) for v in vs])
    Wt = np.array([w.reshape(3 * m) for w in ws])
    assert brent_ok(m, U, V, Wt), "frame is not a decomposition"
    a = [U[:, 2 * i] for i in range(3)]; b = [U[:, 2 * i + 1] for i in range(3)]
    assert np.all(a[0] == 1)
    c = [b[i] ^ mul(a[i], b[0]) for i in range(3)]
    Om = [t for t in range(r) if c[1][t] or c[2][t]]; Y = [t for t in range(r) if t not in Om]
    for t in range(r):
        assert (np.linalg.matrix_rank(T[t][0].astype(float)) == 2) == (t in Om) or True
    # binary rank check of the original left factor (rank over GF(2))
    def rk2(u):
        rows = {tuple(x) for x in u.tolist()} - {(0, 0)}
        return 0 if not rows else (1 if len(rows) == 1 else 2)
    assert all((rk2(T[t][0]) == 2) == (t in Om) for t in range(r))

    Jb = span(V[:, m:].T)                               # q_k = beta_t(e_{1k})
    Kp = nullspace(Wt.T, r)                             # K' = ker W
    S = span(Jb, mult(a[1], Jb), mult(a[2], Jb))
    C = span(Kp, mult(a[1], Kp), mult(a[2], Kp))
    assert contained(S, Kp)
    H = stable_part(Jb, Jb, a[1:], r)
    W = stable_part(H, H, a[1:], r)
    I = stable_part(W, W, a[1:], r)
    n, s, w = len(H), len(W), len(I)
    dimJ, k, dS, dC = len(Jb), len(Kp), len(S), len(C)
    assert dimJ == m and k == r - 3 * m
    g = k - dS; rho = 3 * m - dS; d = dC - k - rho
    e = 3 * k - 3 * m + n - dC; hs = rho - 3 * n + s; v = n - s
    x = 5 * r - 24 * m
    dim1 = (x == v + g + 2 * d + 2 * e + hs)
    dim2 = (5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hs)
    uS = len(nullspace(S[:, Y].T, dS)) if len(Y) else dS          # S ∩ F^Ω
    u = len(nullspace(Kp[:, Y].T, k)) if len(Y) else k            # K' ∩ F^Ω
    cOm = len(nullspace(C[:, Y].T, dC)) if len(Y) else dC         # C ∩ F^Ω
    q = len(Om) - cOm
    # L0 ∩ S = {f in S : b0 f in C}
    A_ = stable_part(S, C, [b[0]], r); dA = len(A_)

    # normals: Theta∘Delta on W^3 up to signs = sum n_k z_k, n = a x b
    nrm = [mul(a[1], b[2]) ^ mul(a[2], b[1]), c[2], c[1]]
    Nimg = span(*[mult(nk, W) for nk in nrm]) if s else np.zeros((0, r), dtype=np.int64)
    # Fano cubics F_ij(M^{-1} a) evaluated at the frame points
    X = matmul(Mi, np.array(a))                          # 3 x r : M^{-1} a_t
    cub = [mul(mul(X[i], X[j]), X[i] ^ X[j]) for i, j in ((1, 2), (2, 0), (0, 1))]
    cub_zero_on_Y = all(not np.any(f[Y]) for f in cub)
    Cimg = span(*[mult(f, W) for f in cub]) if s else np.zeros((0, r), dtype=np.int64)
    # same mechanism one and two levels up (non-vacuous when n > 0):
    # rank of normals on H^3 is 3n - s (Delta(H^3) lies in J^3_0, Theta injective there);
    # on J^3 only the equality of the two ranks is expected (Delta(J^3) is not in J^3)
    NH = span(*[mult(nk, H) for nk in nrm]) if n else np.zeros((0, r), dtype=np.int64)
    CH = span(*[mult(f, H) for f in cub]) if n else np.zeros((0, r), dtype=np.int64)
    NJ = span(*[mult(nk, Jb) for nk in nrm]); CJ = span(*[mult(f, Jb) for f in cub])
    SP1 = span(S, mult(a[1], S), mult(a[2], S))
    # identity (1): cubic = tau(1+tau) * (alpha x beta)_k * (G00/lam)^3 at every place
    id1 = True
    for t in range(r):
        al, be = T[t][0][:, 0], T[t][0][:, 1]
        sc = mul(G[0, 0], inv(lam[t])); sc3 = mul(mul(sc, sc), sc)
        for kk, (i, j) in enumerate(((1, 2), (2, 0), (0, 1))):
            minor = int(al[i] * be[j] + al[j] * be[i]) % 2
            want = mul(mul(tau, tau ^ 1), sc3) if minor else 0
            id1 &= (int(cub[kk][t]) == int(want))
    res = dict(datei=path.split('/')[-1], seed=seed, m=m, r=r, x=x, Omega=len(Om), Y=len(Y),
               n=n, s=s, w=w, v=v, g=g, d=d, e=e, hstar=hs, DIM1=dim1, DIM2=dim2,
               dimA=dA, u=u, u_S=uS, q=q,
               rk_normalen=len(Nimg), rk_kubiken=len(Cimg), soll_3s_minus_w=3 * s - w,
               kubiken_null_auf_Y=cub_zero_on_Y, identitaet_1=bool(id1),
               kubikbild_in_S=contained(Cimg, S),
               kubikbild_gleich_auf_Omega=(len(Cimg) == 0 or not np.any(Cimg[:, Y])),
               H_ebene='rk Normalen %d, rk Kubiken %d, Soll 3n-s = %d' % (len(NH), len(CH), 3 * n - s),
               J_ebene='rk Normalen %d, rk Kubiken %d' % (len(NJ), len(CJ)),
               ebenen_ok=(len(NH) == len(CH) == 3 * n - s and len(NJ) == len(CJ)
                          and contained(CH, SP1) and contained(CJ, C) and contained(NJ, C)),
               dimA_gleich_d=(dA == d),
               W_P3_in_S=None)
    # W P3 ⊂ S, directly: all monomials of degree <= 3 in a1, a2 times W
    mons = []
    for i in range(4):
        for j in range(4 - i):
            f = np.ones(r, dtype=np.int64)
            for _ in range(i): f = mul(f, a[1])
            for _ in range(j): f = mul(f, a[2])
            mons.append(f)
    res['W_P3_in_S'] = all(contained(mult(f, W), S) for f in mons) if s else True
    res['kette'] = '%d <= %d <= %d <= %d' % (3 * s - w, uS, d + q, g + 2 * d)
    res['kette_gilt'] = (3 * s - w <= uS <= d + q <= g + 2 * d)
    res['q_le_g_plus_d'] = q <= g + d
    return res

if __name__ == '__main__':
    seed = int(sys.argv[1])
    for p in sys.argv[2:]:
        res = analyse(p, seed)
        print(json.dumps(res, ensure_ascii=False))
        sys.stdout.flush()
