"""
Core exact linear algebra, finite field / Q(z) arithmetic, Brent verification,
admissible GL_3 x GL_2 x GL_m transforms, direct sums, and complete moving SC/FE
invariant computation for bilinear decompositions of <3, 2, m>.

Computes all quantities required for empirical verification of:
  - Projected rank bound (9):  4*t_lam <= 4*d_Y + d + 3*g  and variant (9')
  - Koszul layer identities:   dim(HP_1) = 3*v + i - h_1,
                               L = 6*n - 8*s + 3*i + k_2 - h_2
  - Control inequalities:      DIM1, DIM2, DIM3, Q19, R43, (N0)

Runs with pure Python 3 standard library (`python3 -I -B`), no external deps.
"""

from fractions import Fraction
import random


# =============================================================================
# 1. Exact Field Implementations: GF(p), GF(2^k), GF(5^4), and Q(z)
# =============================================================================

class PrimeField:
    """Fast prime field GF(p) represented by plain Python ints."""
    def __init__(self, p):
        self.p = p
        self.char = p
        self.name = f"F_{p}"
        self.zero = 0
        self.one = 1

    def elem(self, v):
        return v % self.p

    def is_zero(self, a):
        return a == 0

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("Inverse of 0 in GF(p)")
        return pow(a, self.p - 2, self.p)

    def rand(self, rng):
        return rng.randrange(self.p)

    def rand_nz(self, rng):
        return rng.randrange(1, self.p)

    def key(self, a):
        return a


class GF2ExtField:
    """Binary extension field GF(2^deg) modulo irreducible polynomial `irr`."""
    def __init__(self, deg, irr):
        self.deg = deg
        self.irr = irr
        self.size = 1 << deg
        self.mask = self.size - 1
        self.char = 2
        self.name = f"F_{{2^{deg}}}"
        self.zero = 0
        self.one = 1
        self._inv_cache = {}

    def elem(self, v):
        return v & 1 if isinstance(v, int) and v in (0, 1, -1) else (v & self.mask)

    def from_int(self, v):
        return v & 1

    def is_zero(self, a):
        return a == 0

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def mul(self, a, b):
        res = 0
        top = self.size
        irr = self.irr
        while b:
            if b & 1:
                res ^= a
            a <<= 1
            if a & top:
                a ^= irr
            b >>= 1
        return res

    def pow(self, a, e):
        res = 1
        base = a
        while e:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("Inverse of 0 in GF(2^k)")
        res = self._inv_cache.get(a)
        if res is None:
            res = self.pow(a, self.size - 2)
            self._inv_cache[a] = res
        return res

    def rand(self, rng):
        return rng.randrange(self.size)

    def rand_nz(self, rng):
        return rng.randrange(1, self.size)

    def key(self, a):
        return a


class GF5_4Field:
    """GF(5^4) = F_5[X]/(X^4 + X^2 + 2) represented by 4-tuples mod 5."""
    def __init__(self):
        self.char = 5
        self.name = "F_{5^4}"
        self.zero = (0, 0, 0, 0)
        self.one = (1, 0, 0, 0)
        self._inv_cache = {}

    def elem(self, v):
        if isinstance(v, int):
            return (v % 5, 0, 0, 0)
        return (v[0] % 5, v[1] % 5, v[2] % 5, v[3] % 5)

    def is_zero(self, a):
        return a == (0, 0, 0, 0)

    def add(self, a, b):
        return ((a[0] + b[0]) % 5, (a[1] + b[1]) % 5, (a[2] + b[2]) % 5, (a[3] + b[3]) % 5)

    def sub(self, a, b):
        return ((a[0] - b[0]) % 5, (a[1] - b[1]) % 5, (a[2] - b[2]) % 5, (a[3] - b[3]) % 5)

    def neg(self, a):
        return ((-a[0]) % 5, (-a[1]) % 5, (-a[2]) % 5, (-a[3]) % 5)

    def mul(self, a, b):
        r0 = a[0]*b[0]
        r1 = a[0]*b[1] + a[1]*b[0]
        r2 = a[0]*b[2] + a[1]*b[1] + a[2]*b[0]
        r3 = a[0]*b[3] + a[1]*b[2] + a[2]*b[1] + a[3]*b[0]
        r4 = a[1]*b[3] + a[2]*b[2] + a[3]*b[1]
        r5 = a[2]*b[3] + a[3]*b[2]
        r6 = a[3]*b[3]
        # Reduce X^6, X^5, X^4 using X^4 = -X^2 - 2
        c6 = r6 % 5
        if c6:
            r4 -= c6
            r2 -= 2 * c6
        c5 = r5 % 5
        if c5:
            r3 -= c5
            r1 -= 2 * c5
        c4 = r4 % 5
        if c4:
            r2 -= c4
            r0 -= 2 * c4
        return (r0 % 5, r1 % 5, r2 % 5, r3 % 5)

    def pow(self, a, e):
        res = self.one
        base = a
        while e:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a):
        if a == self.zero:
            raise ZeroDivisionError("Inverse of 0 in GF(5^4)")
        res = self._inv_cache.get(a)
        if res is None:
            res = self.pow(a, 623)
            self._inv_cache[a] = res
        return res

    def rand(self, rng):
        return (rng.randrange(5), rng.randrange(5), rng.randrange(5), rng.randrange(5))

    def rand_nz(self, rng):
        while True:
            x = self.rand(rng)
            if x != self.zero:
                return x

    def key(self, a):
        return a


# --- Exact Rational Function Field Q(z) ---

def _poly_trim(p):
    i = len(p)
    while i > 0 and p[i - 1] == 0:
        i -= 1
    return tuple(p[:i])

def _poly_add(a, b):
    la, lb = len(a), len(b)
    n = max(la, lb)
    out = [Fraction(0)] * n
    for i in range(la):
        out[i] += a[i]
    for i in range(lb):
        out[i] += b[i]
    return _poly_trim(out)

def _poly_sub(a, b):
    la, lb = len(a), len(b)
    n = max(la, lb)
    out = [Fraction(0)] * n
    for i in range(la):
        out[i] += a[i]
    for i in range(lb):
        out[i] -= b[i]
    return _poly_trim(out)

def _poly_mul(a, b):
    if not a or not b:
        return ()
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] += ca * cb
    return _poly_trim(out)

def _poly_divmod(a, b):
    if not b:
        raise ZeroDivisionError("Polynomial division by zero")
    a = list(a)
    db = len(b) - 1
    lb = b[db]
    if len(a) - 1 < db:
        return (), _poly_trim(a)
    q = [Fraction(0)] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            fac = c / lb
            q[i - db] = fac
            for j in range(db + 1):
                a[i - db + j] -= fac * b[j]
    return _poly_trim(q), _poly_trim(a)

def _poly_gcd(a, b):
    while b:
        _, r = _poly_divmod(a, b)
        a, b = b, r
    if not a:
        return ()
    lead = a[-1]
    return tuple(c / lead for c in a)

class RatQField:
    """Exact rational function field Q(z). Elements are normalized (num, den) polynomial tuples."""
    def __init__(self):
        self.char = 0
        self.name = "Q(z)"
        self.zero = ((), (Fraction(1),))
        self.one = ((Fraction(1),), (Fraction(1),))
        self.z = ((Fraction(0), Fraction(1)), (Fraction(1),))

    def _norm(self, num, den):
        num = _poly_trim(num)
        den = _poly_trim(den)
        if not den:
            raise ZeroDivisionError("Zero denominator in Q(z)")
        if not num:
            return self.zero
        g = _poly_gcd(num, den)
        if len(g) > 1:
            num, _ = _poly_divmod(num, g)
            den, _ = _poly_divmod(den, g)
        lead = den[-1]
        if lead != 1:
            num = tuple(c / lead for c in num)
            den = tuple(c / lead for c in den)
        return (num, den)

    def elem(self, v):
        if isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], tuple):
            return v
        f = Fraction(v)
        if f == 0:
            return self.zero
        return ((f,), (Fraction(1),))

    def is_zero(self, a):
        return len(a[0]) == 0

    def add(self, a, b):
        if not a[0]:
            return b
        if not b[0]:
            return a
        if a[1] == b[1]:
            return self._norm(_poly_add(a[0], b[0]), a[1])
        return self._norm(_poly_add(_poly_mul(a[0], b[1]), _poly_mul(b[0], a[1])), _poly_mul(a[1], b[1]))

    def sub(self, a, b):
        if not b[0]:
            return a
        if a[1] == b[1]:
            return self._norm(_poly_sub(a[0], b[0]), a[1])
        return self._norm(_poly_sub(_poly_mul(a[0], b[1]), _poly_mul(b[0], a[1])), _poly_mul(a[1], b[1]))

    def neg(self, a):
        if not a[0]:
            return a
        return (tuple(-c for c in a[0]), a[1])

    def mul(self, a, b):
        if not a[0] or not b[0]:
            return self.zero
        return self._norm(_poly_mul(a[0], b[0]), _poly_mul(a[1], b[1]))

    def inv(self, a):
        if not a[0]:
            raise ZeroDivisionError("Inverse of 0 in Q(z)")
        return self._norm(a[1], a[0])

    def key(self, a):
        return a


