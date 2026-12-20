# Exact linear algebra over a prime field GF(p), plain Python integers.
# Used by the scripts of the report fable-a10-nichtinzidenz.md.

class Field:
    def __init__(self, p):
        self.p = p

    def inv(self, x):
        return pow(x % self.p, -1, self.p)

    def rref(self, rows, ncols=None):
        """Return (reduced rows, pivot columns)."""
        p = self.p
        A = [[x % p for x in r] for r in rows]
        if not A:
            return [], []
        n = len(A[0]) if ncols is None else ncols
        piv = []
        r = 0
        for j in range(n):
            i = next((i for i in range(r, len(A)) if A[i][j]), None)
            if i is None:
                continue
            A[i], A[r] = A[r], A[i]
            v = pow(A[r][j], -1, p)
            A[r] = [(v * x) % p for x in A[r]]
            for i in range(len(A)):
                if i != r and A[i][j]:
                    c = A[i][j]
                    Ar = A[r]
                    A[i] = [(x - c * y) % p for x, y in zip(A[i], Ar)]
            piv.append(j)
            r += 1
            if r == len(A):
                break
        return A[:r], piv

    def rank(self, rows):
        return len(self.rref(rows)[1]) if rows else 0

    def kernel(self, rows, n):
        """Basis of {x in F^n : rows * x = 0} (right kernel)."""
        p = self.p
        R, P = self.rref(rows, n) if rows else ([], [])
        out = []
        for j in range(n):
            if j in P:
                continue
            v = [0] * n
            v[j] = 1
            for i, k in enumerate(P):
                v[k] = (-R[i][j]) % p
            out.append(v)
        return out

    def left_kernel(self, rows):
        """Basis of {c : sum_i c_i rows[i] = 0}."""
        if not rows:
            return []
        cols = [list(c) for c in zip(*rows)]
        return self.kernel(cols, len(rows))

    def solve_in_span(self, basis, target):
        """Coefficients c with sum c_i basis[i] = target, or None."""
        p = self.p
        nb = len(basis)
        cols = [list(c) + [t] for c, t in zip(zip(*basis), target)] if nb else None
        if nb == 0:
            return [] if not any(x % p for x in target) else None
        R, P = self.rref(cols, nb + 1)
        if nb in P:
            return None
        c = [0] * nb
        for i, k in enumerate(P):
            c[k] = R[i][nb]
        return c

    def matvec(self, M, v):
        p = self.p
        return [sum(a * b for a, b in zip(r, v)) % p for r in M]


def tensor(a, b, p):
    return [(x * y) % p for x in a for y in b]


def cross(a, b, p):
    return [(a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]) % p for i in range(3)]


def frac_mod(s, p):
    s = str(s)
    if "/" in s:
        a, b = s.split("/")
        return (int(a) * pow(int(b), -1, p)) % p
    return int(s) % p
