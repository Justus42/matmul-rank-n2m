"""F2[z] / F2(z) arithmetic and exact linear algebra (standard library only)."""
def pm(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def pdm(a, b):
    q, db = 0, b.bit_length()
    while a and a.bit_length() >= db:
        s = a.bit_length() - db; q ^= 1 << s; a ^= b << s
    return q, a
def pg(a, b):
    while b: a, b = b, pdm(a, b)[1]
    return a
class F:
    __slots__ = ("n", "d")
    def __init__(s, n, d=1):
        assert d
        g = pg(n, d); s.n = pdm(n, g)[0]; s.d = pdm(d, g)[0]
    def __add__(s, o): return F(pm(s.n, o.d) ^ pm(o.n, s.d), pm(s.d, o.d))
    __sub__ = __add__
    def __mul__(s, o): return F(pm(s.n, o.n), pm(s.d, o.d))
    def inv(s): return F(s.d, s.n)
    def __eq__(s, o): return pm(s.n, o.d) == pm(o.n, s.d)
    def __hash__(s): return hash((s.n, s.d))
    def is0(s): return s.n == 0
    def __repr__(s):
        def p(x):
            if x == 0: return "0"
            return "+".join(("1" if i == 0 else "z" if i == 1 else f"z^{i}")
                            for i in range(x.bit_length()) if (x >> i) & 1)
        return p(s.n) if s.d == 1 else f"({p(s.n)})/({p(s.d)})"
Z, ONE, ZERO = F(2), F(1), F(0)

def rank(rows):
    """Rank over F2(z) of a list of rows (lists of F)."""
    M = [list(r) for r in rows]
    rk, col = 0, 0
    ncol = len(M[0]) if M else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if not M[i][col].is0()), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = M[rk][col].inv()
        M[rk] = [x * iv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and not M[i][col].is0():
                c = M[i][col]
                M[i] = [x + c * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def left_kernel(M):
    """Basis of {f : f^T M = 0} for an m x n matrix M over F2(z)."""
    m, n = len(M), len(M[0])
    # transpose and row-reduce: solve M^T f = 0
    A = [[M[i][j] for i in range(m)] for j in range(n)]
    piv_cols, rk = [], 0
    for col in range(m):
        piv = next((i for i in range(rk, n) if not A[i][col].is0()), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = A[rk][col].inv()
        A[rk] = [x * iv for x in A[rk]]
        for i in range(n):
            if i != rk and not A[i][col].is0():
                c = A[i][col]
                A[i] = [x + c * y for x, y in zip(A[i], A[rk])]
        piv_cols.append(col); rk += 1
    free = [c for c in range(m) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [ZERO] * m; v[fc] = ONE
        for r, pc in enumerate(piv_cols):
            v[pc] = A[r][fc]          # char 2: minus = plus
        basis.append(v)
    return basis