# =============================================================================
# 2. Exact Linear Algebra Over Any Field (Fast Path for PrimeField)
# =============================================================================

def rref(rows, ncols, F):
    if not rows or ncols == 0:
        return [], []
    if isinstance(F, PrimeField):
        p = F.p
        M = [[x % p for x in r] for r in rows]
        nr = len(M)
        pivs = []
        row = 0
        for col in range(ncols):
            piv = None
            for r in range(row, nr):
                if M[r][col]:
                    piv = r
                    break
            if piv is None:
                continue
            if piv != row:
                M[row], M[piv] = M[piv], M[row]
            inv = pow(M[row][col], p - 2, p)
            rr = [(x * inv) % p for x in M[row]]
            M[row] = rr
            nz = [(c, rr[c]) for c in range(col + 1, ncols) if rr[c]]
            for r in range(nr):
                if r != row:
                    mr = M[r]
                    fac = mr[col]
                    if fac:
                        mr[col] = 0
                        for c, rrc in nz:
                            mr[c] = (mr[c] - fac * rrc) % p
            pivs.append(col)
            row += 1
            if row == nr:
                break
        return M[:row], pivs

    M = [list(r) for r in rows]
    nr = len(M)
    pivs = []
    row = 0
    is_zero = F.is_zero
    mul = F.mul
    sub = F.sub
    for col in range(ncols):
        piv = None
        for r in range(row, nr):
            if not is_zero(M[r][col]):
                piv = r
                break
        if piv is None:
            continue
        if piv != row:
            M[row], M[piv] = M[piv], M[row]
        inv = F.inv(M[row][col])
        rr = [mul(x, inv) if not is_zero(x) else F.zero for x in M[row]]
        M[row] = rr
        for r in range(nr):
            if r != row and not is_zero(M[r][col]):
                fac = M[r][col]
                mr = M[r]
                for c in range(col, ncols):
                    if not is_zero(rr[c]):
                        mr[c] = sub(mr[c], mul(fac, rr[c]))
        pivs.append(col)
        row += 1
        if row == nr:
            break
    return M[:row], pivs


def mat_rank(rows, ncols, F):
    return len(rref(rows, ncols, F)[0])


def nullspace(rows, ncols, F):
    """Returns a basis of {x in F^ncols : M x = 0}."""
    if ncols == 0:
        return []
    if not rows:
        return [[F.one if j == i else F.zero for j in range(ncols)] for i in range(ncols)]
    B, pivs = rref(rows, ncols, F)
    piv_set = set(pivs)
    basis = []
    for fc in range(ncols):
        if fc in piv_set:
            continue
        v = [F.zero] * ncols
        v[fc] = F.one
        for r, pc in enumerate(pivs):
            if not F.is_zero(B[r][fc]):
                v[pc] = F.neg(B[r][fc])
        basis.append(v)
    return basis


def solve_linear(A, B, F):
    """Solves A X = B where A is (nr x nc) and B is (nr x nrhs). Returns X (nc x nrhs) or None."""
    nr = len(A)
    nc = len(A[0])
    nrhs = len(B[0])
    aug = [list(A[r]) + list(B[r]) for r in range(nr)]
    R, pivs = rref(aug, nc + nrhs, F)
    for pc in pivs:
        if pc >= nc:
            return None
    X = [[F.zero] * nrhs for _ in range(nc)]
    for i, pc in enumerate(pivs):
        for k in range(nrhs):
            X[pc][k] = R[i][nc + k]
    return X


def intersect_spaces(B1, B2, ncols, F):
    """Intersection of row-spans B1 and B2 in F^ncols."""
    k1, k2 = len(B1), len(B2)
    if k1 == 0 or k2 == 0:
        return []
    eqs = [[B1[i][c] for i in range(k1)] + [F.neg(B2[j][c]) for j in range(k2)] for c in range(ncols)]
    res = []
    for sol in nullspace(eqs, k1 + k2, F):
        v = [F.zero] * ncols
        for i in range(k1):
            if not F.is_zero(sol[i]):
                for c in range(ncols):
                    if not F.is_zero(B1[i][c]):
                        v[c] = F.add(v[c], F.mul(sol[i], B1[i][c]))
        res.append(v)
    return rref(res, ncols, F)[0]


def coords_in_basis(vecs, basis, ncols, F):
    """Expresses each vector in `vecs` as coordinates in `basis` (asserts containment)."""
    nb = len(basis)
    if not vecs:
        return []
    if nb == 0:
        for v in vecs:
            assert all(F.is_zero(x) for x in v), "Nonzero vector not in empty span"
        return [[] for _ in vecs]
    A = [[basis[j][c] for j in range(nb)] for c in range(ncols)]
    B = [[vecs[k][c] for k in range(len(vecs))] for c in range(ncols)]
    X = solve_linear(A, B, F)
    assert X is not None, "Vector not in span of basis"
    return [[X[j][k] for j in range(nb)] for k in range(len(vecs))]


def in_span(vec, basis, ncols, F):
    return mat_rank(basis + [vec], ncols, F) == mat_rank(basis, ncols, F)


def vmul(u, v, F):
    return [F.mul(a, b) for a, b in zip(u, v)]


def vadd(u, v, F):
    return [F.add(a, b) for a, b in zip(u, v)]


def vsub(u, v, F):
    return [F.sub(a, b) for a, b in zip(u, v)]


def mat_mul(A, B, F):
    nr, nk, nc = len(A), len(A[0]), len(B[0])
    C = [[F.zero] * nc for _ in range(nr)]
    for i in range(nr):
        for k in range(nk):
            aik = A[i][k]
            if not F.is_zero(aik):
                for j in range(nc):
                    if not F.is_zero(B[k][j]):
                        C[i][j] = F.add(C[i][j], F.mul(aik, B[k][j]))
    return C


def mat_inv(M, F):
    n = len(M)
    aug = [list(M[i]) + [F.one if i == j else F.zero for j in range(n)] for i in range(n)]
    R, pivs = rref(aug, 2 * n, F)
    if pivs != list(range(n)):
        raise ValueError("Matrix is singular")
    return [row[n:] for row in R]


def mat_transpose(M):
    return [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]


def rand_invertible(n, F, rng):
    while True:
        M = [[F.rand(rng) for _ in range(n)] for _ in range(n)]
        if mat_rank(M, n, F) == n:
            return M


# =============================================================================
# 3. Brent Verification, Basis Changes, and Direct Sums
# =============================================================================

def verify_brent(m, alphas, betas, gammas, F):
    """Full exact Brent verification for <3, 2, m> and check no zero alpha_t."""
    r = len(alphas)
    if r != len(betas) or r != len(gammas):
        return False, "Length mismatch"
    for t in range(r):
        if all(F.is_zero(alphas[t][i][l]) for i in range(3) for l in range(2)):
            return False, f"Zero alpha at index {t}"
    # Build (12m x r) matrix M_AB and (r x 3m) matrix M_G
    M_AB = []
    targets = []
    for i1 in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j1 in range(m):
                    M_AB.append([F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)])
                    targets.append((i1, j1) if l1 == l2 else None)
    M_G = [[gammas[t][i2][j2] for i2 in range(3) for j2 in range(m)] for t in range(r)]
    prod = mat_mul(M_AB, M_G, F)
    for row_idx, tgt in enumerate(targets):
        for i2 in range(3):
            for j2 in range(m):
                col_idx = i2 * m + j2
                expected = F.one if (tgt is not None and tgt == (i2, j2)) else F.zero
                if prod[row_idx][col_idx] != expected:
                    return False, f"Brent mismatch at row={row_idx}, col=({i2},{j2})"
    return True, "OK"


def apply_gl_transform(m, alphas, betas, gammas, U3, V2, Wm, F):
    """Apply admissible GL_3 x GL_2 x GL_m basis change preserving <3,2,m>."""
    U3iT = mat_transpose(mat_inv(U3, F))
    V2iT = mat_transpose(mat_inv(V2, F))
    V2T = mat_transpose(V2)
    WmiT = mat_transpose(mat_inv(Wm, F))
    n_al, n_be, n_ga = [], [], []
    for al, be, ga in zip(alphas, betas, gammas):
        n_al.append(mat_mul(mat_mul(U3iT, al, F), V2iT, F))
        n_be.append(mat_mul(mat_mul(V2T, be, F), WmiT, F))
        n_ga.append(mat_mul(mat_mul(U3, ga, F), Wm, F))
    return n_al, n_be, n_ga


