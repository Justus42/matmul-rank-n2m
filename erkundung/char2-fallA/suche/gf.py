"""GF(2^k) arithmetic with lookup tables, and dense linear algebra over it (numpy).

Used by the search and by checker (a). Checker (b) deliberately does NOT use this module.
"""
import numpy as np

# Primitive polynomials (bit masks, including the leading term).
PRIM = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101,
        6: 0b1000011, 7: 0b10001001, 8: 0b100011101}


class GF:
    def __init__(self, k):
        self.k = k
        q = self.q = 1 << k
        poly = PRIM[k]
        exp = np.zeros(2 * q, dtype=np.int64)
        log = np.zeros(q, dtype=np.int64)
        x = 1
        for i in range(q - 1):
            exp[i] = x
            log[x] = i
            x <<= 1
            if x & q:
                x ^= poly
        assert x == 1, "polynomial not primitive"
        for i in range(q - 1, 2 * q):
            exp[i] = exp[i - (q - 1)]
        dt = np.uint8 if q <= 256 else np.uint16
        self.dt = dt
        mt = np.zeros((q, q), dtype=dt)
        for a in range(1, q):
            for b in range(1, q):
                mt[a, b] = exp[log[a] + log[b]]
        self.MT = mt
        inv = np.zeros(q, dtype=dt)
        for a in range(1, q):
            inv[a] = exp[(q - 1 - log[a]) % (q - 1)]
        self.INV = inv
        self.SQ = np.array([mt[a, a] for a in range(q)], dtype=dt)

    # elementwise helpers -------------------------------------------------
    def mul(self, a, b):
        return self.MT[a, b]

    def arr(self, x):
        return np.asarray(x, dtype=self.dt)

    def matmul(self, A, B):
        """A (m x n) times B (n x p) over GF(q)."""
        A = self.arr(A); B = self.arr(B)
        m, n = A.shape
        n2, p = B.shape
        assert n == n2
        out = np.zeros((m, p), dtype=self.dt)
        for j in range(n):
            out ^= self.MT[A[:, j][:, None], B[j, :][None, :]]
        return out

    # row reduction -------------------------------------------------------
    def rref(self, M):
        """Return (R, pivots) with R in reduced row echelon form."""
        R = self.arr(M).copy()
        rows, cols = R.shape
        piv = []
        r = 0
        for c in range(cols):
            if r == rows:
                break
            nz = np.nonzero(R[r:, c])[0]
            if nz.size == 0:
                continue
            p = r + nz[0]
            if p != r:
                R[[r, p]] = R[[p, r]]
            R[r] = self.MT[self.INV[R[r, c]], R[r]]
            f = R[:, c].copy()
            f[r] = 0
            nzr = np.nonzero(f)[0]
            if nzr.size:
                R[nzr] ^= self.MT[f[nzr][:, None], R[r][None, :]]
            piv.append(c)
            r += 1
        return R[:r], piv

    def rank(self, M):
        M = self.arr(M)
        if M.size == 0:
            return 0
        return len(self.rref(M)[1])

    def nullspace(self, M):
        """Basis (as rows) of {x : M x = 0}."""
        M = self.arr(M)
        rows, cols = M.shape
        R, piv = self.rref(M)
        free = [c for c in range(cols) if c not in piv]
        basis = []
        for f in free:
            v = np.zeros(cols, dtype=self.dt)
            v[f] = 1
            for i, pc in enumerate(piv):
                v[pc] = R[i, f]  # char 2: minus = plus
            basis.append(v)
        if not basis:
            return np.zeros((0, cols), dtype=self.dt)
        return np.array(basis, dtype=self.dt)

    def parity_check(self, vecs, dim):
        """Rows H with H x = 0 iff x in span(vecs). vecs: (n, dim)."""
        vecs = self.arr(vecs)
        if vecs.shape[0] == 0:
            return np.eye(dim, dtype=self.dt)
        return self.nullspace(vecs)

    def det4(self, M):
        """Batched determinant of (..., 4, 4) arrays."""
        import itertools
        out = np.zeros(M.shape[:-2], dtype=self.dt)
        for perm in itertools.permutations(range(4)):
            t = M[..., 0, perm[0]]
            for i in range(1, 4):
                t = self.MT[t, M[..., i, perm[i]]]
            out ^= t
        return out
