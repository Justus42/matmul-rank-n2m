# Außerhalb der Stufen, ungeprüft, kein Status.
"""Cross-check of the quartic (Moore) lemma over F_3 on real decompositions of
<3,2,m> whose coefficients reduce to F_3.

Frame as in fable-gegenlesung-m17-abschluss/gegenprobe.py, but over GF(3^K):
u' = M u G, v' = G^{-1} v, w' = M^{-T} w with random M in GL3, G in GL2
(tau = G10/G00 not in F_3), first column normalised to a0 = 1.
Spaces J, K', S, C and the chain J = J0 > H = J1 > W = J2 > I = J3 > I' = J4,
J_{k+1} = {h in J_k : a1 h, a2 h in J_k}, follow chatgpt-restprofile-9-11.md §0.

Checked per run: Brent before and after the frame change, DIM1, DIM2, the
Moore identity G_ij(M^{-1} a_t) = (tau - tau^3) (alpha x beta)_ij (G00/lam_t)^4
at every place, quartics zero on Y, I P4 inside S, the rank of the normals and
of the quartic multiples on I^3 (both should be 3w - w'), the quartic
multiples of I inside S ∩ F^Omega, and the chain 3w - w' <= u_S <= d+q <= g+2d.
Non-vacuous substitutes one and two levels up: on W^3 and H^3 the normals and
the quartic multiples have the same rank 3 dim J_k - dim J_{k+1}.

Usage: python3 gegenprobe_f3.py SEED FILE [FILE...]
"""
import sys, json, random
from fractions import Fraction
import numpy as np
from gf import GF

P = 3
F = GF(P, 9)
add, sub, mul, inv = F.add, F.sub, F.mul, F.inv
PAIRS = ((1, 2), (2, 0), (0, 1))


def red(x):
    """Reduce a rational (string or int) modulo 3."""
    fr = Fraction(str(x))
    a, b = fr.numerator % P, fr.denominator % P
    assert b != 0, "denominator divisible by 3"
    return (a * pow(b, P - 2, P)) % P


def load(path):
    d = json.load(open(path))
    m = d.get('format', [None, None, d.get('m')])[2]
    terms = d['summanden'] if 'summanden' in d else d['terms']
    T = []
    for t in terms:
        T.append(tuple(np.array([[red(x) for x in row] for row in t[k]], dtype=np.int64)
                       for k in 'uvw'))
    return m, T


def brent_ok(m, U, V, Wt):
    for a in range(6):
        i, j = divmod(a, 2)
        A = mul(U[:, a:a + 1], V)
        Pm = F.matmul(A.T, Wt)
        want = np.zeros((2 * m, 3 * m), dtype=np.int64)
        for l in range(m): want[j * m + l, i * m + l] = 1
        if not np.array_equal(Pm, want): return False
    return True


def mult(vec, B):
    B = np.asarray(B, dtype=np.int64)
    return mul(np.asarray(vec)[None, :], B) if B.size else B


def contained(X, Yb):
    X = np.asarray(X)
    if X.size == 0 or len(X) == 0: return True
    return F.rank(np.vstack([Yb, X])) == F.rank(Yb)


def stable_part(X, vecs, r):
    """{h in X : vec*h in X for all vec in vecs}."""
    if len(X) == 0: return X
    ann = F.nullspace(X, r)
    if len(ann) == 0: return X
    cond = [F.matmul(mult(v, X), ann.T) for v in vecs]
    coef = F.nullspace(np.hstack(cond).T, len(X))
    return F.span(F.matmul(coef, X)) if len(coef) else np.zeros((0, r), dtype=np.int64)


def stable_in(X, Jb, vecs, r):
    """{h in X : vec*h in J}."""
    if len(X) == 0: return X
    ann = F.nullspace(Jb, r)
    cond = [F.matmul(mult(v, X), ann.T) for v in vecs]
    coef = F.nullspace(np.hstack(cond).T, len(X))
    return F.span(F.matmul(coef, X)) if len(coef) else np.zeros((0, r), dtype=np.int64)


def dim_on_omega(X, Y):
    """dim (X ∩ F^Omega) for a row basis X."""
    if len(X) == 0: return 0
    if not Y: return len(X)
    return len(F.nullspace(X[:, Y].T, len(X)))


def rk_left(u):
    return F.rank(u)


