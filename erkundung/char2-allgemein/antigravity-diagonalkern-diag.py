#!/usr/bin/env python3
"""
Exact Diagnostic Engine for the Diagonal Kernel delta_T in Characteristic 2
(and Odd-Characteristic Control) for <3, 2, m> Bilinear Algorithms.

Pure Python 3 standard library (`python3 -I -B`), exact finite-field arithmetic
over GF(2^12), GF(2^16), and odd prime fields GF(p).

Measures for every Brent-verified, SC/FE-verified <3, 2, m> algorithm:
  - Profile: m, r, x, n, s, v, B, N, t, t_E, h*, g, d, d_Om, d_Y, e, nu, eps, sig, R, EE, EE_Om, q_Y, dim_K2
  - Triangular witness W_T on K_2(E) and its kernel dimension delta_T
  - Split of delta_T into Koszul part (y = x_{12} in T_E) and diagonal part D_*
    (e_0 + a_1^2 e_1 + a_2^2 e_2 = 0), following quadratisch/claudecode-606-char2.md
  - Rank of diagonal triples (rank 1, 2, or 3 in E^3, following versuche/V-Q1-diagonalkern-rang-drei.md)
  - B-part of D_* (triples whose lifts a_1 e_1, a_2 e_2 land in H minus E, mapping injectively
    into psi(H) rather than E = ker psi): delta_B_W <= delta_B_H <= delta_B_psi <= B
  - Checks: delta_T <= 2v, delta_T <= h*+v, delta_T <= N, delta_T <= d, delta_T <= 2v+h*,
    plus all known bounds and algebraic identities (DIM1-DIM3, Q19, R43, coupling (5), Q18').
"""

import random


# =============================================================================
# 1. Fast Exact Finite Fields: GF(2^deg) via Log/Antilog Tables & PrimeField
# =============================================================================