def random_gl_transform(m, alphas, betas, gammas, F, rng):
    U3 = rand_invertible(3, F, rng)
    V2 = rand_invertible(2, F, rng)
    Wm = rand_invertible(m, F, rng)
    return apply_gl_transform(m, alphas, betas, gammas, U3, V2, Wm, F)


def direct_sum_algs(alg1, alg2, F):
    """Direct sum of <3,2,m1> and <3,2,m2> yielding <3,2,m1+m2>."""
    m1, al1, be1, ga1 = alg1
    m2, al2, be2, ga2 = alg2
    m = m1 + m2
    z = F.zero
    al = [ [row[:] for row in a] for a in al1 ] + [ [row[:] for row in a] for a in al2 ]
    be = (
        [ [b[l][j] if j < m1 else z for j in range(m)] for l in range(2) for _ in (0,) ]
        if False else
        [ [[b[l][j] if j < m1 else z for j in range(m)] for l in range(2)] for b in be1 ]
        + [ [[b[l][j - m1] if j >= m1 else z for j in range(m)] for l in range(2)] for b in be2 ]
    )
    ga = (
        [ [[g[i][j] if j < m1 else z for j in range(m)] for i in range(3)] for g in ga1 ]
        + [ [[g[i][j - m1] if j >= m1 else z for j in range(m)] for i in range(3)] for g in ga2 ]
    )
    return m, al, be, ga


def lift_alg(m, alphas, betas, gammas, F_dst):
    """Lift integer/base-field decomposition into target field F_dst."""
    al = [[[F_dst.elem(x) for x in row] for row in a] for a in alphas]
    be = [[[F_dst.elem(x) for x in row] for row in b] for b in betas]
    ga = [[[F_dst.elem(x) for x in row] for row in g] for g in gammas]
    return m, al, be, ga


# =============================================================================
# 4. Complete Moving SC/FE Analysis & Verification
# =============================================================================

def _compute_inner_step(B_prev, a1, a2, r, F):
    """Given basis B_prev of J_k in F^r, returns basis of J_{k+1} = {h in J_k : a1*h, a2*h in J_k}."""
    nk = len(B_prev)
    if nk == 0:
        return []
    # Variables: (c_0..c_{nk-1}, c1_0..c1_{nk-1}, c2_0..c2_{nk-1})
    eqs = []
    for t in range(r):
        row1 = [F.mul(a1[t], B_prev[j][t]) for j in range(nk)] + [F.neg(B_prev[j][t]) for j in range(nk)] + [F.zero] * nk
        row2 = [F.mul(a2[t], B_prev[j][t]) for j in range(nk)] + [F.zero] * nk + [F.neg(B_prev[j][t]) for j in range(nk)]
        eqs.append(row1)
        eqs.append(row2)
    ns = nullspace(eqs, 3 * nk, F)
    vecs = []
    for sol in ns:
        v = [F.zero] * r
        for j in range(nk):
            if not F.is_zero(sol[j]):
                for t in range(r):
                    if not F.is_zero(B_prev[j][t]):
                        v[t] = F.add(v[t], F.mul(sol[j], B_prev[j][t]))
        vecs.append(v)
    return rref(vecs, r, F)[0]


