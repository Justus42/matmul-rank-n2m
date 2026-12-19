# Begleitchat: full Brent check of the projective commutator restricted to a
# chosen projective support S (Dot, Fourier interim report, section 1):
# R(<n,p,|S|>) <= (n+p)|S| + sum_e c_e(S), q prime, q >= 3, d = 1.
# The boundary operator U_e restricted from S to S is factored by row reduction;
# its rank is compared with c_e(S). The tensor is compared in full mod q.
import itertools, random, numpy as np

def rref(M, q):
    A = M.copy() % q; piv = []; r = 0
    for c in range(A.shape[1]):
        pr = next((i for i in range(r, A.shape[0]) if A[i, c]), None)
        if pr is None: continue
        A[[r, pr]] = A[[pr, r]]; A[r] = (A[r] * pow(int(A[r, c]), -1, q)) % q
        f = A[:, c].copy(); f[r] = 0; A = (A - np.outer(f, A[r])) % q
        piv.append(c); r += 1
        if r == A.shape[0]: break
    return A[:r], piv

def inv_mod(M, q):
    n = M.shape[0]
    A, piv = rref(np.concatenate([M % q, np.eye(n, dtype=np.int64)], 1), q)
    assert piv[:n] == list(range(n))
    return A[:, n:]

def check_S(n, p, q, Ssel, d=1):
    s = n * p; allm = list(itertools.product(range(q), repeat=s))
    mons = {c: [v for v in allm if (sum(v) - c) % (q - 1) == 0 and (sum(v) > 0 or c % (q - 1) == 0)]
            for c in range(q - 1)}
    idx = {c: {v: j for j, v in enumerate(mons[c])} for c in mons}
    pts = [x for x in allm if next((a for a in x if a), 0) == 1]; Ns = len(pts)
    c1, c2, c0 = d % (q - 1), (d + 1) % (q - 1), (d - 1) % (q - 1)
    evm = lambda c, P: np.array([[np.prod([pow(a, b, q) for a, b in zip(x, v)]) % q for v in mons[c]]
                                 for x in P], dtype=np.int64)
    P2 = pts + ([tuple([0] * s)] if c2 == 0 else [])
    Int2 = inv_mod(evm(c2, P2), q)[:, :Ns]; Ev1 = evm(c1, pts); Int1 = inv_mod(Ev1, q); Ev0 = evm(c0, pts)
    def der(c, e):
        cc = (c - 1) % (q - 1); M = np.zeros((len(mons[cc]), len(mons[c])), dtype=np.int64)
        for j, v in enumerate(mons[c]):
            if v[e]: w = list(v); w[e] -= 1; M[idx[cc][tuple(w)], j] = v[e] % q
        return M
    def Uop(e):
        M = np.zeros((len(mons[c1]),) * 2, dtype=np.int64)
        for j, v in enumerate(mons[c1]):
            if v[e] == q - 1:
                w = list(v); w[e] = 0; w = tuple(w)
                if sum(w) > 0: M[idx[c1][w], j] = 1
        return M
    S = [i for i, x in enumerate(pts) if Ssel(x)]; m = len(S)
    Ev1S = Ev1[S]; Int1S = Int1[:, S]; X = np.array(pts, dtype=np.int64)
    U, V, W = [], [], []
    D2 = {e: der(c2, e) for e in range(s)}; D1 = {e: der(c1, e) for e in range(s)}
    for a, xi in enumerate(S):
        for k in range(p):
            v = np.zeros(p * m, dtype=np.int64); v[k * m + a] = 1
            w = np.zeros(n * m, dtype=np.int64)
            for i in range(n): w[i * m:(i + 1) * m] = (Ev1S @ ((D2[i * p + k] @ Int2[:, xi]) % q)) % q
            U.append(X[xi].copy()); V.append(v); W.append(w)
        for i in range(n):
            v = np.zeros(p * m, dtype=np.int64)
            for k in range(p): v[k * m:(k + 1) * m] = (Ev0[xi] @ D1[i * p + k] @ Int1S) % q
            w = np.zeros(n * m, dtype=np.int64); w[i * m + a] = q - 1
            U.append(X[xi].copy()); V.append(v); W.append(w)
    ranks = []; ce = []
    for e in range(s):
        i, k = divmod(e, p)
        Me = (Ev1S @ Uop(e) @ Int1S) % q
        Rm, piv = rref(Me, q); L = Me[:, piv]; ranks.append(len(piv))
        proj = {tuple(c for j, c in enumerate(pts[xi]) if j != e) for xi in S}
        ce.append(len({min(tuple((c * t) % q for c in pr) for t in range(1, q)) for pr in proj if any(pr)}))
        for t in range(len(piv)):
            u = np.zeros(s, dtype=np.int64); u[e] = 1
            v = np.zeros(p * m, dtype=np.int64); v[k * m:(k + 1) * m] = Rm[t]
            w = np.zeros(n * m, dtype=np.int64); w[i * m:(i + 1) * m] = (-L[:, t]) % q
            U.append(u); V.append(v); W.append(w)
    U = np.array(U); V = np.array(V); W = np.array(W).T
    T = np.einsum('ra,rb,cr->abc', U, V, W) % q
    Tt = np.zeros((s, p * m, n * m), dtype=np.int64)
    for i in range(n):
        for k in range(p):
            for j in range(m): Tt[i * p + k, k * m + j, i * m + j] = 1
    return dict(m=m, R=len(U), formula=(n + p) * m + sum(ce), boundary_rank=sum(ranks), c_e=sum(ce),
                ok=bool((T == Tt).all()))

if __name__ == "__main__":
    torus = lambda x: all(x)
    cases = [(2, 2, 5, 'torus', torus), (2, 2, 3, 'torus', torus), (2, 2, 7, 'torus', torus),
             (3, 2, 3, 'torus', torus),
             (2, 2, 5, 'random 60%', lambda x, r=random.Random(7): r.random() < 0.6),
             (2, 2, 3, 'random 50%', lambda x, r=random.Random(3): r.random() < 0.5),
             (3, 2, 3, 'random 50%', lambda x, r=random.Random(5): r.random() < 0.5)]
    for n, p, q, name, sel in cases:
        print(n, p, q, name, check_S(n, p, q, sel))
