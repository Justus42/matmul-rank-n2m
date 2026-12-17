"""Exact finite-field arithmetic and linear algebra for GF(p^k), small q.

Elements are integers 0..q-1: the base-p digits are the coefficients of a
polynomial in X (lowest digit = constant term), reduced modulo a fixed
irreducible polynomial.  For GF(4) this gives 2 = X, 3 = X+1, X^2 = X+1,
which is the encoding used in the repo JSON files.
All linear algebra is exact (table lookups, no floating point)."""
import numpy as np

# irreducible (monic) polynomials, coefficient lists lowest degree first
IRRED = {
    (2, 1): [0, 1], (3, 1): [0, 1],
    (2, 2): [1, 1, 1],            # X^2+X+1  (GF(4): X^2 = X+1)
    (2, 8): [1, 0, 1, 1, 1, 0, 0, 0, 1],   # X^8+X^4+X^3+X^2+1
    (2, 10): [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1],  # X^10+X^3+1
    (3, 2): [2, 2, 1],            # X^2+2X+2 (primitive)
    (3, 6): [2, 1, 0, 0, 0, 0, 1],  # X^6+X+2
    (3, 7): [1, 2, 0, 0, 0, 0, 0, 1],  # X^7+2X+1
}


class Field:
    def __init__(self, p, k=1):
        self.p, self.k, self.q = p, k, p ** k
        q = self.q
        digits = lambda a: [(a // p ** i) % p for i in range(k)]
        undig = lambda d: sum(int(c) * p ** i for i, c in enumerate(d))
        self.ADD = np.zeros((q, q), dtype=np.int32)
        for a in range(q):
            da = digits(a)
            for b in range(q):
                db = digits(b)
                self.ADD[a, b] = undig([(x + y) % p for x, y in zip(da, db)])
        mod = IRRED[(p, k)] if k > 1 else None
        def pmul(a, b):
            da, db = digits(a), digits(b)
            prod = [0] * (2 * k)
            for i, x in enumerate(da):
                if x:
                    for j, y in enumerate(db):
                        prod[i + j] = (prod[i + j] + x * y) % p
            if k > 1:
                for d in range(2 * k - 1, k - 1, -1):
                    c = prod[d]
                    if c:
                        for i in range(k + 1):
                            prod[d - k + i] = (prod[d - k + i] - c * mod[i]) % p
            return undig(prod[:k])
        self.MUL = np.zeros((q, q), dtype=np.int32)
        for a in range(q):
            for b in range(q):
                self.MUL[a, b] = pmul(a, b)
        self.NEG = np.array([int(np.where(self.ADD[a] == 0)[0][0]) for a in range(q)], dtype=np.int32)
        self.SUB = self.ADD[:, self.NEG]
        self.INV = np.zeros(q, dtype=np.int32)
        for a in range(1, q):
            self.INV[a] = int(np.where(self.MUL[a] == 1)[0][0])
        self.name = f"GF({q})"

    # vectorised helpers ------------------------------------------------
    def add(self, a, b): return self.ADD[a, b]
    def sub(self, a, b): return self.SUB[a, b]
    def mul(self, a, b): return self.MUL[a, b]
    def neg(self, a): return self.NEG[a]

    def matmul(self, A, B):
        A = np.asarray(A, dtype=np.int32); B = np.asarray(B, dtype=np.int32)
        n, l = A.shape; l2, m = B.shape; assert l == l2
        C = np.zeros((n, m), dtype=np.int32)
        for i in range(l):
            C = self.ADD[C, self.MUL[A[:, i][:, None], B[i][None, :]]]
        return C

    def lincomb(self, coeffs, rows):
        """sum_i coeffs[i]*rows[i]"""
        out = np.zeros(rows.shape[1:], dtype=np.int32)
        for c, r in zip(coeffs, rows):
            if c:
                out = self.ADD[out, self.MUL[c, r]]
        return out

    def rref(self, M):
        """Reduced row echelon form. Returns (R, pivots)."""
        A = np.array(M, dtype=np.int32, copy=True)
        if A.ndim == 1: A = A[None, :]
        nr, nc = A.shape
        piv = []; r = 0
        for c in range(nc):
            if r == nr: break
            nz = np.nonzero(A[r:, c])[0]
            if len(nz) == 0: continue
            i = r + nz[0]
            if i != r: A[[r, i]] = A[[i, r]]
            A[r] = self.MUL[self.INV[A[r, c]], A[r]]
            col = A[:, c].copy(); col[r] = 0
            rows = np.nonzero(col)[0]
            if len(rows):
                A[rows] = self.SUB[A[rows], self.MUL[col[rows][:, None], A[r][None, :]]]
            piv.append(c); r += 1
        return A[:r], piv

    def rank(self, M):
        M = np.asarray(M)
        if M.size == 0: return 0
        return len(self.rref(M)[1])

    def rowbasis(self, M):
        M = np.asarray(M)
        if M.size == 0: return np.zeros((0, M.shape[-1] if M.ndim == 2 else 0), dtype=np.int32)
        return self.rref(M)[0]

    def nullspace(self, M):
        """Basis (rows) of {x : M x = 0}."""
        M = np.asarray(M, dtype=np.int32)
        nc = M.shape[1]
        if M.shape[0] == 0: return np.eye(nc, dtype=np.int32)
        R, piv = self.rref(M)
        free = [c for c in range(nc) if c not in piv]
        N = np.zeros((len(free), nc), dtype=np.int32)
        for k, f in enumerate(free):
            N[k, f] = 1
            for i, pc in enumerate(piv):
                N[k, pc] = self.NEG[R[i, f]]
        return N

    def annihilator(self, Bas):
        """Rows spanning {y : <y, b> = 0 for all rows b}."""
        return self.nullspace(Bas)

    def intersect(self, B1, B2):
        """Intersection of row spaces of B1, B2 (bases as rows)."""
        B1 = self.rowbasis(B1); B2 = self.rowbasis(B2)
        if len(B1) == 0 or len(B2) == 0: return np.zeros((0, B1.shape[1]), dtype=np.int32)
        # x B1 = y B2  <=>  [B1; -B2]^T (x,y) = 0
        S = np.concatenate([B1, self.NEG[B2]], axis=0).T
        N = self.nullspace(S)
        if len(N) == 0: return np.zeros((0, B1.shape[1]), dtype=np.int32)
        X = N[:, :len(B1)]
        return self.rowbasis(self.matmul(X, B1))

    def solve(self, Bas, v):
        """Coefficients x with x Bas = v (Bas rows independent), or None."""
        S = np.concatenate([Bas, np.asarray(v)[None, :]], axis=0).T  # columns
        N = self.nullspace(S)
        for n in N:
            if n[-1]:
                c = self.MUL[self.INV[self.NEG[n[-1]]], n[:-1]]
                return c
        return None

    def proj_points(self, n):
        """All normalised nonzero vectors of F^n (first nonzero entry = 1)."""
        q = self.q
        out = []
        for lead in range(n):
            rest = n - lead - 1
            cnt = q ** rest
            idx = np.arange(cnt)
            block = np.zeros((cnt, n), dtype=np.int32)
            block[:, lead] = 1
            for j in range(rest):
                block[:, lead + 1 + j] = (idx // q ** j) % q
            out.append(block)
        return np.concatenate(out, axis=0)


def field_from_ring(ring):
    if ring.startswith('GF(2)'): return Field(2, 1)
    if ring.startswith('GF(3)'): return Field(3, 1)
    if ring.startswith('GF(4)'): return Field(2, 2)
    raise ValueError(ring)
