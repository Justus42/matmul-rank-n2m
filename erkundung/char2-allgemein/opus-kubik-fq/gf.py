# Außerhalb der Stufen, ungeprüft, kein Status.
"""Small GF(p^k) arithmetic on numpy integer arrays (elements encoded as
integers 0..p^k-1, base-p digits = coefficients of the polynomial basis).
Multiplication via log/exp tables, addition digit-wise."""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    # a, b: coefficient lists (low first), mod: monic, degree k
    k = len(mod) - 1
    res = [0] * (2 * k)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    for d in range(len(res) - 1, k - 1, -1):
        c = res[d]
        if c:
            for i in range(k + 1):
                res[d - k + i] = (res[d - k + i] - c * mod[i]) % p
    return res[:k]


class GF:
    def __init__(self, p, k):
        self.p, self.k, self.N = p, k, p ** k
        self.P = np.array([p ** i for i in range(k)], dtype=np.int64)
        D = np.zeros((self.N, k), dtype=np.int64)
        for x in range(self.N):
            y = x
            for i in range(k):
                D[x, i] = y % p; y //= p
        self.D = D
        EXP, LOG = self._tables()
        EXP[self.N - 1:2 * self.N - 2] = EXP[:self.N - 1]
        self.EXP, self.LOG = EXP, LOG

    def _tables(self):
        p, k, N = self.p, self.k, self.N
        if k == 1:
            for gnr in range(1, p):
                EXP = np.zeros(2 * N, dtype=np.int64); LOG = np.full(N, -1, dtype=np.int64)
                x, ok = 1, True
                for i in range(N - 1):
                    if LOG[x] != -1: ok = False; break
                    EXP[i] = x; LOG[x] = i; x = x * gnr % p
                if ok:
                    self.mod = [-gnr % p, 1]
                    return EXP, LOG
        for tail in itertools.product(range(p), repeat=k):
            mod = list(tail) + [1]
            if mod[0] == 0:
                continue
            EXP = np.zeros(2 * N, dtype=np.int64); LOG = np.full(N, -1, dtype=np.int64)
            cur = [1] + [0] * (k - 1); ok = True
            for i in range(N - 1):
                code = int(np.dot(cur, self.P))
                if LOG[code] != -1: ok = False; break
                EXP[i] = code; LOG[code] = i
                cur = _polymulmod(cur, [0, 1], mod, p)
            if ok and int(np.dot(cur, self.P)) == 1:
                self.mod = mod
                return EXP, LOG
        raise ValueError("no primitive polynomial")

    def add(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        return ((self.D[a] + self.D[b]) % self.p) @ self.P

    def neg(self, a):
        a = np.asarray(a, dtype=np.int64)
        return ((-self.D[a]) % self.p) @ self.P

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        r = self.EXP[self.LOG[np.where(a == 0, 1, a)] + self.LOG[np.where(b == 0, 1, b)]]
        return np.where((a == 0) | (b == 0), 0, r)

    def inv(self, a):
        a = np.asarray(a, dtype=np.int64)
        assert np.all(a != 0)
        return self.EXP[(self.N - 1 - self.LOG[a]) % (self.N - 1)]

    def pw(self, a, e):
        out = np.ones_like(np.asarray(a, dtype=np.int64))
        for _ in range(e):
            out = self.mul(out, a)
        return out

    def from_int(self, x):
        """Embed an integer of the prime field."""
        return np.asarray(x, dtype=np.int64) % self.p

    # ---------- linear algebra ----------
    def matmul(self, A, B):
        A = np.asarray(A, dtype=np.int64); B = np.asarray(B, dtype=np.int64)
        out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for k in range(A.shape[1]):
            out = self.add(out, self.mul(A[:, k:k + 1], B[k:k + 1, :]))
        return out

    def rref(self, A):
        A = np.array(A, dtype=np.int64)
        if A.ndim == 1: A = A[None, :]
        rows, cols = A.shape; piv = []; r = 0
        for c in range(cols):
            if r == rows: break
            nz = np.nonzero(A[r:, c])[0]
            if len(nz) == 0: continue
            pr = r + nz[0]
            if pr != r: A[[r, pr]] = A[[pr, r]]
            A[r] = self.mul(A[r], self.inv(A[r, c]))
            f = A[:, c].copy(); f[r] = 0
            nzr = np.nonzero(f)[0]
            if len(nzr):
                A[nzr] = self.sub(A[nzr], self.mul(f[nzr, None], A[r][None, :]))
            piv.append(c); r += 1
        return A[:r], piv

    def rank(self, A):
        A = np.asarray(A)
        return len(self.rref(A)[1]) if A.size else 0

    def nullspace(self, A, ncols):
        A = np.asarray(A, dtype=np.int64)
        if A.size == 0: return np.eye(ncols, dtype=np.int64)
        R, piv = self.rref(A)
        free = [c for c in range(ncols) if c not in piv]
        N = np.zeros((len(free), ncols), dtype=np.int64)
        for k, f in enumerate(free):
            N[k, f] = 1
            for i, pc in enumerate(piv):
                N[k, pc] = self.neg(R[i, f])
        return N

    def span(self, *Bs):
        Bs = [np.asarray(B, dtype=np.int64) for B in Bs if np.asarray(B).size]
        if not Bs: return np.zeros((0, 0), dtype=np.int64)
        return self.rref(np.vstack(Bs))[0]

    def inverse(self, A):
        n = len(A)
        R, piv = self.rref(np.hstack([A, np.eye(n, dtype=np.int64)]))
        assert piv == list(range(n))
        return R[:, n:]