def analyse(path, seed):
    rng = random.Random(seed)
    m, T = load(path); r = len(T)
    U0 = np.array([u.reshape(6) for u, v, w in T]); V0 = np.array([v.reshape(2 * m) for u, v, w in T])
    W0 = np.array([w.reshape(3 * m) for u, v, w in T])
    assert brent_ok(m, U0, V0, W0), "input is not a decomposition over F_3"
    assert all(np.any(u) for u, v, w in T), "zero left factor"

    def randinv(n):
        while True:
            A = np.array([[rng.randrange(F.N) for _ in range(n)] for _ in range(n)], dtype=np.int64)
            if F.rank(A) == n: return A
    while True:
        M = randinv(3); G = randinv(2)
        us = [F.matmul(F.matmul(M, u), G) for u, v, w in T]
        if G[0, 0] == 0 or not all(u[0, 0] != 0 for u in us): continue
        tau = int(mul(G[1, 0], inv(G[0, 0])))
        if int(F.pw(tau, 3)) != tau: break
    Mi = F.inverse(M); Gi = F.inverse(G)
    vs = [F.matmul(Gi, v) for u, v, w in T]
    ws = [F.matmul(Mi.T, w) for u, v, w in T]
    lam = np.array([u[0, 0] for u in us])
    us = [mul(u, inv(l)) for u, l in zip(us, lam)]
    ws = [mul(w, l) for w, l in zip(ws, lam)]
    U = np.array([u.reshape(6) for u in us]); V = np.array([v.reshape(2 * m) for v in vs])
    Wt = np.array([w.reshape(3 * m) for w in ws])
    assert brent_ok(m, U, V, Wt), "frame is not a decomposition"
    a = [U[:, 2 * i] for i in range(3)]; b = [U[:, 2 * i + 1] for i in range(3)]
    assert np.all(a[0] == 1)
    c = [sub(b[i], mul(a[i], b[0])) for i in range(3)]
    Om = [t for t in range(r) if c[1][t] or c[2][t]]; Y = [t for t in range(r) if t not in Om]
    assert all((rk_left(T[t][0]) == 2) == (t in Om) for t in range(r))

    Jb = F.span(V[:, m:].T)
    Kp = F.nullspace(Wt.T, r)
    S = F.span(Jb, mult(a[1], Jb), mult(a[2], Jb))
    C = F.span(Kp, mult(a[1], Kp), mult(a[2], Kp))
    assert contained(S, Kp)
    chain = [Jb]
    for _ in range(4):
        chain.append(stable_part(chain[-1], a[1:], r))
    H, W, I, I2 = chain[1], chain[2], chain[3], chain[4]
    n, s, w, w2 = len(H), len(W), len(I), len(I2)
    dimJ, k, dS, dC = len(Jb), len(Kp), len(S), len(C)
    assert dimJ == m and k == r - 3 * m
    g = k - dS; rho = 3 * m - dS; d = dC - k - rho
    e = 3 * k - 3 * m + n - dC; hs = rho - 3 * n + s; v = n - s
    x = 5 * r - 24 * m
    dim1 = (x == v + g + 2 * d + 2 * e + hs)
    dim2 = (5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * hs)
    uS = dim_on_omega(S, Y)
    cOm = dim_on_omega(C, Y)
    q = len(Om) - cOm
    A_ = stable_in(S, C, [b[0]], r); dA = len(A_)

    # normal a x b with a0 = 1
    nrm = [sub(mul(a[1], b[2]), mul(a[2], b[1])), sub(mul(a[2], b[0]), b[2]), sub(b[1], mul(a[1], b[0]))]
    X = F.matmul(Mi, np.array(a))
    quart = [sub(mul(F.pw(X[i], 3), X[j]), mul(X[i], F.pw(X[j], 3))) for i, j in PAIRS]
    quart_zero_on_Y = all(not np.any(f[Y]) for f in quart)
    # Moore identity at every place
    fac = sub(tau, F.pw(tau, 3)); ok_id = True
    for t in range(r):
        al, be = T[t][0][:, 0], T[t][0][:, 1]
        sc = mul(G[0, 0], inv(lam[t])); sc4 = F.pw(sc, 4)
        for kk, (i, j) in enumerate(PAIRS):
            minor = (int(al[i]) * int(be[j]) - int(al[j]) * int(be[i])) % P
            want = int(mul(mul(fac, minor), sc4))
            ok_id &= (int(quart[kk][t]) == want)

    def img(vecs, X):
        return F.span(*[mult(f, X) for f in vecs]) if len(X) else np.zeros((0, r), dtype=np.int64)

    res = dict(datei=path.split('/')[-1], seed=seed, m=m, r=r, x=x, Omega=len(Om), Y=len(Y),
               n=n, s=s, w=w, w_strich=w2, v=v, g=g, d=d, e=e, hstar=hs, DIM1=dim1, DIM2=dim2,
               dimA_gleich_d=(dA == d), u_S=uS, q=q,
               moore_identitaet=bool(ok_id), quartiken_null_auf_Y=quart_zero_on_Y)
    # level I (the lemma itself)
    NI, QI = img(nrm, I), img(quart, I)
    res['I_ebene'] = 'rk Normalen %d, rk Quartiken %d, Soll 3w-w\' = %d' % (len(NI), len(QI), 3 * w - w2)
    res['quartikbild_I_in_S_und_Omega'] = (contained(QI, S) and (len(QI) == 0 or not np.any(QI[:, Y])))
    mons = []
    for i in range(5):
        for j in range(5 - i):
            mons.append(mul(F.pw(a[1], i), F.pw(a[2], j)))
    res['I_P4_in_S'] = all(contained(mult(f, I), S) for f in mons) if w else True
    # levels W and H (non-vacuous substitutes)
    SP1 = F.span(S, mult(a[1], S), mult(a[2], S))
    NW, QW = img(nrm, W), img(quart, W)
    NH, QH = img(nrm, H), img(quart, H)
    res['W_ebene'] = 'rk Normalen %d, rk Quartiken %d, Soll 3s-w = %d, Quartikbild in S P1: %s' % (
        len(NW), len(QW), 3 * s - w, contained(QW, SP1))
    res['H_ebene'] = 'rk Normalen %d, rk Quartiken %d, Soll 3n-s = %d' % (len(NH), len(QH), 3 * n - s)
    res['ebenen_ok'] = (len(NI) == len(QI) == 3 * w - w2 and len(NW) == len(QW) == 3 * s - w
                        and len(NH) == len(QH) == 3 * n - s and contained(QW, SP1))
    res['kette'] = '%d <= %d <= %d <= %d' % (3 * w - w2, uS, d + q, g + 2 * d)
    res['kette_gilt'] = (3 * w - w2 <= uS <= d + q <= g + 2 * d)
    res['N1_w_ge_s_minus_2v'] = (w >= s - 2 * v)
    return res


if __name__ == '__main__':
    seed = int(sys.argv[1])
    for p in sys.argv[2:]:
        print(json.dumps(analyse(p, seed), ensure_ascii=False)); sys.stdout.flush()