def analyze_algorithm(m, alphas, betas, gammas, F, rng=None,
                      G_mat=None, z_val=None, T_val=None,
                      check_brent_flag=True, check_second_dir=True,
                      compute_kappa_p=True):
    """
    Performs full moving SC/FE analysis over field F.
    If F is RatQField, uses exact indeterminate z = F.z and integer G, T.
    Otherwise chooses generic (G, z, T) in F ensuring SC, FE, and c_lam != 0 on Omega.
    """
    if rng is None:
        rng = random.Random(2026)
    r = len(alphas)
    if check_brent_flag:
        ok, msg = verify_brent(m, alphas, betas, gammas, F)
        assert ok, f"Brent check failed: {msg}"

    # Choose generic G in GL_3 and shear parameter z
    is_qz = isinstance(F, RatQField)
    if is_qz:
        z = F.z if z_val is None else z_val
        if G_mat is None:
            # Generic integer GL_3 matrix
            G_candidates = [
                [[1, 2, 4], [0, 1, 3], [0, 0, 1]],
                [[1, 3, 7], [2, 1, 5], [1, 4, 2]],
                [[2, 5, 11], [3, 7, 13], [5, 2, 17]],
            ]
        else:
            G_candidates = [G_mat]
        chosen = None
        for Gc in G_candidates:
            G = [[F.elem(x) for x in row] for row in Gc]
            tA = [mat_mul(G, al, F) for al in alphas]
            D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
            if all(not F.is_zero(x) for x in D):
                chosen = (G, tA, D)
                break
        assert chosen is not None, "Failed to find SC frame over Q(z)"
        G, tA, D = chosen
    else:
        chosen = None
        for _ in range(200):
            G = rand_invertible(3, F, rng) if G_mat is None else G_mat
            z = F.rand_nz(rng) if z_val is None else z_val
            tA = [mat_mul(G, al, F) for al in alphas]
            D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
            if not all(not F.is_zero(x) for x in D):
                if G_mat is not None and z_val is not None:
                    raise ValueError("Given (G, z) violates SC")
                continue
            # Check FE before accepting z
            Dinv = [F.inv(x) for x in D]
            a1_tmp = [F.mul(F.add(tA[t][1][0], F.mul(z, tA[t][1][1])), Dinv[t]) for t in range(r)]
            a2_tmp = [F.mul(F.add(tA[t][2][0], F.mul(z, tA[t][2][1])), Dinv[t]) for t in range(r)]
            b0_tmp = [F.mul(tA[t][0][1], Dinv[t]) for t in range(r)]
            b1_tmp = [F.mul(tA[t][1][1], Dinv[t]) for t in range(r)]
            b2_tmp = [F.mul(tA[t][2][1], Dinv[t]) for t in range(r)]
            c1_tmp = [F.sub(b1_tmp[t], F.mul(a1_tmp[t], b0_tmp[t])) for t in range(r)]
            c2_tmp = [F.sub(b2_tmp[t], F.mul(a2_tmp[t], b0_tmp[t])) for t in range(r)]
            Om_tmp = [t for t in range(r) if not (F.is_zero(c1_tmp[t]) and F.is_zero(c2_tmp[t]))]
            Y_tmp = [t for t in range(r) if F.is_zero(c1_tmp[t]) and F.is_zero(c2_tmp[t])]
            # Verify Omega matches rank-2 alphas
            rk2_ok = all(mat_rank(alphas[t], 2, F) == 2 for t in Om_tmp) and all(mat_rank(alphas[t], 2, F) == 1 for t in Y_tmp)
            if not rk2_ok:
                continue
            fib_om = {}
            fe_ok = True
            for t in Om_tmp:
                fk = (F.key(a1_tmp[t]), F.key(a2_tmp[t]))
                bv = (F.key(b0_tmp[t]), F.key(b1_tmp[t]), F.key(b2_tmp[t]))
                prev = fib_om.get(fk)
                if prev is None:
                    fib_om[fk] = bv
                elif prev != bv:
                    fe_ok = False
                    break
            if not fe_ok:
                continue
            fib_y = {(F.key(a1_tmp[t]), F.key(a2_tmp[t])) for t in Y_tmp}
            if not set(fib_om).isdisjoint(fib_y):
                continue
            chosen = (G, tA, D, z)
            break
        assert chosen is not None, "Failed to find SC/FE generic frame"
        G, tA, D, z = chosen

    GinvT = mat_transpose(mat_inv(G, F))
    tG = [mat_mul(GinvT, ga, F) for ga in gammas]

    # Raw vectors
    A = [[tA[t][i][0] for t in range(r)] for i in range(3)]
    B_mat = [[tA[t][i][1] for t in range(r)] for i in range(3)]
    Az = [[F.add(A[i][t], F.mul(z, B_mat[i][t])) for t in range(r)] for i in range(3)]
    Dinv = [F.inv(x) for x in D]

    a = [[F.mul(Az[i][t], Dinv[t]) for t in range(r)] for i in range(3)]
    b = [[F.mul(B_mat[i][t], Dinv[t]) for t in range(r)] for i in range(3)]
    c = [[F.sub(b[i][t], F.mul(a[i][t], b[0][t])) for t in range(r)] for i in range(3)]

    Omega = [t for t in range(r) if not (F.is_zero(c[1][t]) and F.is_zero(c[2][t]))]
    Y = [t for t in range(r) if F.is_zero(c[1][t]) and F.is_zero(c[2][t])]

    # Explicit FE assertion (also checked for Q(z))
    assert all(mat_rank(alphas[t], 2, F) == 2 for t in Omega)
    assert all(mat_rank(alphas[t], 2, F) == 1 for t in Y)
    fib_om = {}
    for t in Omega:
        fk = (F.key(a[1][t]), F.key(a[2][t]))
        bv = (F.key(b[0][t]), F.key(b[1][t]), F.key(b[2][t]))
        prev = fib_om.setdefault(fk, bv)
        assert prev == bv, "FE failed on Omega"
    fib_y = {(F.key(a[1][t]), F.key(a[2][t])) for t in Y}
    assert set(fib_om).isdisjoint(fib_y), "FE failed between Omega and Y"

    # Output kernel C_raw and scaled K' = D^{-1} C_raw
    Wout = [[tG[t][i][j] for t in range(r)] for i in range(3) for j in range(m)]
    assert mat_rank(Wout, r, F) == 3 * m, "W_out does not have full rank 3m"
    C_raw = nullspace(Wout, r, F)
    k = len(C_raw)
    assert k == r - 3 * m
    Kp = [vmul(Dinv, cv, F) for cv in C_raw]

    # J = im(q_z) and pi(q_z e_j) = p_beta e_j
    pcol = [[betas[t][0][j] for t in range(r)] for j in range(m)]
    qcol = [[betas[t][1][j] for t in range(r)] for j in range(m)]
    qzcol = [[F.sub(qcol[j][t], F.mul(z, pcol[j][t])) for t in range(r)] for j in range(m)]
    assert mat_rank(qzcol, r, F) == m, "J_z does not have dimension m"

    def pi_of_coords(xi):
        out = [F.zero] * r
        for j in range(m):
            if not F.is_zero(xi[j]):
                for t in range(r):
                    if not F.is_zero(pcol[j][t]):
                        out[t] = F.add(out[t], F.mul(xi[j], pcol[j][t]))
        return out

    def vec_of_coords(xi):
        out = [F.zero] * r
        for j in range(m):
            if not F.is_zero(xi[j]):
                for t in range(r):
                    if not F.is_zero(qzcol[j][t]):
                        out[t] = F.add(out[t], F.mul(xi[j], qzcol[j][t]))
        return out

    # Spaces S = J P_1, C = K'' = K' P_1, raw Q = D^2 C
    S_basis, _ = rref(qzcol + [vmul(a[1], v, F) for v in qzcol] + [vmul(a[2], v, F) for v in qzcol], r, F)
    dim_S = len(S_basis)
    g = k - dim_S
    rho_J = 3 * m - dim_S

    C_basis, _ = rref(Kp + [vmul(a[1], v, F) for v in Kp] + [vmul(a[2], v, F) for v in Kp], r, F)
    dim_C = len(C_basis)
    d = dim_C - k - rho_J
    assert d == dim_C - 3 * m - g

    Q_raw_basis, _ = rref([[F.mul(Az[i][t], cv[t]) for t in range(r)] for i in range(3) for cv in C_raw], r, F)
    assert len(Q_raw_basis) == dim_C

    # Omega / Y spaces: U, U_S, M_Omega, d_Omega, d_Y, q
    F_Om = [[F.one if t == om else F.zero for t in range(r)] for om in Omega]
    U_basis = intersect_spaces(Kp, F_Om, r, F)
    u = len(U_basis)
    US_basis = intersect_spaces(S_basis, F_Om, r, F)
    u_S = len(US_basis)
    M_Om = intersect_spaces(C_basis, F_Om, r, F)
    d_Om = len(M_Om) - u - rho_J
    rk_CY = mat_rank([[v[t] for t in Y] for v in C_basis], len(Y), F) if Y else 0
    rk_KpY = mat_rank([[v[t] for t in Y] for v in Kp], len(Y), F) if Y else 0
    d_Y = rk_CY - rk_KpY
    assert d_Om + d_Y == d, f"d_Om({d_Om}) + d_Y({d_Y}) != d({d})"
    q_val = len(Omega) - len(M_Om)
    q_check = mat_rank(C_basis + F_Om, r, F) - dim_C
    assert q_val == q_check

    # Syzygy space Z = Theta(ker(sigma: J^3 -> S))
    syz_mat = [[F.mul(a[i][t], qzcol[j][t]) for i in range(3) for j in range(m)] for t in range(r)]
    syz_ns = nullspace(syz_mat, 3 * m, F)
    assert len(syz_ns) == rho_J
    Z_basis = []
    for sv in syz_ns:
        zv = [F.zero] * r
        for i in range(3):
            for j in range(m):
                if not F.is_zero(sv[i * m + j]):
                    for t in range(r):
                        zv[t] = F.add(zv[t], F.mul(sv[i * m + j], F.mul(b[i][t], qzcol[j][t])))
        Z_basis.append(zv)
    t_all = mat_rank(C_basis + [vmul(b[0], zv, F) for zv in Z_basis], r, F) - dim_C

    KpZ_basis, _ = rref(Kp + Z_basis, r, F)
    assert len(KpZ_basis) == k + rho_J
    d_C = mat_rank(KpZ_basis + [vmul(c[1], qv, F) for qv in qzcol] + [vmul(c[2], qv, F) for qv in qzcol], r, F) - (k + rho_J)

    # Inner chain: J_0 = J -> J_1 = H -> J_2 = W -> J_3 = I
    H_basis = _compute_inner_step(qzcol, a[1], a[2], r, F)
    W_basis = _compute_inner_step(H_basis, a[1], a[2], r, F)
    I_basis = _compute_inner_step(W_basis, a[1], a[2], r, F)
    n = len(H_basis)
    s = len(W_basis)
    v = n - s
    i_dim = len(I_basis)

    x = 5 * r - 24 * m
    h_star = rho_J - 3 * n + s
    e = 3 * k - dim_C - 3 * m + n
    assert h_star >= 0 and e >= 0
    assert x == v + g + 2 * d + 2 * e + h_star, "DIM1 failed"
    assert 5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h_star, "DIM2 failed"
    assert 5 * n == 3 * m - 3 * x + 5 * (g + d + e), "DIM3 failed"

    # --- Next Koszul Layer (Grenzanalyse §5.2) ---
    HP1_basis, _ = rref(H_basis + [vmul(a[1], h, F) for h in H_basis] + [vmul(a[2], h, F) for h in H_basis], r, F)
    dim_HP1 = len(HP1_basis)
    # Explicit matrix of Delta_1: W^3 -> H^3
    if s > 0:
        w_in_H = coords_in_basis(W_basis, H_basis, r, F)
        a1w_in_H = coords_in_basis([vmul(a[1], w, F) for w in W_basis], H_basis, r, F)
        a2w_in_H = coords_in_basis([vmul(a[2], w, F) for w in W_basis], H_basis, r, F)
        # Delta_1(f, g, k) = (a1*f + a2*g, -f + a2*k, -g - a1*k)
        # Build columns in H^3 (length 3n)
        D1_cols = []
        # f block
        for idx_w in range(s):
            col = [F.zero] * (3 * n)
            for q in range(n):
                col[0 * n + q] = a1w_in_H[idx_w][q]
                col[1 * n + q] = F.neg(w_in_H[idx_w][q])
            D1_cols.append(col)
        # g block
        for idx_w in range(s):
            col = [F.zero] * (3 * n)
            for q in range(n):
                col[0 * n + q] = a2w_in_H[idx_w][q]
                col[2 * n + q] = F.neg(w_in_H[idx_w][q])
            D1_cols.append(col)
        # k block
        for idx_w in range(s):
            col = [F.zero] * (3 * n)
            for q in range(n):
                col[1 * n + q] = a2w_in_H[idx_w][q]
                col[2 * n + q] = F.neg(a1w_in_H[idx_w][q])
            D1_cols.append(col)
        # Verify im(Delta_1) subset ker(H^3 -> HP_1)
        for col in D1_cols:
            eval_vec = [F.zero] * r
            for blk, mult in [(0, a[0]), (1, a[1]), (2, a[2])]:
                for q in range(n):
                    coeff = col[blk * n + q]
                    if not F.is_zero(coeff):
                        for t in range(r):
                            eval_vec[t] = F.add(eval_vec[t], F.mul(coeff, F.mul(mult[t], H_basis[q][t])))
            assert all(F.is_zero(val) for val in eval_vec), "im(Delta_1) not in ker(H^3 -> HP_1)"
        rk_D1 = mat_rank(D1_cols, 3 * n, F)
        assert 3 * s - rk_D1 == i_dim, f"ker(Delta_1)={3*s-rk_D1} != i={i_dim}"
    else:
        w_in_H = a1w_in_H = a2w_in_H = []
        rk_D1 = 0
    h_1 = (3 * n - dim_HP1) - rk_D1
    assert h_1 >= 0, f"Negative h_1={h_1}"
    assert dim_HP1 == 3 * v + i_dim - h_1, "Koszul identity 1 failed"

    # Second Koszul layer: HP_2 and D_2: (W otimes P_1)^3 -> K_2(H) subset H otimes P_2
    P2_mults = [
        a[0],
        a[1],
        a[2],
        vmul(a[1], a[1], F),
        vmul(a[1], a[2], F),
        vmul(a[2], a[2], F),
    ]
    HP2_gens = [vmul(pm, h, F) for pm in P2_mults for h in H_basis]
    HP2_basis, _ = rref(HP2_gens, r, F)
    L_dim = len(HP2_basis)
    dim_K2H = 6 * n - L_dim

    # Monomial product map (X_a * X_c) -> index in P2_mults (0:00, 1:01, 2:02, 3:11, 4:12, 5:22)
    P1_P1_to_P2 = [
        [0, 1, 2],
        [1, 3, 4],
        [2, 4, 5],
    ]
    if s > 0:
        D2_cols = []
        # Ordering of (W otimes P_1)^3: block in {0:(01), 1:(02), 2:(12)}, deg_idx c in {0,1,2}, w_idx in 0..s-1
        for blk in range(3):
            for c_idx in range(3):
                for idx_w in range(s):
                    col = [F.zero] * (6 * n)
                    if blk == 0:
                        # (X_1 - a_1 X_0) * (w otimes X_c) = w otimes (X_1 X_c) - (a_1 w) otimes (X_0 X_c)
                        m_pos = P1_P1_to_P2[1][c_idx]
                        m_neg = P1_P1_to_P2[0][c_idx]
                        for q in range(n):
                            col[m_pos * n + q] = F.add(col[m_pos * n + q], w_in_H[idx_w][q])
                            col[m_neg * n + q] = F.sub(col[m_neg * n + q], a1w_in_H[idx_w][q])
                    elif blk == 1:
                        # (X_2 - a_2 X_0) * (w otimes X_c)
                        m_pos = P1_P1_to_P2[2][c_idx]
                        m_neg = P1_P1_to_P2[0][c_idx]
                        for q in range(n):
                            col[m_pos * n + q] = F.add(col[m_pos * n + q], w_in_H[idx_w][q])
                            col[m_neg * n + q] = F.sub(col[m_neg * n + q], a2w_in_H[idx_w][q])
                    else:
                        # (a_1 X_2 - a_2 X_1) * (w otimes X_c)
                        m_pos = P1_P1_to_P2[2][c_idx]
                        m_neg = P1_P1_to_P2[1][c_idx]
                        for q in range(n):
                            col[m_pos * n + q] = F.add(col[m_pos * n + q], a1w_in_H[idx_w][q])
                            col[m_neg * n + q] = F.sub(col[m_neg * n + q], a2w_in_H[idx_w][q])
                    D2_cols.append(col)
        # Verify im(D_2) subset K_2(H)
        for col in D2_cols:
            eval_vec = [F.zero] * r
            for m_idx in range(6):
                pm = P2_mults[m_idx]
                for q in range(n):
                    coeff = col[m_idx * n + q]
                    if not F.is_zero(coeff):
                        for t in range(r):
                            eval_vec[t] = F.add(eval_vec[t], F.mul(coeff, F.mul(pm[t], H_basis[q][t])))
            assert all(F.is_zero(val) for val in eval_vec), "im(D_2) not in K_2(H)"
        rk_D2 = mat_rank(D2_cols, 6 * n, F)
        # Also verify the s + 3*i visible kernel vectors explicitly
        vis_ker = []
        # 1. (X_2 w, -X_1 w, X_0 w)
        for idx_w in range(s):
            kv = [F.zero] * (9 * s)
            kv[0 * 3 * s + 2 * s + idx_w] = F.one
            kv[1 * 3 * s + 1 * s + idx_w] = F.neg(F.one)
            kv[2 * 3 * s + 0 * s + idx_w] = F.one
            vis_ker.append(kv)
        # 2. (a_2 f, -a_1 f, f) for f in I otimes P_1
        if i_dim > 0:
            i_in_W = coords_in_basis(I_basis, W_basis, r, F)
            a1i_in_W = coords_in_basis([vmul(a[1], iv, F) for iv in I_basis], W_basis, r, F)
            a2i_in_W = coords_in_basis([vmul(a[2], iv, F) for iv in I_basis], W_basis, r, F)
            for c_idx in range(3):
                for idx_i in range(i_dim):
                    kv = [F.zero] * (9 * s)
                    for idx_w in range(s):
                        kv[0 * 3 * s + c_idx * s + idx_w] = a2i_in_W[idx_i][idx_w]
                        kv[1 * 3 * s + c_idx * s + idx_w] = F.neg(a1i_in_W[idx_i][idx_w])
                        kv[2 * 3 * s + c_idx * s + idx_w] = i_in_W[idx_i][idx_w]
                    vis_ker.append(kv)
        assert mat_rank(vis_ker, 9 * s, F) == s + 3 * i_dim
        # Check D2(kv) == 0 for every visible kernel vector
        D2_mat = [[D2_cols[c_i][r_i] for c_i in range(9 * s)] for r_i in range(6 * n)]
        for kv in vis_ker:
            for r_i in range(6 * n):
                acc = F.zero
                for c_i in range(9 * s):
                    if not F.is_zero(kv[c_i]) and not F.is_zero(D2_mat[r_i][c_i]):
                        acc = F.add(acc, F.mul(D2_mat[r_i][c_i], kv[c_i]))
                assert F.is_zero(acc), "Visible Koszul kernel vector not in ker(D_2)"
    else:
        rk_D2 = 0
    k_2 = (9 * s - rk_D2) - s - 3 * i_dim
    h_2 = dim_K2H - rk_D2
    assert k_2 >= 0, f"Negative k_2={k_2}"
    assert h_2 >= 0, f"Negative h_2={h_2}"
    assert L_dim == 6 * n - 8 * s + 3 * i_dim + k_2 - h_2, "Koszul identity 2 failed"

    # --- E, T, B, EE, kappa (direction-independent on H) ---
    H_coords = coords_in_basis(H_basis, qzcol, r, F) if n > 0 else []
    H_a1_coords = coords_in_basis([vmul(a[1], h, F) for h in H_basis], qzcol, r, F) if n > 0 else []
    H_a2_coords = coords_in_basis([vmul(a[2], h, F) for h in H_basis], qzcol, r, F) if n > 0 else []

    def psi_on_H_idx(idx_h):
        h = H_basis[idx_h]
        pih = pi_of_coords(H_coords[idx_h])
        return [F.add(pih[t], F.mul(b[0][t], h[t])) for t in Omega]

    psi_cols = [psi_on_H_idx(idx_h) for idx_h in range(n)]
    B_dim = mat_rank(psi_cols, len(Omega), F) if (n > 0 and Omega) else 0
    N_dim = n - B_dim
    if n > 0 and Omega:
        psi_mat = [[psi_cols[j][om_i] for j in range(n)] for om_i in range(len(Omega))]
        E_Hcoords = nullspace(psi_mat, n, F)
    else:
        E_Hcoords = [[F.one if i2 == j else F.zero for j in range(n)] for i2 in range(n)]
    assert len(E_Hcoords) == N_dim

    E_basis = []
    for ec in E_Hcoords:
        ev = [F.zero] * r
        for j in range(n):
            if not F.is_zero(ec[j]):
                for t in range(r):
                    ev[t] = F.add(ev[t], F.mul(ec[j], H_basis[j][t]))
        E_basis.append(ev)

    T_basis = intersect_spaces(W_basis, E_basis, r, F)
    t_dim = len(T_basis)

    # u_1, u_2 on H and E
    u1_H, u2_H = [], []
    for idx_h in range(n):
        h = H_basis[idx_h]
        pih = pi_of_coords(H_coords[idx_h])
        pia1h = pi_of_coords(H_a1_coords[idx_h])
        pia2h = pi_of_coords(H_a2_coords[idx_h])
        u1_H.append([F.add(F.sub(pia1h[t], F.mul(a[1][t], pih[t])), F.mul(c[1][t], h[t])) for t in range(r)])
        u2_H.append([F.add(F.sub(pia2h[t], F.mul(a[2][t], pih[t])), F.mul(c[2][t], h[t])) for t in range(r)])

    u1_E, u2_E = [], []
    for ec in E_Hcoords:
        v1 = [F.zero] * r
        v2 = [F.zero] * r
        for j in range(n):
            if not F.is_zero(ec[j]):
                for t in range(r):
                    v1[t] = F.add(v1[t], F.mul(ec[j], u1_H[j][t]))
                    v2[t] = F.add(v2[t], F.mul(ec[j], u2_H[j][t]))
        u1_E.append(v1)
        u2_E.append(v2)
    EE_dim = mat_rank(u1_E + u2_E, r, F) if N_dim > 0 else 0

    # kappa = dim(B_space + c_1 T + c_2 T) - dim(c_1 T + c_2 T) on Omega
    c1T_c2T_om = (
        [[F.mul(c[1][t], tv[t]) for t in Omega] for tv in T_basis]
        + [[F.mul(c[2][t], tv[t]) for t in Omega] for tv in T_basis]
    )
    dim_cT = mat_rank(c1T_c2T_om, len(Omega), F) if (t_dim > 0 and Omega) else 0
    assert dim_cT == 2 * t_dim, f"Combined c-pair injectivity on T failed: {dim_cT} != {2*t_dim}"
    dim_B_cT = mat_rank(psi_cols + c1T_c2T_om, len(Omega), F) if Omega else 0
    kappa_dim = dim_B_cT - dim_cT

    # Pair-space D_S and a''_S
    if Y:
        ds_eqs = [[F.mul(b[0][t], S_basis[j][t]) for j in range(dim_S)] + [F.neg(Kp[j][t]) for j in range(k)] for t in Y]
        D_S = len(nullspace(ds_eqs, dim_S + k, F))
    else:
        D_S = dim_S + k
    assert D_S == u + d_Om + q_val, f"D_S({D_S}) != u+d_Om+q ({u+d_Om+q_val})"
    # a''_S = dim {f in S : b_0 f in K'} (handles vanishing b_0 coordinates)
    if dim_S > 0:
        app_eqs = [[F.mul(b[0][t], S_basis[j][t]) for j in range(dim_S)] + [F.neg(Kp[j2][t]) for j2 in range(k)] for t in range(r)]
        a_pp_S = len(nullspace(app_eqs, dim_S + k, F))
    else:
        a_pp_S = 0
    assert a_pp_S <= d, f"a''_S({a_pp_S}) > d({d})"

    # --- Helper to evaluate a constant direction lambda = (1, T) ---
    def eval_direction(T_cand):
        al_lam = [F.add(a[1][t], F.mul(T_cand, a[2][t])) for t in range(r)]
        bl_lam = [F.add(b[1][t], F.mul(T_cand, b[2][t])) for t in range(r)]
        cl_lam = [F.add(c[1][t], F.mul(T_cand, c[2][t])) for t in range(r)]
        if any(F.is_zero(cl_lam[t]) for t in Omega):
            return None
        # R = rk(u_lam|_E)
        ul_E = [vadd(u1_E[j], [F.mul(T_cand, x) for x in u2_E[j]], F) for j in range(N_dim)]
        R_dir = mat_rank(ul_E, r, F) if N_dim > 0 else 0

        # H_lambda = {h in J : a_lam h in J}
        dom_m = [[F.mul(al_lam[t], qzcol[j][t]) for j in range(m)] + [F.neg(qzcol[j][t]) for j in range(m)] for t in range(r)]
        dom_ns = nullspace(dom_m, 2 * m, F)
        dim_Hlam = len(dom_ns)

        A_lam = [F.add(A[1][t], F.mul(T_cand, A[2][t])) for t in range(r)]
        B_lam = [F.add(B_mat[1][t], F.mul(T_cand, B_mat[2][t])) for t in range(r)]
        Del_lam = [F.sub(F.mul(A[0][t], B_lam[t]), F.mul(A_lam[t], B_mat[0][t])) for t in range(r)]

        ul_list, wl_list, sc_img, raw_img, kap_list = [], [], [], [], []
        for vec in dom_ns:
            xi = vec[:m]
            eta = vec[m:]
            h = vec_of_coords(xi)
            pih = pi_of_coords(xi)
            pilh = pi_of_coords(eta)
            ul = [F.add(F.sub(pilh[t], F.mul(al_lam[t], pih[t])), F.mul(cl_lam[t], h[t])) for t in range(r)]
            wl = [F.sub(F.mul(b[0][t], pilh[t]), F.mul(bl_lam[t], pih[t])) for t in range(r)]
            ul_list.append(ul)
            wl_list.append(wl)
            sc_img.append(vmul(b[0], ul, F))
            raw_img.append([F.mul(B_mat[0][t], F.mul(Del_lam[t], F.mul(h[t], Dinv[t]))) for t in range(r)])
            kap_list.append([F.sub(pih[t], F.mul(b[0][t], h[t])) for t in range(r)])

        t_lam_sc = mat_rank(C_basis + sc_img, r, F) - dim_C
        t_lam_raw = mat_rank(Q_raw_basis + raw_img, r, F) - dim_C
        assert t_lam_sc == t_lam_raw, f"t_lam scaled ({t_lam_sc}) != raw ({t_lam_raw})"

        eps_lam = mat_rank(ul_list, r, F) if dim_Hlam > 0 else 0
        nu_lam = mat_rank([[uv[t] for t in Y] for uv in ul_list], len(Y), F) if (dim_Hlam > 0 and Y) else 0
        g_lam = mat_rank(S_basis + kap_list, r, F) - dim_S

        # W_lam = w_lam(ker(u_lam|_{H_lam}))
        if dim_Hlam > 0:
            ul_mat = [[ul_list[j][t] for j in range(dim_Hlam)] for t in range(r)]
            ker_ul = nullspace(ul_mat, dim_Hlam, F)
            W_lam_vecs = []
            for kv in ker_ul:
                wv = [F.zero] * r
                for j in range(dim_Hlam):
                    if not F.is_zero(kv[j]):
                        for t in range(r):
                            wv[t] = F.add(wv[t], F.mul(kv[j], wl_list[j][t]))
                W_lam_vecs.append(wv)
            sig_lam = mat_rank(W_lam_vecs, r, F) if W_lam_vecs else 0
            p_tW = mat_rank(C_basis + [vmul(b[0], wv, F) for wv in W_lam_vecs], r, F) - dim_C
        else:
            sig_lam = 0
            p_tW = 0

        return {
            "T": T_cand,
            "R": R_dir,
            "dim_Hlam": dim_Hlam,
            "eps": eps_lam,
            "sig": sig_lam,
            "nu": nu_lam,
            "t_lam": t_lam_sc,
            "p": p_tW,
            "g_lam": g_lam,
        }

    # Pick good direction(s)
    if T_val is not None:
        dir_res = eval_direction(T_val)
        assert dir_res is not None, "Given T_val is not a good direction (c_lam vanishes on Omega)"
    else:
        cands = []
        if is_qz:
            cand_Ts = [F.elem(3), F.elem(7), F.elem(13)]
        else:
            cand_Ts = [F.rand_nz(rng) for _ in range(3 if check_second_dir else 1)]
        for Tc in cand_Ts:
            dr = eval_direction(Tc)
            if dr is not None:
                cands.append(dr)
            if len(cands) >= (2 if check_second_dir else 1):
                break
        if not cands:
            for _ in range(50):
                dr = eval_direction(F.rand_nz(rng))
                if dr is not None:
                    cands.append(dr)
                    break
        assert cands, "Could not find a good direction lambda"
        # Pick direction with maximal R, maximal nu, minimal dim_Hlam (generic Zariski-open)
        cands.sort(key=lambda dr: (dr["R"], dr["nu"], dr["t_lam"], -dr["dim_Hlam"]), reverse=True)
        dir_res = cands[0]

    R_dir = dir_res["R"]
    eps_lam = dir_res["eps"]
    sig_lam = dir_res["sig"]
    nu_lam = dir_res["nu"]
    t_lam = dir_res["t_lam"]
    p_tW = dir_res["p"]
    g_lam = dir_res["g_lam"]
    dim_Hlam = dir_res["dim_Hlam"]

    # Constant pencil kappa_p (ChatGPT 8, §B.2)
    kappa_p = None
    if compute_kappa_p and Omega:
        T0_gens = []
        for i1 in range(3):
            for i2 in range(i1 + 1, 3):
                Dij = [F.sub(F.mul(A[i1][t], B_mat[i2][t]), F.mul(A[i2][t], B_mat[i1][t])) for t in range(r)]
                for col in pcol + qcol:
                    T0_gens.append([F.mul(Dij[t], col[t]) for t in Omega])
        T0_b, _ = rref(T0_gens, len(Omega), F)
        annT0 = nullspace(T0_b, len(Omega), F)
        Mz = [[F.mul(ar[idx], Az[i1][Omega[idx]]) for idx in range(len(Omega))] for i1 in range(3) for ar in annT0]
        M0 = [[F.mul(ar[idx], A[i1][Omega[idx]]) for idx in range(len(Omega))] for i1 in range(3) for ar in annT0]
        M1 = [[F.mul(ar[idx], B_mat[i1][Omega[idx]]) for idx in range(len(Omega))] for i1 in range(3) for ar in annT0]
        Lp = nullspace(Mz, len(Omega), F)
        Lc = nullspace(M0 + M1, len(Omega), F)
        kappa_p = len(Lp) - len(Lc)
    elif compute_kappa_p:
        kappa_p = 0

    # --- Control checks ---
    chk_DIM1 = (x == v + g + 2 * d + 2 * e + h_star)
    chk_DIM2 = (5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h_star)
    chk_Q19 = (B_dim + R_dir + nu_lam <= 2 * g + 4 * d)
    chk_R43 = (s <= t_dim + 3 * kappa_dim + 4 * nu_lam)
    chk_kap_bounds = (0 <= kappa_dim <= B_dim and B_dim - 2 * t_dim <= kappa_dim and kappa_dim + 2 * t_dim <= B_dim + EE_dim)
    chk_N0 = (2 * s + B_dim + R_dir + 2 * a_pp_S <= 3 * D_S + u_S + 3 * nu_lam)
    chk_K1 = (dim_HP1 == 3 * v + i_dim - h_1 and h_1 >= 0)
    chk_K2 = (L_dim == 6 * n - 8 * s + 3 * i_dim + k_2 - h_2 and k_2 >= 0 and h_2 >= 0)

    # Target inequalities (9), (9'), pure d-stratum
    slack_9 = (4 * d_Y + d + 3 * g) - 4 * t_lam
    slack_9p = (3 * d + 10 * g + 15 * e + 4 * h_star + 2 * nu_lam) - 12 * (t_lam - d_Y)
    pure_d = (g == 0 and d_Y == 0)
    slack_pure_d = d_Om - 4 * t_lam

    # Odd-char checks (L4, p <= t_lam, (7a), (7b))
    chk_L4 = (sig_lam <= eps_lam - nu_lam)
    chk_p_le_t = (p_tW <= t_lam)
    w_val = t_lam - d_Y
    chk_7a = (3 * m + 10 * g + 3 * d + 15 * e + 4 * h_star + 2 * nu_lam <= 8 * x + 12 * w_val)
    chk_7b = (9 * m + 35 * g + 30 * e + 10 * nu_lam <= 19 * x + 30 * d + 60 * w_val + 5 * h_star)

    return {
        "field": F.name,
        "char": F.char,
        "m": m, "r": r,
        "Om": len(Omega), "Y": len(Y),
        "s": s, "n": n, "v": v, "g": g, "d": d, "e": e, "h*": h_star, "x": x,
        "d_Om": d_Om, "d_Y": d_Y, "q": q_val, "u": u, "u_S": u_S, "t_lam": t_lam, "p": p_tW,
        "i": i_dim, "h1": h_1, "L": L_dim, "k2": k_2, "h2": h_2,
        "dim_HP1": dim_HP1, "dim_S": dim_S, "rho_J": rho_J, "dim_C": dim_C,
        "t_all": t_all, "d_C": d_C, "g_lam": g_lam, "kappa_p": kappa_p,
        "dim_Hlam": dim_Hlam, "eps": eps_lam, "sig": sig_lam, "nu": nu_lam,
        "B": B_dim, "N": N_dim, "R": R_dir, "EE": EE_dim, "t": t_dim, "kap": kappa_dim,
        "D_S": D_S, "a''_S": a_pp_S,
        "slack_9": slack_9, "slack_9p": slack_9p,
        "pure_d": pure_d, "slack_pure_d": slack_pure_d,
        "ok_9": slack_9 >= 0, "ok_9p": slack_9p >= 0,
        "ok_pure_d": (not pure_d) or (slack_pure_d >= 0),
        "ok_DIM1": chk_DIM1, "ok_DIM2": chk_DIM2,
        "ok_Q19": chk_Q19, "ok_R43": chk_R43 and chk_kap_bounds, "ok_N0": chk_N0,
        "ok_K1": chk_K1, "ok_K2": chk_K2,
        "ok_L4": chk_L4, "ok_p_le_t": chk_p_le_t, "ok_7a": chk_7a, "ok_7b": chk_7b,
    }


