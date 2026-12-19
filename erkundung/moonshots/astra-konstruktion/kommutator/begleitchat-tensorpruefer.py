# Begleitchat: full Brent check of the projective commutator construction
# R(<n,p,N_s>) <= (n+p) N_s + s N_{s-1} over F_q (q prime, q >= 3), d = 1.
# Builds the factor matrices U, V, W explicitly and compares the tensor mod q.
import itertools, sys, numpy as np

def inv_mod(M, q):
    n = M.shape[0]; A = np.concatenate([M % q, np.eye(n, dtype=np.int64)], 1)
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r, c] % q)
        A[[c, piv]] = A[[piv, c]]; A[c] = (A[c] * pow(int(A[c, c]), -1, q)) % q
        f = A[:, c].copy(); f[c] = 0
        A = (A - np.outer(f, A[c])) % q
    return A[:, n:]

def check(n, p, q, d=1):
    s = n * p
    allm = list(itertools.product(range(q), repeat=s))
    mons = {c: [v for v in allm if (sum(v) - c) % (q - 1) == 0 and (sum(v) > 0 or c % (q - 1) == 0)]
            for c in range(q - 1)}
    idx = {c: {v: j for j, v in enumerate(mons[c])} for c in mons}
    pts = [x for x in allm if next((a for a in x if a), 0) == 1]; Ns = len(pts)
    c1 = d % (q - 1); c2 = (d + 1) % (q - 1); c0 = (d - 1) % (q - 1)
    m = len(mons[c1]); assert m == Ns
    def evm(c, P):
        return np.array([[np.prod([pow(a, b, q) for a, b in zip(x, v)]) % q for v in mons[c]] for x in P],
                        dtype=np.int64)
    P2 = pts + ([tuple([0] * s)] if c2 == 0 else [])
    Int2 = inv_mod(evm(c2, P2), q)[:, :Ns]      # value at the origin is 0
    Int1 = inv_mod(evm(c1, pts), q)
    Ev1 = evm(c1, pts); Ev0 = evm(c0, pts)
    def der(c, e):
        cc = (c - 1) % (q - 1); M = np.zeros((len(mons[cc]), len(mons[c])), dtype=np.int64)
        for j, v in enumerate(mons[c]):
            if v[e]:
                w = list(v); w[e] -= 1; M[idx[cc][tuple(w)], j] = v[e] % q
        return M % q
    D2 = {e: der(c2, e) for e in range(s)}; D1 = {e: der(c1, e) for e in range(s)}
    U, V, W = [], [], []
    X = np.array(pts, dtype=np.int64)
    # A entry e = i*p+k; B entry k*m+j; C entry i*m+j
    for xi in range(Ns):
        for k in range(p):
            v = np.zeros(p * m, dtype=np.int64); v[k * m:(k + 1) * m] = Ev1[xi]
            w = np.zeros(n * m, dtype=np.int64)
            for i in range(n): w[i * m:(i + 1) * m] = (D2[i * p + k] @ Int2[:, xi]) % q
            U.append(X[xi].copy()); V.append(v); W.append(w)
        for i in range(n):
            v = np.zeros(p * m, dtype=np.int64)
            for k in range(p): v[k * m:(k + 1) * m] = (Ev0[xi] @ D1[i * p + k]) % q
            w = np.zeros(n * m, dtype=np.int64); w[i * m:(i + 1) * m] = (-Int1[:, xi]) % q
            U.append(X[xi].copy()); V.append(v); W.append(w)
    nb = 0
    for e in range(s):
        i, k = divmod(e, p)
        for j, v0 in enumerate(mons[c1]):
            if v0[e] == q - 1:
                mu = list(v0); mu[e] = 0; mu = tuple(mu)
                if sum(mu) == 0: continue
                u = np.zeros(s, dtype=np.int64); u[e] = 1
                v = np.zeros(p * m, dtype=np.int64); v[k * m + j] = 1
                w = np.zeros(n * m, dtype=np.int64); w[i * m + idx[c1][mu]] = q - 1
                U.append(u); V.append(v); W.append(w); nb += 1
    U = np.array(U); V = np.array(V); W = np.array(W).T; R = len(U)
    T = np.einsum('ra,rb,cr->abc', U, V, W) % q
    Tt = np.zeros((s, p * m, n * m), dtype=np.int64)
    for i in range(n):
        for k in range(p):
            for j in range(m): Tt[i * p + k, k * m + j, i * m + j] = 1
    Ns1 = (q ** (s - 1) - 1) // (q - 1)
    return dict(n=n, p=p, q=q, m=m, R=R, formula=(n + p) * Ns + s * Ns1, boundary=nb,
                ok=bool((T == Tt).all()), coefficients=T.size)

if __name__ == "__main__":
    for n, p, q in [(2, 2, 3), (2, 2, 5), (3, 2, 3), (2, 2, 7)]:
        print(check(n, p, q))