class FastGF2Ext:
    """Exact binary extension field GF(2^deg) modulo irreducible polynomial `irr`,
    accelerated via log/antilog lookup tables."""

    def __init__(self, deg, irr):
        self.deg = deg
        self.irr = irr
        self.size = 1 << deg
        self.mod = self.size - 1
        self.char = 2
        self.char2 = True
        self.name = f"F_{{2^{deg}}}"
        self.zero = 0
        self.one = 1

        # Find a primitive element of GF(2^deg)^*
        # Factorizations of 2^12 - 1 = 4095 = 3^2*5*7*13 and 2^16 - 1 = 65535 = 3*5*17*257
        factors = self._prime_factors(self.mod)
        gen = None
        for cand in range(2, self.size):
            if all(self._raw_pow(cand, self.mod // pf) != 1 for pf in factors):
                gen = cand
                break
        if gen is None:
            raise RuntimeError(f"No primitive element found for deg={deg}, irr={hex(irr)}")

        exp_t = [0] * (2 * self.mod + 2)
        log_t = [-1] * self.size
        x = 1
        for i in range(self.mod):
            exp_t[i] = x
            exp_t[i + self.mod] = x
            log_t[x] = i
            x = self._raw_mul(x, gen)
        assert x == 1, "Generator did not cycle at 2^deg - 1"
        self.exp = exp_t
        self.log = log_t

    @staticmethod
    def _prime_factors(n):
        res = []
        d = 2
        while d * d <= n:
            if n % d == 0:
                res.append(d)
                while n % d == 0:
                    n //= d
            d += 1
        if n > 1:
            res.append(n)
        return res

    def _raw_mul(self, a, b):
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

    def _raw_pow(self, a, e):
        res = 1
        base = a
        while e:
            if e & 1:
                res = self._raw_mul(res, base)
            base = self._raw_mul(base, base)
            e >>= 1
        return res

    def elem(self, v):
        if isinstance(v, int) and v in (0, 1, -1):
            return v & 1
        return v & self.mod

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
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def pow(self, a, e):
        if e == 0:
            return 1
        if a == 0:
            return 0
        return self.exp[(self.log[a] * e) % self.mod]

    def sqrt(self, a):
        """Unique square root in GF(2^deg): a^(2^(deg-1))."""
        if a == 0:
            return 0
        return self.exp[(self.log[a] << (self.deg - 1)) % self.mod]

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("Inverse of 0 in GF(2^deg)")
        return self.exp[self.mod - self.log[a]]

    def rand(self, rng):
        return rng.randrange(self.size)

    def rand_nz(self, rng):
        return rng.randrange(1, self.size)

    def key(self, a):
        return a


class FastPrimeField:
    """Exact prime field GF(p) for odd-characteristic controls."""

    def __init__(self, p):
        self.p = p
        self.char = p
        self.char2 = (p == 2)
        self.name = f"F_{p}"
        self.zero = 0
        self.one = 1

    def elem(self, v):
        return v % self.p

    def from_int(self, v):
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

    def pow(self, a, e):
        return pow(a, e, self.p)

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


# =============================================================================
# 2. Fast Exact Linear Algebra (Specialized Paths for GF(2^deg) and GF(p))
# =============================================================================

def rref(rows, ncols, F, stop_col=None):
    """Reduced row echelon form over F, pivoting up to `stop_col` (default `ncols`)."""
    if not rows or ncols == 0:
        return [], []
    if stop_col is None:
        stop_col = ncols
    nr = len(rows)
    if isinstance(F, FastGF2Ext):
        M = [list(r) for r in rows]
        exp_t, log_t, mod = F.exp, F.log, F.mod
        pivs = []
        row = 0
        for col in range(stop_col):
            piv = None
            for r in range(row, nr):
                if M[r][col]:
                    piv = r
                    break
            if piv is None:
                continue
            if piv != row:
                M[row], M[piv] = M[piv], M[row]
            rr = M[row]
            l_inv = mod - log_t[rr[col]]
            if l_inv != mod:
                rr = [exp_t[log_t[x] + l_inv] if x else 0 for x in rr]
                M[row] = rr
            nz = [(c, log_t[rr[c]]) for c in range(col + 1, ncols) if rr[c]]
            for r in range(nr):
                if r != row:
                    mr = M[r]
                    fac = mr[col]
                    if fac:
                        mr[col] = 0
                        lf = log_t[fac]
                        for c, lc in nz:
                            mr[c] ^= exp_t[lf + lc]
            pivs.append(col)
            row += 1
            if row == nr:
                break
        return M[:row], pivs

    if isinstance(F, FastPrimeField):
        p = F.p
        M = [[x % p for x in r] for r in rows]
        pivs = []
        row = 0
        for col in range(stop_col):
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
    pivs = []
    row = 0
    for col in range(stop_col):
        piv = None
        for r in range(row, nr):
            if not F.is_zero(M[r][col]):
                piv = r
                break
        if piv is None:
            continue
        if piv != row:
            M[row], M[piv] = M[piv], M[row]
        inv = F.inv(M[row][col])
        rr = [F.mul(x, inv) if not F.is_zero(x) else F.zero for x in M[row]]
        M[row] = rr
        for r in range(nr):
            if r != row and not F.is_zero(M[r][col]):
                fac = M[r][col]
                mr = M[r]
                for c in range(col, ncols):
                    if not F.is_zero(rr[c]):
                        mr[c] = F.sub(mr[c], F.mul(fac, rr[c]))
        pivs.append(col)
        row += 1
        if row == nr:
            break
    return M[:row], pivs


def mat_rank(rows, ncols, F):
    return len(rref(rows, ncols, F)[0])


def nullspace(rows, ncols, F):
    """Basis of {x in F^ncols : M x = 0}."""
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
        for r_i, pc in enumerate(pivs):
            if not F.is_zero(B[r_i][fc]):
                v[pc] = F.neg(B[r_i][fc])
        basis.append(v)
    return basis


def solve_linear(A, B, F):
    """Solve A X = B where A is (nr x nc) and B is (nr x nrhs). Returns X or None."""
    nr = len(A)
    nc = len(A[0])
    nrhs = len(B[0])
    aug = [list(A[r_i]) + list(B[r_i]) for r_i in range(nr)]
    R, pivs = rref(aug, nc + nrhs, F)
    for pc in pivs:
        if pc >= nc:
            return None
    X = [[F.zero] * nrhs for _ in range(nc)]
    for i, pc in enumerate(pivs):
        row = R[i]
        for k in range(nrhs):
            X[pc][k] = row[nc + k]
    return X


def intersect_spaces(B1, B2, ncols, F):
    """Row-space intersection of bases B1 and B2 in F^ncols."""
    k1, k2 = len(B1), len(B2)
    if k1 == 0 or k2 == 0:
        return []
    eqs = [[B1[i][c] for i in range(k1)] + [F.neg(B2[j][c]) for j in range(k2)] for c in range(ncols)]
    res = []
    for sol in nullspace(eqs, k1 + k2, F):
        v = [F.zero] * ncols
        for i in range(k1):
            c_ = sol[i]
            if not F.is_zero(c_):
                row = B1[i]
                for col in range(ncols):
                    if not F.is_zero(row[col]):
                        v[col] = F.add(v[col], F.mul(c_, row[col]))
        res.append(v)
    return rref(res, ncols, F)[0]


def mat_mul(A, B, F):
    nr, nk, nc = len(A), len(A[0]), len(B[0])
    C = [[F.zero] * nc for _ in range(nr)]
    if isinstance(F, FastGF2Ext):
        exp_t, log_t = F.exp, F.log
        for i in range(nr):
            ci = C[i]
            ai = A[i]
            for k in range(nk):
                aik = ai[k]
                if aik:
                    la = log_t[aik]
                    bk = B[k]
                    for j in range(nc):
                        bkj = bk[j]
                        if bkj:
                            ci[j] ^= exp_t[la + log_t[bkj]]
        return C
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
    return [[M[r_i][c_i] for r_i in range(len(M))] for c_i in range(len(M[0]))]


def vmul(u, v, F):
    return [F.mul(a, b) for a, b in zip(u, v)]


def vadd(u, v, F):
    return [F.add(a, b) for a, b in zip(u, v)]


def vsub(u, v, F):
    return [F.sub(a, b) for a, b in zip(u, v)]


def vscale(s, v, F):
    return [F.mul(s, x) for x in v]


def combine_rows(coeffs, basis, width, F):
    out = [F.zero] * width
    for c_, row in zip(coeffs, basis):
        if not F.is_zero(c_):
            for i in range(width):
                if not F.is_zero(row[i]):
                    out[i] = F.add(out[i], F.mul(c_, row[i]))
    return out


class QuotientProj:
    """Fast projection F^width -> F^width / span(rows) via pivot reduction."""

    def __init__(self, rows, width, F):
        self.width = width
        self.F = F
        self.basis, self.pivots = rref(rows, width, F)

    def __call__(self, v):
        rem = list(v)
        F = self.F
        for row, p in zip(self.basis, self.pivots):
            fac = rem[p]
            if not F.is_zero(fac):
                for c in range(p, self.width):
                    if not F.is_zero(row[c]):
                        rem[c] = F.sub(rem[c], F.mul(fac, row[c]))
        return rem

    def contains(self, v):
        return all(self.F.is_zero(x) for x in self(v))


# =============================================================================
# 3. Exact Brent Verification & Polynomial Fiber Property (FE)
# =============================================================================

def verify_brent(m, alphas, betas, gammas, F):
    """Exact verification of all 36*m^2 Brent equations for <3, 2, m>."""
    r = len(alphas)
    if r != len(betas) or r != len(gammas):
        return False, "Length mismatch"
    for t in range(r):
        if all(F.is_zero(alphas[t][i][l]) for i in range(3) for l in range(2)):
            return False, f"Zero alpha at index {t}"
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
        row = prod[row_idx]
        for i2 in range(3):
            for j2 in range(m):
                expected = F.one if (tgt is not None and tgt == (i2, j2)) else F.zero
                if row[i2 * m + j2] != expected:
                    return False, f"Brent mismatch at row={row_idx}, col=({i2},{j2})"
    return True, "OK"


def check_fiber_property_poly(alphas, F):
    """Exact polynomial-in-z Fiber Property (FE) check (independent of z)."""
    r = len(alphas)
    rks = [mat_rank(alphas[t], 2, F) for t in range(r)]

    def poly_eq(x0, x1, y0, y1, u0, u1, v0, v1):
        l0 = F.mul(x0, u0)
        l1 = F.add(F.mul(x0, u1), F.mul(x1, u0))
        l2 = F.mul(x1, u1)
        r0 = F.mul(y0, v0)
        r1 = F.add(F.mul(y0, v1), F.mul(y1, v0))
        r2 = F.mul(y1, v1)
        return (l0, l1, l2) == (r0, r1, r2)

    # Projective fiber signature at two random z values would miss nothing,
    # but let's group by exact rational equivalence classes using polynomial check.
    # For fast O(r) grouping when fibers are distinct, hash at a fixed z = 17 first.
    # Actually check pairwise only inside buckets that collide at a test z!
    rng = random.Random(9991)
    # Pick z_test where A0 + z*B0 != 0 for all t? Even simpler: normalize col0 + z*col1 in P^2!
    for _ in range(20):
        zt = F.rand_nz(rng)
        pts = []
        ok_z = True
        for t in range(r):
            v = [F.add(alphas[t][i][0], F.mul(zt, alphas[t][i][1])) for i in range(3)]
            nz = next((x for x in v if not F.is_zero(x)), None)
            if nz is None:
                ok_z = False
                break
            inv = F.inv(nz)
            pts.append(tuple(F.key(F.mul(x, inv)) for x in v))
        if ok_z:
            break
    buckets = {}
    for t, pt in enumerate(pts):
        buckets.setdefault(pt, []).append(t)
    for idxs in buckets.values():
        if len(idxs) < 2:
            continue
        for i_a in range(len(idxs)):
            t = idxs[i_a]
            a0, b0 = [alphas[t][k][0] for k in range(3)], [alphas[t][k][1] for k in range(3)]
            for i_b in range(i_a + 1, len(idxs)):
                u = idxs[i_b]
                a2, b2 = [alphas[u][k][0] for k in range(3)], [alphas[u][k][1] for k in range(3)]
                # Check if A_t(z) and A_u(z) are proportional as polynomials in z
                same_pt = all(
                    poly_eq(a0[i], b0[i], a2[i], b2[i], a2[j], b2[j], a0[j], b0[j])
                    for i, j in ((0, 1), (0, 2), (1, 2))
                )
                if not same_pt:
                    continue
                if rks[t] == 1 and rks[u] == 1:
                    continue
                # Must have proportional alpha_t and alpha_u as 3x2 matrices
                ft = [alphas[t][i][l] for i in range(3) for l in range(2)]
                fu = [alphas[u][i][l] for i in range(3) for l in range(2)]
                if mat_rank([ft, fu], 6, F) > 1:
                    return False
    return True


# =============================================================================
# 4. Complete Diagonal-Kernel Measurement Engine
# =============================================================================

def _inner_step(B_prev, a1, a2, r, F):
    """Given basis B_prev of J_k in F^r, returns basis of {h in J_k : a1*h, a2*h in J_k}."""
    nk = len(B_prev)
    if nk == 0:
        return []
    eqs = []
    for t in range(r):
        a1t, a2t = a1[t], a2[t]
        eqs.append([F.mul(a1t, B_prev[j][t]) for j in range(nk)]
                   + [F.neg(B_prev[j][t]) for j in range(nk)] + [F.zero] * nk)
        eqs.append([F.mul(a2t, B_prev[j][t]) for j in range(nk)]
                   + [F.zero] * nk + [F.neg(B_prev[j][t]) for j in range(nk)])
    ns = nullspace(eqs, 3 * nk, F)
    vecs = [combine_rows(sol[:nk], B_prev, r, F) for sol in ns]
    return rref(vecs, r, F)[0]


def analyze_diagonalkern(m, alphas, betas, gammas, F, seed=7,
                         check_brent=True, check_fe_poly=True):
    """Full exact measurement of profile, K_2(E), W_T, delta_T, Koszul/diagonal split,
    triple ranks, B-part (psi image outside E), and all target inequalities."""
    r = len(alphas)
    if check_brent:
        ok, msg = verify_brent(m, alphas, betas, gammas, F)
        if not ok:
            raise AssertionError(f"Brent verification failed: {msg}")
    fe_poly = check_fiber_property_poly(alphas, F) if check_fe_poly else True

    rng = random.Random(seed)
    chosen = None
    for _ in range(300):
        G = [[F.rand(rng) for _ in range(3)] for _ in range(3)]
        if mat_rank(G, 3, F) != 3:
            continue
        z = F.rand_nz(rng)
        tA = [mat_mul(G, al, F) for al in alphas]
        D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
        if any(F.is_zero(x) for x in D):
            continue
        Dinv = [F.inv(x) for x in D]
        a1_t = [F.mul(F.add(tA[t][1][0], F.mul(z, tA[t][1][1])), Dinv[t]) for t in range(r)]
        a2_t = [F.mul(F.add(tA[t][2][0], F.mul(z, tA[t][2][1])), Dinv[t]) for t in range(r)]
        b0_t = [F.mul(tA[t][0][1], Dinv[t]) for t in range(r)]
        b1_t = [F.mul(tA[t][1][1], Dinv[t]) for t in range(r)]
        b2_t = [F.mul(tA[t][2][1], Dinv[t]) for t in range(r)]
        c1_t = [F.sub(b1_t[t], F.mul(a1_t[t], b0_t[t])) for t in range(r)]
        c2_t = [F.sub(b2_t[t], F.mul(a2_t[t], b0_t[t])) for t in range(r)]
        Om_t = [t for t in range(r) if not (F.is_zero(c1_t[t]) and F.is_zero(c2_t[t]))]
        Y_t = [t for t in range(r) if F.is_zero(c1_t[t]) and F.is_zero(c2_t[t])]
        if not (all(mat_rank(alphas[t], 2, F) == 2 for t in Om_t)
                and all(mat_rank(alphas[t], 2, F) == 1 for t in Y_t)):
            continue
        fib_om = {}
        fe_ok = True
        for t in Om_t:
            fk = (F.key(a1_t[t]), F.key(a2_t[t]))
            bv = (F.key(b0_t[t]), F.key(b1_t[t]), F.key(b2_t[t]))
            prev = fib_om.get(fk)
            if prev is None:
                fib_om[fk] = bv
            elif prev != bv:
                fe_ok = False
                break
        if not fe_ok:
            continue
        fib_y = {(F.key(a1_t[t]), F.key(a2_t[t])) for t in Y_t}
        if not set(fib_om).isdisjoint(fib_y):
            continue
        chosen = (G, tA, D, Dinv, z, a1_t, a2_t, b0_t, b1_t, b2_t, c1_t, c2_t, Om_t, Y_t)
        break
    assert chosen is not None, f"Could not find valid SC/FE moving frame (seed={seed})"
    G, tA, D, Dinv, z, a1, a2, b0, b1, b2, c1, c2, Omega, Y = chosen
    a = [[F.one] * r, a1, a2]
    b = [b0, b1, b2]
    c = [[F.zero] * r, c1, c2]
    zero_r = [F.zero] * r

    GinvT = mat_transpose(mat_inv(G, F))
    tG = [mat_mul(GinvT, ga, F) for ga in gammas]

    def on(idx, vec):
        return [vec[i] for i in idx]

    # Output kernel K' and K''
    Wout = [[tG[t][i][j] for t in range(r)] for i in range(3) for j in range(m)]
    assert mat_rank(Wout, r, F) == 3 * m, "W_out rank < 3m"
    C_raw = nullspace(Wout, r, F)
    k = len(C_raw)
    Kp = [vmul(Dinv, cv, F) for cv in C_raw]

    # J = im(q_z), pi
    pcol = [[betas[t][0][j] for t in range(r)] for j in range(m)]
    qcol = [[betas[t][1][j] for t in range(r)] for j in range(m)]
    qzcol = [[F.sub(qcol[j][t], F.mul(z, pcol[j][t])) for t in range(r)] for j in range(m)]
    qp, qp_pivs = rref([qzcol[j] + pcol[j] for j in range(m)], 2 * r, F, stop_col=r)
    assert len(qp_pivs) == m, "J_z rank < m"
    pi_rows = [row[r:] for row in qp]
    j_proj = QuotientProj(qzcol, r, F)

    def pi(vec):
        # Fast O(m*r) exact evaluation of pi on vec in J
        return combine_rows([vec[pc] for pc in qp_pivs], pi_rows, r, F)

    # S, K'', syzygies, Theta, u_B, q_Y
    S_gens = qzcol + [vmul(a1, v, F) for v in qzcol] + [vmul(a2, v, F) for v in qzcol]
    S_basis, _ = rref(S_gens, r, F)
    dim_S = len(S_basis)
    g = k - dim_S
    rho_J = 3 * m - dim_S

    Kpp_basis, _ = rref(Kp + [vmul(a1, v, F) for v in Kp] + [vmul(a2, v, F) for v in Kp], r, F)
    dim_Kpp = len(Kpp_basis)
    d = dim_Kpp - k - rho_J

    F_Om = [[F.one if t == om else F.zero for t in range(r)] for om in Omega]
    U_basis = intersect_spaces(Kp, F_Om, r, F)
    M_Om = intersect_spaces(Kpp_basis, F_Om, r, F)
    d_Om = len(M_Om) - len(U_basis) - rho_J
    d_Y = d - d_Om

    # Syzygy space J_0^3 -> u_B(J_0^3)|_Y -> q_Y
    syz_mat = [[S_gens[col][t] for col in range(3 * m)] for t in range(r)]
    syz_ns = nullspace(syz_mat, 3 * m, F)
    assert len(syz_ns) == rho_J
    u_gen = [vsub(vmul(a[i], pcol[j], F), vmul(b[i], qzcol[j], F), F)
             for i in range(3) for j in range(m)]
    # Wait: u_B(j) = sum_i a_i pi(j_i) - sum_i b_i j_i; for j_i = qzcol[j], pi(j_i) = pcol[j]!
    u_syz = [combine_rows(sv, u_gen, r, F) for sv in syz_ns]
    q_Y = mat_rank([on(Y, uv) for uv in u_syz], len(Y), F) if (u_syz and Y) else 0

    # H, W = V_0, n, s, v, h*, e, x
    H_basis = _inner_step(qzcol, a1, a2, r, F)
    W_basis = _inner_step(H_basis, a1, a2, r, F)
    n = len(H_basis)
    s = len(W_basis)
    v = n - s
    h_star = rho_J - 3 * n + s
    e = 3 * k - 3 * m + n - dim_Kpp
    x = 5 * r - 24 * m

    # psi, B = dim psi(H), E = ker psi, N = dim E, T = W cap E, T_E = {y in E : a1 y, a2 y in E}
    def psi(h):
        pih = pi(h)
        return [F.add(pih[t], F.mul(b0[t], h[t])) for t in Omega]

    psi_cols = [psi(h) for h in H_basis]
    B_dim = mat_rank(psi_cols, len(Omega), F) if (n > 0 and Omega) else 0
    N_dim = n - B_dim
    if n > 0 and Omega:
        psi_mat = [[psi_cols[j][i] for j in range(n)] for i in range(len(Omega))]
        E_Hcoords = nullspace(psi_mat, n, F)
        E_basis = [combine_rows(ec, H_basis, r, F) for ec in E_Hcoords]
    else:
        E_basis = list(H_basis)
    assert len(E_basis) == N_dim

    T_basis = intersect_spaces(W_basis, E_basis, r, F)
    t_dim = len(T_basis)
    T_E_basis = _inner_step(E_basis, a1, a2, r, F)
    t_E_dim = len(T_E_basis)

    # Directional u and w
    def u_dir(h, ai, ci):
        pih = pi(h)
        piah = pi(vmul(ai, h, F))
        return [F.add(F.sub(piah[idx], F.mul(ai[idx], pih[idx])), F.mul(ci[idx], h[idx])) for idx in range(r)]

    def w_dir(h, ai, ci):
        pih = pi(h)
        piah = pi(vmul(ai, h, F))
        bi_t = [F.add(F.mul(ai[idx], b0[idx]), ci[idx]) for idx in range(r)]
        return [F.sub(F.mul(b0[idx], piah[idx]), F.mul(bi_t[idx], pih[idx])) for idx in range(r)]

    u1_E = [u_dir(h, a1, c1) for h in E_basis]
    u2_E = [u_dir(h, a2, c2) for h in E_basis]
    EE_basis, _ = rref(u1_E + u2_E, r, F) if N_dim > 0 else ([], [])
    EE_dim = len(EE_basis)
    EE_Om_dim = mat_rank([on(Omega, w) for w in EE_basis], len(Omega), F) if (EE_basis and Omega) else 0

    # Good direction lambda = (1, T_dir)
    r_e1 = mat_rank(u1_E, r, F) if N_dim > 0 else 0
    r_e2 = mat_rank(u2_E, r, F) if N_dim > 0 else 0
    u1_H_Y = [on(Y, u_dir(h, a1, c1)) for h in H_basis] if (n > 0 and Y) else []
    u2_H_Y = [on(Y, u_dir(h, a2, c2)) for h in H_basis] if (n > 0 and Y) else []
    nu_h1 = mat_rank(u1_H_Y, len(Y), F) if u1_H_Y else 0
    nu_h2 = mat_rank(u2_H_Y, len(Y), F) if u2_H_Y else 0

    good_dir = None
    for _ in range(100):
        T_dir = F.rand_nz(rng)
        c_l = vadd(c1, vscale(T_dir, c2, F), F)
        if any(F.is_zero(c_l[idx]) for idx in Omega):
            continue
        ell = vadd(a1, vscale(T_dir, a2, F), F)
        ul_E = [vadd(u1_E[j], vscale(T_dir, u2_E[j], F), F) for j in range(N_dim)]
        r_el = mat_rank(ul_E, r, F) if N_dim > 0 else 0
        if r_el < r_e1 or r_el < r_e2:
            continue
        ul_H_Y = [on(Y, u_dir(h, ell, c_l)) for h in H_basis] if (n > 0 and Y) else []
        nu_hl = mat_rank(ul_H_Y, len(Y), F) if ul_H_Y else 0
        if nu_hl < nu_h1 or nu_hl < nu_h2:
            continue
        good_dir = (T_dir, ell, c_l, r_el)
        break
    assert good_dir is not None, "No good direction found"
    T_dir, ell, c_l, R_dir = good_dir

    # H_lambda, eps, nu, sigma
    dom_m = [[F.mul(ell[t], qzcol[j][t]) for j in range(m)]
             + [F.neg(qzcol[j][t]) for j in range(m)] for t in range(r)]
    dom_ns = nullspace(dom_m, 2 * m, F)
    H_lam = [combine_rows(vec[:m], qzcol, r, F) for vec in dom_ns]
    u_lam = [u_dir(h, ell, c_l) for h in H_lam]
    w_lam = [w_dir(h, ell, c_l) for h in H_lam]
    eps = mat_rank(u_lam, r, F) if H_lam else 0
    nu = mat_rank([on(Y, uv) for uv in u_lam], len(Y), F) if (H_lam and Y) else 0
    if H_lam:
        ul_mat = [[u_lam[j][t] for j in range(len(H_lam))] for t in range(r)]
        ker_ul = nullspace(ul_mat, len(H_lam), F)
        w_ker = [combine_rows(kv, w_lam, r, F) for kv in ker_ul]
        sig = mat_rank(w_ker, r, F) if w_ker else 0
    else:
        sig = 0

    # -------------------------------------------------------------------------
    # K_2(E), Triangular Witness W_T, Symmetric Old Witness W_alt, and D_*
    # -------------------------------------------------------------------------
    a1sq = vmul(a1, a1, F)
    a1a2 = vmul(a1, a2, F)
    a2sq = vmul(a2, a2, F)
    weights = [a[0], a1, a2, a1sq, a1a2, a2sq]
    hp2_gens = [vmul(wt, h, F) for wt in weights for h in H_basis]
    dim_HP2 = mat_rank(hp2_gens, r, F) if H_basis else 0

    if N_dim > 0:
        quad_cols = [vmul(weights[bi], E_basis[kk], F) for bi in range(6) for kk in range(N_dim)]
        k2_mat = [[quad_cols[col][t] for col in range(6 * N_dim)] for t in range(r)]
        k2_basis = nullspace(k2_mat, 6 * N_dim, F)
    else:
        k2_basis = []
    dim_K2 = len(k2_basis)

    def six_components(xvec):
        return [combine_rows(xvec[i * N_dim:(i + 1) * N_dim], E_basis, r, F) if N_dim else zero_r
                for i in range(6)]

    def u_on_j(j):
        p0, p1, p2 = pi(j[0]), pi(j[1]), pi(j[2])
        res = []
        for idx in range(r):
            lhs = F.add(p0[idx], F.add(F.mul(a1[idx], p1[idx]), F.mul(a2[idx], p2[idx])))
            rhs = F.add(F.mul(b0[idx], j[0][idx]),
                        F.add(F.mul(b1[idx], j[1][idx]), F.mul(b2[idx], j[2][idx])))
            res.append(F.sub(lhs, rhs))
        return res

    def theta_j(j):
        return [F.add(F.mul(b0[idx], j[0][idx]),
                      F.add(F.mul(b1[idx], j[1][idx]), F.mul(b2[idx], j[2][idx])))
                for idx in range(r)]

    def rows_times_a(Tmat):
        return [vadd(Tmat[i][0], vadd(vmul(a1, Tmat[i][1], F), vmul(a2, Tmat[i][2], F), F), F)
                for i in range(3)]

    def row_error(row):
        return vadd(u_dir(row[1], a1, c1), u_dir(row[2], a2, c2), F)

    def tri_mat(X):
        return [[X[0], X[1], X[2]], [zero_r, X[3], X[4]], [zero_r, zero_r, X[5]]]

    def sym_old_mat(X):
        two = F.zero if F.char2 else F.elem(2)
        return [[vscale(two, X[0], F), X[1], X[2]],
                [X[1], vscale(two, X[3], F), X[4]],
                [X[2], X[4], vscale(two, X[5], F)]]

    def eval_witness(Tmat):
        j = rows_times_a(Tmat)
        errs = [row_error(Tmat[i]) for i in range(3)]
        return on(Omega, errs[0]) + on(Omega, errs[1]) + on(Omega, errs[2]) + on(Y, u_on_j(j))

    k2_vecs = [six_components(xv) for xv in k2_basis]

    # Verify coupling (5) on all K_2(E) basis vectors
    coupling_fail = 0
    for X in k2_vecs:
        Tmat = tri_mat(X)
        j = rows_times_a(Tmat)
        TT = [[vadd(Tmat[i][kk], Tmat[kk][i], F) for kk in range(3)] for i in range(3)]
        j_a = rows_times_a(TT)
        errs = [row_error(Tmat[i]) for i in range(3)]
        lhs = vadd(errs[0], vadd(vmul(a1, errs[1], F), vmul(a2, errs[2], F), F), F)
        rhs = vadd(u_on_j(j), theta_j(j_a), F)
        if on(Omega, lhs) != on(Omega, rhs):
            coupling_fail += 1

    # Compute ker(W_T|_{K_2(E)}) and ker(W_alt|_{K_2(E)})
    if dim_K2 > 0:
        wt_vals = [eval_witness(tri_mat(X)) for X in k2_vecs]
        wt_width = len(wt_vals[0])
        if wt_width > 0:
            wt_mat = [[wt_vals[col][row_i] for col in range(dim_K2)] for row_i in range(wt_width)]
            ker_wt_coords = nullspace(wt_mat, dim_K2, F)
        else:
            ker_wt_coords = [[F.one if i == j else F.zero for j in range(dim_K2)] for i in range(dim_K2)]
        ker_wt = [combine_rows(kc, k2_basis, 6 * N_dim, F) for kc in ker_wt_coords]
        delta_T = len(ker_wt)

        # Koszul part (y = x_{12}) and full mixed part (x_{01}, x_{02}, x_{12}) inside ker(W_T)
        delta_T_koszul = mat_rank([xv[4 * N_dim:5 * N_dim] for xv in ker_wt], N_dim, F) if ker_wt else 0
        ker_wt_mixed = mat_rank([xv[1 * N_dim:3 * N_dim] + xv[4 * N_dim:5 * N_dim] for xv in ker_wt],
                                3 * N_dim, F) if ker_wt else 0

        # Also check Koszul part in ker(G|_{K_2(E)}) BEFORE applying f_0 = 0 (for comparison with claudecode-606)
        g_vals = []
        for X in k2_vecs:
            Tmat = tri_mat(X)
            TT = [[vadd(Tmat[i][kk], Tmat[kk][i], F) for kk in range(3)] for i in range(3)]
            ja = rows_times_a(TT)
            g_vals.append(ja[0] + ja[1] + ja[2])
        g_mat = [[g_vals[col][row_i] for col in range(dim_K2)] for row_i in range(3 * r)]
        ker_g_coords = nullspace(g_mat, dim_K2, F)
        ker_g = [combine_rows(kc, k2_basis, 6 * N_dim, F) for kc in ker_g_coords]
        koszul_in_kerG = mat_rank([xv[4 * N_dim:5 * N_dim] for xv in ker_g], N_dim, F) if ker_g else 0

        # Old symmetric witness
        wold_vals = [eval_witness(sym_old_mat(X)) for X in k2_vecs]
        null_W_alt = dim_K2 - (mat_rank(wold_vals, len(wold_vals[0]), F) if wold_vals[0] else 0)
    else:
        ker_wt = []
        delta_T = delta_T_koszul = ker_wt_mixed = koszul_in_kerG = null_W_alt = 0

    # Direct computation of D_* from (8)
    if N_dim > 0:
        cond = []
        for col in range(3 * N_dim):
            blk, kk = divmod(col, N_dim)
            hs = [zero_r, zero_r, zero_r]
            hs[blk] = E_basis[kk]
            rel = vadd(hs[0], vadd(vmul(a1sq, hs[1], F), vmul(a2sq, hs[2], F), F), F)
            u1h = on(Omega, u_dir(hs[1], a1, c1))
            u2h = on(Omega, u_dir(hs[2], a2, c2))
            uj = u_on_j([hs[0], vmul(a1, hs[1], F), vmul(a2, hs[2], F)])
            cond.append(rel + u1h + u2h + uj)
        cond_len = len(cond[0])
        dstar = nullspace([[cond[col][row_i] for col in range(3 * N_dim)] for row_i in range(cond_len)],
                          3 * N_dim, F)
        delta_T_diag = len(dstar)
        # Also bare diagonal kernel ker D
        dim_ker_D = len(nullspace([[cond[col][row_i] for col in range(3 * N_dim)] for row_i in range(r)],
                                  3 * N_dim, F))
    else:
        dstar = []
        delta_T_diag = dim_ker_D = 0

    # -------------------------------------------------------------------------
    # Diagonal-part fine diagnostics: Triple ranks & B-part (not falling in E)
    # -------------------------------------------------------------------------
    diag_triples = []
    for dv in dstar:
        e0 = combine_rows(dv[0:N_dim], E_basis, r, F)
        e1 = combine_rows(dv[N_dim:2 * N_dim], E_basis, r, F)
        e2 = combine_rows(dv[2 * N_dim:3 * N_dim], E_basis, r, F)
        diag_triples.append((e0, e1, e2))

    # 1. Triple ranks in E^3 (as in V-Q1): dim span{e0, e1, e2} in {1, 2, 3}
    rk_counts = {1: 0, 2: 0, 3: 0}
    for (e0, e1, e2) in diag_triples:
        rk_t = mat_rank([e0, e1, e2], r, F)
        rk_counts[rk_t] = rk_counts.get(rk_t, 0) + 1

    # Check exact existence of rank-2 triples via coordinate-zero subspaces (e0=0, e1=0, e2=0)
    if delta_T_diag > 0:
        d_e0_zero = len(nullspace([[dstar[col][k_] for col in range(delta_T_diag)] for k_ in range(0, N_dim)],
                                  delta_T_diag, F))
        d_e1_zero = len(nullspace([[dstar[col][k_] for col in range(delta_T_diag)] for k_ in range(N_dim, 2 * N_dim)],
                                  delta_T_diag, F))
        d_e2_zero = len(nullspace([[dstar[col][k_] for col in range(delta_T_diag)] for k_ in range(2 * N_dim, 3 * N_dim)],
                                  delta_T_diag, F))
    else:
        d_e0_zero = d_e1_zero = d_e2_zero = 0

    # Check K35a on E (forbids rank-1 triples over F): for each basis vector e in E,
    # check if {e, a1*e, a2*e, a1^2*e, a1*a2*e, a2^2*e} has rank 6.
    # Also check exact existence of rank-1 triples in D_* when delta_T_diag > 0:
    # A nonzero (l0*e, l1*e, l2*e) in D_* has rank 1; on a 1D space D_* its unique element has rank rk_counts.
    # For general D_*, check K35a on all basis vectors of E (and random combinations).
    k35a_ok = True
    if N_dim > 0:
        for ev in E_basis:
            if mat_rank([vmul(wt, ev, F) for wt in weights], r, F) < 6:
                k35a_ok = False
                break
        if k35a_ok and N_dim >= 2:
            rng_k = random.Random(seed + 77)
            for _ in range(10):
                ev = combine_rows([F.rand(rng_k) for _ in range(N_dim)], E_basis, r, F)
                if any(not F.is_zero(x) for x in ev):
                    if mat_rank([vmul(wt, ev, F) for wt in weights], r, F) < 6:
                        k35a_ok = False
                        break

    # 2. B-part of D_*: triples landing in psi(H) (not in E = ker psi)
    #   D_*^{(H)} = {(e0,e1,e2) in D_* : a1*e1 in H and a2*e2 in H}
    #   D_*^{(W)} = {(e0,e1,e2) in D_* : e1 in W and e2 in W} <= D_*^{(H)}
    #   D_*^{(psi)} = {(e0,e1,e2) in D_* : (c1*e1 + c2*e2)|_Om in psi(H)} >= D_*^{(H)}
    if delta_T_diag > 0:
        H_proj = QuotientProj(H_basis, r, F)
        W_proj = QuotientProj(W_basis, r, F)
        psiH_proj = QuotientProj(psi_cols, len(Omega), F) if Omega else QuotientProj([], 0, F)

        h_cond = [H_proj(vmul(a1, e1, F)) + H_proj(vmul(a2, e2, F)) for (_, e1, e2) in diag_triples]
        dstar_H_coords = nullspace([[h_cond[col][i] for col in range(delta_T_diag)] for i in range(2 * r)],
                                   delta_T_diag, F)
        delta_B_H = len(dstar_H_coords)

        w_cond = [W_proj(e1) + W_proj(e2) for (_, e1, e2) in diag_triples]
        dstar_W_coords = nullspace([[w_cond[col][i] for col in range(delta_T_diag)] for i in range(2 * r)],
                                   delta_T_diag, F)
        delta_B_W = len(dstar_W_coords)

        if Omega:
            psi_cond = [psiH_proj(on(Omega, vadd(vmul(c1, e1, F), vmul(c2, e2, F), F)))
                        for (_, e1, e2) in diag_triples]
            dstar_psi_coords = nullspace([[psi_cond[col][i] for col in range(delta_T_diag)]
                                          for i in range(len(Omega))], delta_T_diag, F)
            delta_B_psi = len(dstar_psi_coords)
        else:
            delta_B_psi = 0

        # Explicit check: on D_*^{(H)}, psi(a1*e1 + a2*e2) == (c1*e1 + c2*e2)|_Om and is injective (0 falls in E)!
        psi_img_H = []
        psi_in_E_fail = 0
        for hc in dstar_H_coords:
            dv = combine_rows(hc, dstar, 3 * N_dim, F)
            e1 = combine_rows(dv[N_dim:2 * N_dim], E_basis, r, F)
            e2 = combine_rows(dv[2 * N_dim:3 * N_dim], E_basis, r, F)
            lift_sum = vadd(vmul(a1, e1, F), vmul(a2, e2, F), F)
            psi_val = psi(lift_sum)
            c_val = on(Omega, vadd(vmul(c1, e1, F), vmul(c2, e2, F), F))
            if F.char2 and psi_val != c_val:
                psi_in_E_fail += 1
            psi_img_H.append(psi_val)
        psi_img_H_rk = mat_rank(psi_img_H, len(Omega), F) if (psi_img_H and Omega) else 0
        assert psi_in_E_fail == 0, "Identity psi(a1 e1 + a2 e2) = c1 e1 + c2 e2 failed on D_*^{(H)}"
        assert psi_img_H_rk == delta_B_H, "Injectivity of psi on D_*^{(H)} failed!"
    else:
        delta_B_H = delta_B_W = delta_B_psi = psi_img_H_rk = 0

    # -------------------------------------------------------------------------
    # Inequality & Consistency Checks
    # -------------------------------------------------------------------------
    ok_DIM1 = (x == v + g + 2 * d + 2 * e + h_star)
    ok_DIM2 = (5 * s == 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h_star)
    ok_DIM3 = (5 * n == 3 * m - 3 * x + 5 * (g + d + e))
    ok_Q19 = (B_dim + R_dir + nu <= 2 * g + 4 * d)
    ok_coupling = (coupling_fail == 0)
    ok_K2_bound = (dim_K2 <= q_Y + 3 * EE_Om_dim + delta_T)
    ok_char2_split = (not F.char2) or (delta_T == delta_T_diag and delta_T_koszul == 0 and ker_wt_mixed == 0)
    ok_odd_zero = F.char2 or (delta_T == 0 and null_W_alt == 0)

    known_cap = min(h_star + v + B_dim, 2 * v + B_dim, 2 * N_dim, 2 * (N_dim - t_dim) + B_dim)
    ok_known = (delta_T <= known_cap)
    ok_B_bounds = (delta_B_W <= delta_B_H <= delta_B_psi <= B_dim
                   and delta_T_diag - delta_B_H <= h_star + v
                   and delta_T_diag - delta_B_W <= 2 * (N_dim - t_dim))

    ok_2v = (delta_T <= 2 * v)
    ok_hv = (delta_T <= h_star + v)
    ok_N = (delta_T <= N_dim)
    ok_d = (delta_T <= d)
    ok_2vh = (delta_T <= 2 * v + h_star)

    return {
        "field": F.name, "char": F.char, "seed": seed, "FE_poly": fe_poly,
        "m": m, "r": r, "x": x, "Om": len(Omega), "Y": len(Y),
        "n": n, "s": s, "v": v, "B": B_dim, "N": N_dim, "t": t_dim, "t_E": t_E_dim,
        "h*": h_star, "g": g, "d": d, "d_Om": d_Om, "d_Y": d_Y, "e": e,
        "nu": nu, "eps": eps, "sig": sig, "R": R_dir, "EE": EE_dim, "EE_Om": EE_Om_dim,
        "q_Y": q_Y, "dim_HP2": dim_HP2, "dim_K2": dim_K2,
        "delta_T": delta_T, "delta_T_koszul": delta_T_koszul, "delta_T_diag": delta_T_diag,
        "ker_W_T_mixed": ker_wt_mixed, "koszul_in_kerG": koszul_in_kerG,
        "null_W_alt": null_W_alt, "dim_ker_D": dim_ker_D,
        "diag_rk1": rk_counts[1], "diag_rk2": rk_counts[2], "diag_rk3": rk_counts[3],
        "diag_e0_zero": d_e0_zero, "diag_e1_zero": d_e1_zero, "diag_e2_zero": d_e2_zero,
        "k35a_ok": k35a_ok,
        "delta_B_W": delta_B_W, "delta_B_H": delta_B_H, "delta_B_psi": delta_B_psi,
        "psi_img_H_rk": psi_img_H_rk,
        "delta_hv_quot": delta_T_diag - delta_B_H,
        "delta_2v_quot": delta_T_diag - delta_B_W,
        "known_cap": known_cap,
        "ok_2v": ok_2v, "ok_hv": ok_hv, "ok_N": ok_N, "ok_d": ok_d, "ok_2vh": ok_2vh,
        "ok_known": ok_known, "ok_B_bounds": ok_B_bounds,
        "ok_DIM": ok_DIM1 and ok_DIM2 and ok_DIM3, "ok_Q19": ok_Q19,
        "ok_coupling": ok_coupling, "ok_K2_bound": ok_K2_bound,
        "ok_char2_split": ok_char2_split, "ok_odd_zero": ok_odd_zero,
    }


def format_diag_line(label, res):
    """Compact one-line summary covering all Ziel 1-4 quantities."""
    flags = (
        f"[2v={int(res['ok_2v'])},hv={int(res['ok_hv'])},N={int(res['ok_N'])},"
        f"d={int(res['ok_d'])},2vh={int(res['ok_2vh'])}]"
    )
    ctrl_ok = (res["ok_DIM"] and res["ok_Q19"] and res["ok_coupling"] and res["ok_K2_bound"]
               and res["ok_known"] and res["ok_B_bounds"] and res["ok_char2_split"] and res["ok_odd_zero"])
    return (
        f"{label:28s} | {res['field']:8s} | m={res['m']:3d} r={res['r']:4d} "
        f"| n={res['n']:3d} s={res['s']:3d} v={res['v']:3d} B={res['B']:3d} N={res['N']:3d} "
        f"t={res['t']:2d}(tE={res['t_E']:2d}) h*={res['h*']:2d} d={res['d']:3d} nu={res['nu']:2d} "
        f"| K2={res['dim_K2']:3d} dT={res['delta_T']:3d}(K={res['delta_T_koszul']},D={res['delta_T_diag']:3d}) "
        f"rk({res['diag_rk1']},{res['diag_rk2']},{res['diag_rk3']}) "
        f"dB(W={res['delta_B_W']:2d},H={res['delta_B_H']:2d},psi={res['delta_B_psi']:2d}) "
        f"| {flags} ctrl={int(ctrl_ok)}"
    )


if __name__ == "__main__":
    import importlib
    import os
    import sys

    REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    sys.path.insert(0, os.path.join(REPO, "erkundung/steigung-150-31/quadratisch"))
    core = importlib.import_module("antigravity-empirie-core")

    F212 = FastGF2Ext(12, 0x1053)
    F216 = FastGF2Ext(16, 0x1002D)
    Fp = FastPrimeField(10007)
    for F in (F212, F216, Fp):
        alg = core.build_hk_323(F)
        res = analyze_diagonalkern(*alg, F, seed=7)
        print(format_diag_line("HK(3,2,3) self-test", res))