# =============================================================================
# 5. Standard Constructions: HK(3,2,3), Strassen(3,2,m), Active(3,2,15)
# =============================================================================

def build_hk_323(F):
    """Hopcroft-Kerr <3, 2, 3> (r = 15) from Grenzanalyse Anhang B / antigravity-rangschranke.md."""
    def transform_pair(pair_prods, M_A, idx_i, idx_j):
        det = M_A[0][0] * M_A[1][1] - M_A[0][1] * M_A[1][0]
        M_B = [[M_A[1][1] * det, -M_A[0][1] * det], [-M_A[1][0] * det, M_A[0][0] * det]]
        res = []
        for u4, v4 in pair_prods:
            u6, v6 = [0] * 6, [0] * 6
            for loc, glob in [(0, idx_i), (1, idx_j)]:
                u6[glob] += u4[loc] * M_A[0][0] + u4[2 + loc] * M_A[0][1]
                u6[3 + glob] += u4[loc] * M_A[1][0] + u4[2 + loc] * M_A[1][1]
                v6[glob] += v4[loc] * M_B[0][0] + v4[2 + loc] * M_B[1][0]
                v6[3 + glob] += v4[loc] * M_B[0][1] + v4[2 + loc] * M_B[1][1]
            res.append((u6, v6))
        return res

    extra01 = [([1, 0, 0, 1], [0, 1, 1, 0]), ([-1, 1, 0, 0], [1, 1, 0, 0]), ([0, 0, 1, -1], [0, 0, 1, 1])]
    prods = [
        ([1, 0, 0, 0, 0, 0], [1, 0, 0, -1, 0, 0]),
        ([1, 0, 0, 1, 0, 0], [0, 0, 0, 1, 0, 0]),
        ([0, 1, 0, 0, 1, 0], [0, 1, 0, 0, 0, 0]),
        ([0, 0, 0, 0, 1, 0], [0, -1, 0, 0, 1, 0]),
        ([0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0]),
        ([0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 1]),
    ] + transform_pair(extra01, [[1, 0], [0, 1]], 0, 1) \
      + transform_pair(extra01, [[1, 0], [1, -1]], 0, 2) \
      + transform_pair(extra01, [[-1, 1], [0, 1]], 2, 1)

    m = 3
    r = 15
    alphas = [[[F.elem(u6[i]), F.elem(u6[3 + i])] for i in range(3)] for u6, _ in prods]
    betas = [[ [F.elem(v6[j]) for j in range(3)], [F.elem(v6[3 + j]) for j in range(3)] ] for _, v6 in prods]

    # Solve T * G = Y for gammas in field F
    T_mat = [[F.mul(alphas[t][i1][l1], betas[t][l2][j1]) for t in range(r)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    Y_mat = [[F.one if (l1 == l2 and i1 == i2 and j1 == j2) else F.zero
              for i2 in range(3) for j2 in range(m)]
             for i1 in range(3) for l1 in range(2) for l2 in range(2) for j1 in range(m)]
    X = solve_linear(T_mat, Y_mat, F)
    if X is None:
        return None
    gammas = [[[X[t][i2 * m + j2] for j2 in range(m)] for i2 in range(3)] for t in range(r)]
    return m, alphas, betas, gammas


def build_strassen_32m(m, F, rng=None, extra=0, apply_gl=True):
    """Strassen-block + trivial decomposition of <3, 2, m> from antigravity-gegenlesung-ecke.md Anhang C."""
    if rng is None:
        rng = random.Random(12345)
    z, o, m1 = F.zero, F.one, F.neg(F.one)
    s222 = [
        ([[o, z], [z, o]], [[o, z], [z, o]], [[o, z], [z, o]]),
        ([[z, z], [o, o]], [[o, z], [z, z]], [[z, z], [o, m1]]),
        ([[o, z], [z, z]], [[z, o], [z, m1]], [[z, o], [z, o]]),
        ([[z, z], [z, o]], [[m1, z], [o, z]], [[o, z], [o, z]]),
        ([[o, o], [z, z]], [[z, z], [z, o]], [[m1, o], [z, z]]),
        ([[m1, z], [o, z]], [[o, o], [z, z]], [[z, z], [z, o]]),
        ([[z, o], [z, m1]], [[z, z], [o, o]], [[o, z], [z, z]]),
    ]
    alphas, betas, gammas = [], [], []
    col = 0
    while col + 2 <= m:
        for A2, B2, C2 in s222:
            A3 = [A2[0][:], A2[1][:], [z, z]]
            B3 = [[z] * m, [z] * m]
            C3 = [[z] * m for _ in range(3)]
            for rr in range(2):
                for cc in range(2):
                    B3[rr][col + cc] = B2[rr][cc]
                    C3[rr][col + cc] = C2[rr][cc]
            alphas.append(A3); betas.append(B3); gammas.append(C3)
        for cc in range(2):
            for kk in range(2):
                A3 = [[z, z], [z, z], [o if kk == 0 else z, o if kk == 1 else z]]
                B3 = [[z] * m, [z] * m]; B3[kk][col + cc] = o
                C3 = [[z] * m for _ in range(3)]; C3[2][col + cc] = o
                alphas.append(A3); betas.append(B3); gammas.append(C3)
        col += 2
    while col < m:
        for ii in range(3):
            for kk in range(2):
                A3 = [[z, z] for _ in range(3)]; A3[ii][kk] = o
                B3 = [[z] * m, [z] * m]; B3[kk][col] = o
                C3 = [[z] * m for _ in range(3)]; C3[ii][col] = o
                alphas.append(A3); betas.append(B3); gammas.append(C3)
        col += 1
    for _ in range(extra):
        while True:
            Ar = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
            if any(not F.is_zero(Ar[i][l]) for i in range(3) for l in range(2)):
                break
        Br = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
        Cr = [[F.rand(rng) for _ in range(m)] for _ in range(3)]
        alphas.append(Ar); betas.append(Br); gammas.append(Cr)
        alphas.append([row[:] for row in Ar]); betas.append([row[:] for row in Br])
        gammas.append([[F.neg(x) for x in row] for row in Cr])
    if apply_gl and not isinstance(F, RatQField):
        alphas, betas, gammas = random_gl_transform(m, alphas, betas, gammas, F, rng)
    return m, alphas, betas, gammas


def build_active_tlam_alg(F, seed=1, s_block=37, r_comp=60):
    """
    Active bilinear decomposition with t_lambda > 0 from antigravity-rangschranke.md §3.
    Works over any prime field or GF(2^k) (with enough elements).
    """
    rng = random.Random(seed)
    z, o = F.zero, F.one
    B_alphas, B_betas_6, seen = [], [], set()
    while len(B_alphas) < s_block:
        a0, b0, a1, b1 = [F.rand_nz(rng) for _ in range(4)]
        if F.is_zero(F.sub(F.mul(a0, b1), F.mul(a1, b0))):
            continue
        inv0 = F.inv(a0)
        key = (F.key(F.mul(b0, inv0)), F.key(F.mul(a1, inv0)), F.key(F.mul(b1, inv0)))
        if key in seen:
            continue
        seen.add(key)
        u, w, pf0, pf1 = [F.rand_nz(rng) for _ in range(4)]
        al = [[a0, b0], [a1, b1], [z, z]]
        be = [[z] * 6 for _ in range(2)]
        for ii, pf in [(0, pf0), (1, pf1)]:
            Ai, Bi = al[ii][0], al[ii][1]
            be[0][ii] = pf
            be[1][ii] = F.mul(Ai, u)
            be[0][ii + 3] = F.neg(F.mul(Bi, w))
            be[1][ii + 3] = F.add(pf, F.add(F.mul(Ai, w), F.mul(Bi, u)))
        B_alphas.append(al)
        B_betas_6.append(be)

    cols_4 = [0, 1, 3, 4]
    M_B, RHS_B = [], []
    for i in range(2):
        for l1 in range(2):
            for l2 in range(2):
                for idx_c, j in enumerate(cols_4):
                    M_B.append([F.mul(B_alphas[t][i][l1], B_betas_6[t][l2][j]) for t in range(s_block)])
                    RHS_B.append([o if (l1 == l2 and k2 == i * 4 + idx_c) else z for k2 in range(8)])
    ns_MB = nullspace(M_B, s_block, F)
    X_B = solve_linear(M_B, RHS_B, F)
    if X_B is None:
        return None
    m_sb = len(ns_MB)
    m_tot = 6 + m_sb

    C_alphas, C_betas_6 = [], []
    n_rk2 = min(15, r_comp // 3)
    for t in range(r_comp):
        if t < n_rk2:
            while True:
                al = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
                if mat_rank(al, 2, F) == 2:
                    break
        else:
            while True:
                vv = [F.rand(rng) for _ in range(3)]
                wv = [F.rand(rng) for _ in range(2)]
                if any(not F.is_zero(x) for x in vv) and any(not F.is_zero(x) for x in wv):
                    al = [[F.mul(vv[i], wv[l]) for l in range(2)] for i in range(3)]
                    break
        u, w = F.rand_nz(rng), F.rand_nz(rng)
        pf = [F.rand(rng) for _ in range(3)]
        be = [[z] * 6 for _ in range(2)]
        for i in range(3):
            Ai, Bi = al[i][0], al[i][1]
            be[0][i] = pf[i]
            be[1][i] = F.mul(Ai, u)
            be[0][i + 3] = F.neg(F.mul(Bi, w))
            be[1][i + 3] = F.add(pf[i], F.add(F.mul(Ai, w), F.mul(Bi, u)))
        C_alphas.append(al)
        C_betas_6.append(be)

    M_C, RHS_C = [], []
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(6):
                    M_C.append([F.mul(C_alphas[t][i][l1], C_betas_6[t][l2][j]) for t in range(r_comp)])
                    RHS_C.append([o if (l1 == l2 and not (i in (0, 1) and j in cols_4) and k2 == i * 6 + j) else z for k2 in range(18)])
    X_C = solve_linear(M_C, RHS_C, F)
    if X_C is None:
        return None

    alphas, betas, gammas = [], [], []
    for t in range(s_block):
        alphas.append(B_alphas[t])
        betas.append([[B_betas_6[t][l][j] if j < 6 else z for j in range(m_tot)] for l in range(2)])
        ng = [[z] * m_tot for _ in range(3)]
        for i in range(2):
            for idx_c, j in enumerate(cols_4):
                ng[i][j] = X_B[t][i * 4 + idx_c]
        for k2 in range(m_sb):
            ng[0][6 + k2] = ns_MB[k2][t]
            ng[1][6 + k2] = ns_MB[k2][t]
        gammas.append(ng)
    for t in range(r_comp):
        alphas.append(C_alphas[t])
        betas.append([[C_betas_6[t][l][j] if j < 6 else z for j in range(m_tot)] for l in range(2)])
        gammas.append([[X_C[t][i * 6 + j] if j < 6 else z for j in range(m_tot)] for i in range(3)])
    for i in range(3):
        for j in range(m_sb):
            for l in range(2):
                alphas.append([[o if (ii == i and ll == l) else z for ll in range(2)] for ii in range(3)])
                betas.append([[o if (ll == l and jj == 6 + j) else z for jj in range(m_tot)] for ll in range(2)])
                gammas.append([[o if (ii == i and jj == 6 + j) else z for jj in range(m_tot)] for ii in range(3)])
    return m_tot, alphas, betas, gammas


def format_row(label, res):
    """Formats a single summary line with all required quantities."""
    return (
        f"{label:32s} | {res['field']:8s} | m={res['m']:2d} r={res['r']:3d} "
        f"| s={res['s']:2d} n={res['n']:2d} v={res['v']:2d} g={res['g']:3d} d={res['d']:2d} "
        f"e={res['e']:3d} h*={res['h*']:2d} x={res['x']:3d} "
        f"| dO={res['d_Om']:2d} dY={res['d_Y']:2d} q={res['q']:2d} u={res['u']:2d} uS={res['u_S']:2d} "
        f"tL={res['t_lam']:2d} p={res['p']:2d} "
        f"| i={res['i']:2d} h1={res['h1']:2d} L={res['L']:2d} k2={res['k2']:2d} h2={res['h2']:2d} "
        f"| s9={res['slack_9']:4d} s9p={res['slack_9p']:5d} "
        f"| OK[9={int(res['ok_9'])},9'={int(res['ok_9p'])},K={int(res['ok_K1'] and res['ok_K2'])},"
        f"C={int(res['ok_DIM1'] and res['ok_DIM2'] and res['ok_Q19'] and res['ok_R43'] and res['ok_N0'])}]"
    )


if __name__ == "__main__":
    # Quick self-test on HK(3,2,3) over Q(z), Strassen(3,2,2) over GF(2^8), and Active(3,2,15) over F_101
    Fqz = RatQField()
    m_hk, al_hk, be_hk, ga_hk = build_hk_323(Fqz)
    res_hk = analyze_algorithm(m_hk, al_hk, be_hk, ga_hk, Fqz)
    print(format_row("HK(3,2,3) exact Q(z)", res_hk))

    F256 = GF2ExtField(8, 0x11B)
    m_s, al_s, be_s, ga_s = build_strassen_32m(2, F256, random.Random(7), extra=1)
    res_s = analyze_algorithm(m_s, al_s, be_s, ga_s, F256, random.Random(9))
    print(format_row("Strassen(3,2,2)+1 F_2^8", res_s))

    F10007 = PrimeField(10007)
    m_a, al_a, be_a, ga_a = build_active_tlam_alg(F10007, seed=2026, s_block=37, r_comp=60)
    res_a = analyze_algorithm(m_a, al_a, be_a, ga_a, F10007, random.Random(19))
    print(format_row("Active(3,2,15) F_10007", res_a))
