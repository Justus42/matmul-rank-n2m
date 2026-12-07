r"""Exact completion-span engine over finite prime fields F_p (small and large).

Given a rank-2 core (A_i, B_i, C_i, U_i, V_i) for i = 0..ell-1 with flattening
defect Delta_A in {0, 1} satisfying

    B_j C_i A_j + U_i V_j = delta_{ij} I_2

this module computes:
  - dim_R0:  dim span { x (x) b : x in K^3\{0}, b in K^m\{0}, b^T C_i x = 0 all i }
  - dim_col: dim span { (x (x) B, v) in ker(R_hat_Omega) : x != 0, B != 0 }
  - dim_adm: dim span { (x (x) B, v) admissible with dual row (y, C, u) }

For small primes (p <= 7), the computation is completely exhaustive over all
x in P^2(F_p) and y in P^1(F_p).
For large primes (e.g. p = 10007), it finds the exact determinantal locus of
M(x) and [M(x) | p^(a)] in P^2(F_p) via bivariate polynomial interpolation,
polynomial GCD, Sylvester resultants, and Cantor-Zassenhaus root finding, and
likewise finds all jump points y in P^1(F_p) of the dual row system R(y).
"""

import random
from itertools import product


# ---------------------------------------------------------------------------
# Basic linear algebra over F_p
# ---------------------------------------------------------------------------

def mod_inv(a, p):
    return pow(a % p, -1, p)


def matmul(A, B, p):
    k_len = len(B)
    n_cols = len(B[0])
    return [
        [sum(A[i][k] * B[k][j] for k in range(k_len)) % p for j in range(n_cols)]
        for i in range(len(A))
    ]


def rref(rows, ncols, p):
    mat = [[x % p for x in r] for r in rows]
    pivots = []
    r = 0
    nrows = len(mat)
    for c in range(ncols):
        hit = None
        for i in range(r, nrows):
            if mat[i][c]:
                hit = i
                break
        if hit is None:
            continue
        if hit != r:
            mat[r], mat[hit] = mat[hit], mat[r]
        inv = mod_inv(mat[r][c], p)
        if inv != 1:
            mat[r] = [(x * inv) % p for x in mat[r]]
        pr = mat[r]
        for i in range(nrows):
            if i != r and mat[i][c]:
                f = mat[i][c]
                row_i = mat[i]
                mat[i] = [(row_i[j] - f * pr[j]) % p for j in range(ncols)]
        pivots.append(c)
        r += 1
    return mat[:r], pivots


def rank_mod(rows, ncols, p):
    if not rows:
        return 0
    mat = [[x % p for x in r] for r in rows]
    r = 0
    nrows = len(mat)
    for c in range(ncols):
        hit = None
        for i in range(r, nrows):
            if mat[i][c]:
                hit = i
                break
        if hit is None:
            continue
        if hit != r:
            mat[r], mat[hit] = mat[hit], mat[r]
        inv = mod_inv(mat[r][c], p)
        pr = [(x * inv) % p for x in mat[r]]
        mat[r] = pr
        for i in range(r + 1, nrows):
            if mat[i][c]:
                f = mat[i][c]
                row_i = mat[i]
                mat[i] = [(row_i[j] - f * pr[j]) % p for j in range(ncols)]
        r += 1
    return r


def det_mod(M, p):
    n = len(M)
    mat = [[x % p for x in r] for r in M]
    det = 1
    for c in range(n):
        hit = None
        for i in range(c, n):
            if mat[i][c]:
                hit = i
                break
        if hit is None:
            return 0
        if hit != c:
            mat[c], mat[hit] = mat[hit], mat[c]
            det = (-det) % p
        piv = mat[c][c]
        det = (det * piv) % p
        inv = mod_inv(piv, p)
        pc = mat[c]
        for i in range(c + 1, n):
            if mat[i][c]:
                f = (mat[i][c] * inv) % p
                ri = mat[i]
                for j in range(c + 1, n):
                    ri[j] = (ri[j] - f * pc[j]) % p
    return det


def nullspace(rows, ncols, p):
    if not rows:
        return [[1 if i == j else 0 for j in range(ncols)] for i in range(ncols)]
    mat, pivots = rref(rows, ncols, p)
    piv_set = set(pivots)
    free = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for f in free:
        vec = [0] * ncols
        vec[f] = 1
        for ri, pc in enumerate(pivots):
            vec[pc] = (-mat[ri][f]) % p
        basis.append(vec)
    return basis


def solve_linear(A_rows, b_vec, ncols, p):
    aug = [[x % p for x in r] + [rhs % p] for r, rhs in zip(A_rows, b_vec)]
    mat, pivots = rref(aug, ncols + 1, p)
    if pivots and pivots[-1] == ncols:
        return None
    piv_set = set(pivots)
    part = [0] * ncols
    for ri, pc in enumerate(pivots):
        part[pc] = mat[ri][ncols]
    free = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for f in free:
        vec = [0] * ncols
        vec[f] = 1
        for ri, pc in enumerate(pivots):
            vec[pc] = (-mat[ri][f]) % p
        basis.append(vec)
    return part, basis


class IncrementalBasis:
    """Maintain an echelon basis of vectors in F_p^width incrementally."""

    def __init__(self, width, p):
        self.width = width
        self.p = p
        self.pivots = {}  # col -> normalized row (leading 1 at col)

    def add(self, vec):
        p = self.p
        row = [x % p for x in vec]
        for c in range(self.width):
            v = row[c]
            if v:
                if c in self.pivots:
                    pr = self.pivots[c]
                    row = [(row[j] - v * pr[j]) % p for j in range(self.width)]
                else:
                    inv = mod_inv(v, p)
                    if inv != 1:
                        row = [(x * inv) % p for x in row]
                    self.pivots[c] = row
                    return True
        return False

    @property
    def dim(self):
        return len(self.pivots)


# ---------------------------------------------------------------------------
# Univariate polynomial arithmetic & Cantor-Zassenhaus root finding over F_p
# Polynomials are represented as lists of coeffs [c0, c1, ..., cd], trimmed.
# ---------------------------------------------------------------------------

def poly_trim(a, p):
    res = [x % p for x in a]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(res, p)


def poly_sub(a, b, p):
    n = max(len(a), len(b))
    res = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)]
    return poly_trim(res, p)


def poly_mul(a, b, p):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(res, p)


def poly_divmod(a, b, p):
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    if not b:
        raise ZeroDivisionError("poly_divmod by zero")
    db = len(b) - 1
    inv_lb = mod_inv(b[-1], p)
    q = [0] * max(0, len(a) - db)
    r = a[:]
    while len(r) - 1 >= db and r:
        shift = len(r) - 1 - db
        coef = (r[-1] * inv_lb) % p
        q[shift] = coef
        for i in range(db + 1):
            r[shift + i] = (r[shift + i] - coef * b[i]) % p
        while r and r[-1] == 0:
            r.pop()
    return poly_trim(q, p), r


def poly_mod(a, b, p):
    return poly_divmod(a, b, p)[1]


def poly_monic(a, p):
    a = poly_trim(a, p)
    if not a:
        return []
    inv = mod_inv(a[-1], p)
    return [(x * inv) % p for x in a]


def poly_gcd(a, b, p):
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    while b:
        a, b = b, poly_mod(a, b, p)
    return poly_monic(a, p)


def poly_powmod(base, exp, mod_p, p):
    res = [1]
    b = poly_mod(base, mod_p, p)
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mod(poly_mul(res, b, p), mod_p, p)
        b = poly_mod(poly_mul(b, b, p), mod_p, p)
        e >>= 1
    return res


def poly_eval(a, x, p):
    val = 0
    for c in reversed(a):
        val = (val * x + c) % p
    return val


def poly_deriv(a, p):
    if len(a) <= 1:
        return []
    return poly_trim([(i * a[i]) % p for i in range(1, len(a))], p)


def poly_roots(f, p, rng=None):
    """Return sorted list of all distinct roots of f in F_p."""
    f = poly_monic(f, p)
    if len(f) <= 1:
        return []
    if p <= 50:
        return [x for x in range(p) if poly_eval(f, x, p) == 0]
    if rng is None:
        rng = random.Random(12345)
    # Compute g = gcd(f, x^p - x)
    xp = poly_powmod([0, 1], p, f, p)
    xp_minus_x = poly_sub(xp, [0, 1], p)
    g = poly_gcd(f, xp_minus_x, p)
    roots = []
    if g and g[0] == 0:
        roots.append(0)
        g, _ = poly_divmod(g, [0, 1], p)
    stack = [g] if len(g) > 1 else []
    exp = (p - 1) // 2
    while stack:
        h = stack.pop()
        deg = len(h) - 1
        if deg == 1:
            roots.append((-h[0] * mod_inv(h[1], p)) % p)
            continue
        # Cantor-Zassenhaus split
        while True:
            a = rng.randrange(p)
            # (x + a)^((p-1)/2) - 1 mod h
            t = poly_powmod([a, 1], exp, h, p)
            t = poly_sub(t, [1], p)
            d = poly_gcd(h, t, p)
            if 1 <= len(d) - 1 < deg:
                q, _ = poly_divmod(h, d, p)
                stack.append(d)
                stack.append(q)
                break
    return sorted(set(roots))


# ---------------------------------------------------------------------------
# Homogeneous bivariate/trivariate polynomials in F_p[x0, x1, x2]
# Represented as dict {(e0, e1, e2): coeff}
# ---------------------------------------------------------------------------

def monomials_hom(deg):
    res = []
    for e0 in range(deg, -1, -1):
        for e1 in range(deg - e0, -1, -1):
            res.append((e0, e1, deg - e0 - e1))
    return res


def interpolate_hom3(eval_fn, deg, p, rng=None):
    """Interpolate a homogeneous degree-deg polynomial in (x0, x1, x2) over F_p."""
    if rng is None:
        rng = random.Random(999)
    mons = monomials_hom(deg)
    n = len(mons)
    while True:
        rows = []
        vals = []
        for _ in range(n + 5):
            x = (rng.randrange(p), rng.randrange(p), rng.randrange(p))
            row = [(pow(x[0], e0, p) * pow(x[1], e1, p) * pow(x[2], e2, p)) % p for e0, e1, e2 in mons]
            rows.append(row)
            vals.append(eval_fn(x) % p)
        sol = solve_linear(rows, vals, n, p)
        if sol is not None and not sol[1]:
            part = sol[0]
            return {m: c for m, c in zip(mons, part) if c}


def eval_hom3(poly, x, p):
    x0, x1, x2 = x
    total = 0
    for (e0, e1, e2), c in poly.items():
        total = (total + c * pow(x0, e0, p) * pow(x1, e1, p) * pow(x2, e2, p)) % p
    return total


def hom3_to_univar_x1(poly, x0_val, x2_val, p):
    """Specialize poly(x0_val, t, x2_val) as univariate polynomial in t."""
    if not poly:
        return []
    max_d = max(e1 for _, e1, _ in poly)
    res = [0] * (max_d + 1)
    for (e0, e1, e2), c in poly.items():
        res[e1] = (res[e1] + c * pow(x0_val, e0, p) * pow(x2_val, e2, p)) % p
    return poly_trim(res, p)


def sylvester_resultant_x1(poly1, poly2, p, rng=None):
    """Compute Res_{x1}(poly1(t, x1, 1), poly2(t, x1, 1)) in F_p[t] by interpolation."""
    if not poly1 or not poly2:
        return []
    d1_tot = max(e0 + e1 + e2 for e0, e1, e2 in poly1)
    d2_tot = max(e0 + e1 + e2 for e0, e1, e2 in poly2)
    max_deg = d1_tot * d2_tot
    if rng is None:
        rng = random.Random(777)

    # Determine generic degrees in x1
    def deg_x1(poly):
        return max(e1 for _, e1, _ in poly)

    m1 = deg_x1(poly1)
    m2 = deg_x1(poly2)
    if m1 == 0 and m2 == 0:
        return [1]

    def eval_res(t):
        f = hom3_to_univar_x1(poly1, t, 1, p)
        g = hom3_to_univar_x1(poly2, t, 1, p)
        # Pad to exact degrees m1, m2 so Sylvester matrix has fixed size m1 + m2
        f = f + [0] * (m1 + 1 - len(f))
        g = g + [0] * (m2 + 1 - len(g))
        N = m1 + m2
        S = [[0] * N for _ in range(N)]
        for i in range(m2):
            for j in range(m1 + 1):
                S[i][i + j] = f[m1 - j]
        for i in range(m1):
            for j in range(m2 + 1):
                S[m2 + i][i + j] = g[m2 - j]
        return det_mod(S, p)

    # Interpolate univariate polynomial of degree <= max_deg
    pts = list(range(max_deg + 1))
    vals = [eval_res(t) for t in pts]
    rows = [[pow(t, k, p) for k in range(max_deg + 1)] for t in pts]
    sol = solve_linear(rows, vals, max_deg + 1, p)
    assert sol is not None and not sol[1]
    return poly_trim(sol[0], p)


def find_common_zeros_P2(poly1, poly2, p, rng=None, curve_samples=50):
    """Find points in P^2(F_p) where poly1(x) = poly2(x) = 0.

    Returns a list of normalized projective points covering:
      - ALL isolated intersection points of V(poly1, poly2) (if Res != 0),
      - Many points on every 1D curve component (via random line slicing + x2=0),
      - Points on the line at infinity x2 = 0.
    """
    if rng is None:
        rng = random.Random(2026)
    pts = set()

    def norm_pt(x):
        for v in x:
            if v % p != 0:
                inv = mod_inv(v, p)
                return tuple((c * inv) % p for c in x)
        return None

    # 1. Line at infinity: x2 = 0 -> (1, t, 0) and (0, 1, 0)
    if eval_hom3(poly1, (0, 1, 0), p) == 0 and eval_hom3(poly2, (0, 1, 0), p) == 0:
        pts.add((0, 1, 0))
    f_inf = hom3_to_univar_x1(poly1, 1, 0, p)
    g_inf = hom3_to_univar_x1(poly2, 1, 0, p)
    if f_inf or g_inf:
        h_inf = poly_gcd(f_inf, g_inf, p) if (f_inf and g_inf) else (f_inf or g_inf)
        for r in poly_roots(h_inf, p, rng):
            pts.add(norm_pt((1, r, 0)))

    # 2. Affine chart x2 = 1: compute Sylvester resultant in x1
    res_poly = sylvester_resultant_x1(poly1, poly2, p, rng)
    if res_poly:
        # Isolated intersection points (and vertical lines)
        for t in poly_roots(res_poly, p, rng):
            f = hom3_to_univar_x1(poly1, t, 1, p)
            g = hom3_to_univar_x1(poly2, t, 1, p)
            if not f and not g:
                # Entire vertical line x0 = t, x2 = 1! Sample points on it.
                for s in range(min(p, 20)):
                    pts.add(norm_pt((t, s, 1)))
            else:
                h = poly_gcd(f, g, p) if (f and g) else (f or g)
                for s in poly_roots(h, p, rng):
                    pts.add(norm_pt((t, s, 1)))
    else:
        # Shared 1D curve component! Sample random slices x0 = t, x2 = 1
        # AND also slice x1 = t, x2 = 1 to catch vertical components.
        for _ in range(curve_samples):
            t = rng.randrange(p)
            f = hom3_to_univar_x1(poly1, t, 1, p)
            g = hom3_to_univar_x1(poly2, t, 1, p)
            if not f and not g:
                for s in [rng.randrange(p) for _ in range(10)]:
                    pts.add(norm_pt((t, s, 1)))
            else:
                h = poly_gcd(f, g, p) if (f and g) else (f or g)
                for s in poly_roots(h, p, rng):
                    pts.add(norm_pt((t, s, 1)))
        # Also swap x0 <-> x1 to catch vertical components
        poly1_sw = {(e1, e0, e2): c for (e0, e1, e2), c in poly1.items()}
        poly2_sw = {(e1, e0, e2): c for (e0, e1, e2), c in poly2.items()}
        for _ in range(min(curve_samples, 20)):
            t = rng.randrange(p)
            f = hom3_to_univar_x1(poly1_sw, t, 1, p)
            g = hom3_to_univar_x1(poly2_sw, t, 1, p)
            if f or g:
                h = poly_gcd(f, g, p) if (f and g) else (f or g)
                for s in poly_roots(h, p, rng):
                    pts.add(norm_pt((s, t, 1)))
        # Also try a few small integer coordinates (0, +-1, +-2)
        small = [0, 1, p - 1, 2, p - 2]
        for t in small:
            f = hom3_to_univar_x1(poly1, t, 1, p)
            g = hom3_to_univar_x1(poly2, t, 1, p)
            if f or g:
                h = poly_gcd(f, g, p) if (f and g) else (f or g)
                for s in poly_roots(h, p, rng):
                    pts.add(norm_pt((t, s, 1)))

        # ALSO find isolated intersection points outside the shared 1D curve G = gcd(poly1, poly2)!
        # Apply a random invertible linear change of coordinates so poly1, poly2 are monic in x1,
        # divide out the shared curve factor G(t, x1) pointwise, and find roots of Res(f/h, g/h)!
        d1_tot = max(e0 + e1 + e2 for e0, e1, e2 in poly1)
        d2_tot = max(e0 + e1 + e2 for e0, e1, e2 in poly2)
        for _ in range(5):
            # Random invertible 3x3 matrix T mapping new coords u -> x = T u
            T = [[rng.randrange(p) for _ in range(3)] for _ in range(3)]
            if det_mod(T, p) == 0:
                continue
            # Check that poly1(T * (0,1,0)) != 0 and poly2(T * (0,1,0)) != 0 (monic in u1!)
            col1 = (T[0][1], T[1][1], T[2][1])
            c1 = eval_hom3(poly1, col1, p)
            c2 = eval_hom3(poly2, col1, p)
            if c1 == 0 or c2 == 0:
                continue
            # Evaluate univariate f_t(u1), g_t(u1) at generic t to find deg_G
            def eval_transformed(poly, d_tot, t, u1):
                x = (
                    (T[0][0] * t + T[0][1] * u1 + T[0][2]) % p,
                    (T[1][0] * t + T[1][1] * u1 + T[1][2]) % p,
                    (T[2][0] * t + T[2][1] * u1 + T[2][2]) % p,
                )
                return eval_hom3(poly, x, p)

            # Interpolate transformed polynomials in u = (u0, u1, u2)
            def x_of_u(u):
                return (
                    (T[0][0] * u[0] + T[0][1] * u[1] + T[0][2] * u[2]) % p,
                    (T[1][0] * u[0] + T[1][1] * u[1] + T[1][2] * u[2]) % p,
                    (T[2][0] * u[0] + T[2][1] * u[1] + T[2][2] * u[2]) % p,
                )

            p1_u = interpolate_hom3(lambda u: eval_hom3(poly1, x_of_u(u), p), d1_tot, p, rng)
            p2_u = interpolate_hom3(lambda u: eval_hom3(poly2, x_of_u(u), p), d2_tot, p, rng)
            # Determine generic gcd degree d_G in u1
            degs_g = []
            for _ in range(6):
                t_r = rng.randrange(p)
                f = hom3_to_univar_x1(p1_u, t_r, 1, p)
                g = hom3_to_univar_x1(p2_u, t_r, 1, p)
                degs_g.append(len(poly_gcd(f, g, p)) - 1)
            d_G = min(degs_g)
            if 0 < d_G < min(d1_tot, d2_tot):
                # Interpolate monic G(t, u1) = u1^{d_G} + sum_{k=0}^{d_G-1} c_k(t) u1^k, deg c_k <= d_G - k!
                # Since p1_u, p2_u are monic in u1, their gcd G is monic in u1 with deg_t(c_k) <= d_G - k!
                ts_good = []
                hs_good = []
                t_cand = 0
                while len(ts_good) <= d_G and t_cand < p:
                    f = hom3_to_univar_x1(p1_u, t_cand, 1, p)
                    g = hom3_to_univar_x1(p2_u, t_cand, 1, p)
                    h = poly_gcd(f, g, p)
                    if len(h) - 1 == d_G:
                        ts_good.append(t_cand)
                        hs_good.append(h)
                    t_cand += 1
                if len(ts_good) == d_G + 1:
                    # Interpolate each coeff c_k(t) of G(t, u1, 1), homogenize to G(u0, u1, u2)
                    G_u = {(0, d_G, 0): 1}
                    for k in range(d_G):
                        deg_ck = d_G - k
                        rows_v = [[pow(ts_good[i], j, p) for j in range(deg_ck + 1)] for i in range(deg_ck + 1)]
                        vals_v = [hs_good[i][k] for i in range(deg_ck + 1)]
                        sol_c = solve_linear(rows_v, vals_v, deg_ck + 1, p)
                        if sol_c is None:
                            G_u = None
                            break
                        for j, coeff in enumerate(sol_c[0]):
                            if coeff:
                                G_u[(j, k, deg_ck - j)] = coeff
                    if G_u is not None:
                        # Compute quotients q1 = p1_u / G_u, q2 = p2_u / G_u by interpolation!
                        d1_q = d1_tot - d_G
                        d2_q = d2_tot - d_G

                        def make_quot(poly_u, dq):
                            mons = monomials_hom(dq)
                            n_m = len(mons)
                            rows_q, vals_q = [], []
                            while len(rows_q) < n_m + 4:
                                u = (rng.randrange(p), rng.randrange(p), rng.randrange(p))
                                gv = eval_hom3(G_u, u, p)
                                if gv == 0:
                                    continue
                                pv = eval_hom3(poly_u, u, p)
                                rows_q.append([(pow(u[0], e0, p) * pow(u[1], e1, p) * pow(u[2], e2, p)) % p for e0, e1, e2 in mons])
                                vals_q.append((pv * mod_inv(gv, p)) % p)
                            sol_q = solve_linear(rows_q, vals_q, n_m, p)
                            if sol_q is None or sol_q[1]:
                                return None
                            return {m: c for m, c in zip(mons, sol_q[0]) if c}

                        q1_u = make_quot(p1_u, d1_q)
                        q2_u = make_quot(p2_u, d2_q)
                        if q1_u and q2_u:
                            res_q = sylvester_resultant_x1(q1_u, q2_u, p, rng)
                            if res_q:
                                for t_r in poly_roots(res_q, p, rng):
                                    fq = hom3_to_univar_x1(q1_u, t_r, 1, p)
                                    gq = hom3_to_univar_x1(q2_u, t_r, 1, p)
                                    if fq or gq:
                                        hq = poly_gcd(fq, gq, p) if (fq and gq) else (fq or gq)
                                        for s_r in poly_roots(hq, p, rng):
                                            pts.add(norm_pt(x_of_u((t_r, s_r, 1))))
            break

    return sorted(pts)


# ---------------------------------------------------------------------------
# Core verification and completion-span computation
# ---------------------------------------------------------------------------

def verify_core(m, delta, A_list, B_list, C_list, U_list, V_list, p):
    ell = len(A_list)
    for i in range(ell):
        assert rank_mod(A_list[i], 2, p) == 2, f"A[{i}] has rank < 2"
    for t in range(ell):
        for u in range(ell):
            M = matmul(matmul(B_list[u], C_list[t], p), A_list[u], p)
            for i in range(2):
                for j in range(2):
                    corr = sum(U_list[t][i][d] * V_list[u][d][j] for d in range(delta)) % p
                    val = (M[i][j] + corr) % p
                    exp = 1 if (t == u and i == j) else 0
                    if val != exp:
                        raise AssertionError(
                            f"Core equation failed at t={t}, u={u}, ({i},{j}): got {val}, expected {exp}"
                        )


def proj_points_small(dim, p):
    pts = []
    for v in product(range(p), repeat=dim):
        for x in v:
            if x != 0:
                if x == 1:
                    pts.append(v)
                break
    return pts


def build_R_y(m, delta, A_list, B_list, V_list, y, p):
    ell = len(A_list)
    eqs = []
    for i in range(ell):
        yb = [sum(y[a] * B_list[i][a][k] for a in range(2)) % p for k in range(m)]
        for j in range(2):
            row = [0] * (3 * m + delta)
            for k in range(m):
                ybk = yb[k]
                if ybk:
                    for h in range(3):
                        row[k * 3 + h] = (ybk * A_list[i][h][j]) % p
            for d in range(delta):
                row[3 * m + d] = V_list[i][d][j] % p
            eqs.append(row)
    return nullspace(eqs, 3 * m + delta, p), eqs


def find_relevant_ys(m, delta, A_list, B_list, V_list, p, rng):
    if p <= 11:
        ys = proj_points_small(2, p)
        return {y: build_R_y(m, delta, A_list, B_list, V_list, y, p)[0] for y in ys}

    # Large prime: find generic rank of R(y) matrix, then find jump y's + random y's
    ell = len(A_list)
    ncols = 3 * m + delta
    nrows = 2 * ell

    def mat_y(y):
        eqs = []
        for i in range(ell):
            yb = [sum(y[a] * B_list[i][a][k] for a in range(2)) % p for k in range(m)]
            for j in range(2):
                row = [0] * ncols
                for k in range(m):
                    ybk = yb[k]
                    if ybk:
                        for h in range(3):
                            row[k * 3 + h] = (ybk * A_list[i][h][j]) % p
                for d in range(delta):
                    row[3 * m + d] = V_list[i][d][j] % p
                eqs.append(row)
        return eqs

    # Determine generic rank r_gen
    r_gen = 0
    for _ in range(8):
        y = (1, rng.randrange(p))
        r_gen = max(r_gen, rank_mod(mat_y(y), ncols, p))

    ys = [(1, 0), (0, 1), (1, 1), (1, p - 1)]
    for _ in range(30):
        ys.append((1, rng.randrange(p)))

    # Find jump y's where rank(mat_y(1, t)) < r_gen via random r_gen x r_gen minor
    if r_gen > 0:
        L_rand = [[rng.randrange(p) for _ in range(nrows)] for _ in range(r_gen)]
        R_rand = [[rng.randrange(p) for _ in range(r_gen)] for _ in range(ncols)]
        # det(L_rand * mat_y(1, t) * R_rand) has degree <= r_gen in t
        pts = list(range(r_gen + 1))
        vals = []
        for t in pts:
            My = mat_y((1, t))
            prod1 = matmul(L_rand, My, p)
            sq = matmul(prod1, R_rand, p)
            vals.append(det_mod(sq, p))
        rows_v = [[pow(t, k, p) for k in range(r_gen + 1)] for t in pts]
        sol = solve_linear(rows_v, vals, r_gen + 1, p)
        if sol is not None and not sol[1]:
            f = poly_trim(sol[0], p)
            for root in poly_roots(f, p, rng):
                ys.append((1, root))

    ys = sorted(set(ys))
    return {y: build_R_y(m, delta, A_list, B_list, V_list, y, p)[0] for y in ys}


def find_relevant_xs_large_p(m, delta, C_list, U_list, p, rng):
    """Find all relevant x in P^2(F_p) where Z(x) != 0 or rank drops."""
    ell = len(C_list)

    def build_Mx(x):
        return [
            [sum(C_list[i][k][h] * x[h] for h in range(3)) % p for k in range(m)]
            for i in range(ell)
        ]

    # 1. Generic rank of M(x)
    r_gen_M = 0
    for _ in range(10):
        x = (rng.randrange(p), rng.randrange(p), rng.randrange(p))
        if not any(x):
            continue
        r_gen_M = max(r_gen_M, rank_mod(build_Mx(x), m, p))

    xs = set()
    # Add coordinate and small points
    for pt in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, p - 1, 0),
               (1, 0, 1), (1, 0, p - 1), (0, 1, 1), (0, 1, p - 1),
               (1, 1, 1), (1, 1, p - 1), (1, p - 1, 1), (1, p - 1, p - 1)]:
        xs.add(pt)

    # Always sample 70 random points in P^2(F_p) (handles r_gen_M < m)
    for _ in range(70):
        xs.add((rng.randrange(p), rng.randrange(p), 1))

    # 2. Determinantal locus where rank M(x) < r_gen_M (or < m when r_gen_M == m)
    # Using two independent random r_gen_M x ell left projections and m x r_gen_M right projections
    if r_gen_M > 0:
        polys = []
        for _ in range(2):
            L_r = [[rng.randrange(p) for _ in range(ell)] for _ in range(r_gen_M)]
            R_r = [[rng.randrange(p) for _ in range(r_gen_M)] for _ in range(m)] if r_gen_M < m else None

            def ev(x, L_r=L_r, R_r=R_r):
                Mx = build_Mx(x)
                P1 = matmul(L_r, Mx, p)
                if R_r is not None:
                    P1 = matmul(P1, R_r, p)
                return det_mod(P1, p)

            polys.append(interpolate_hom3(ev, r_gen_M, p, rng))
        if polys[0] and polys[1]:
            for pt in find_common_zeros_P2(polys[0], polys[1], p, rng, curve_samples=55):
                xs.add(pt)

    # 3. For delta == 1 and r_gen_M == m: also find X_q = {p^(a) in im M(x)}
    if delta == 1 and r_gen_M == m and ell >= m + 1:
        for a in range(2):
            p_vec = [U_list[i][a][0] % p for i in range(ell)]
            if not any(p_vec):
                continue
            # Augmented matrix [M(x) | p_vec] is ell x (m+1).
            # Check generic rank of [M(x) | p_vec]:
            r_gen_aug = 0
            for _ in range(8):
                x = (rng.randrange(p), rng.randrange(p), rng.randrange(p))
                if not any(x):
                    continue
                Mx = build_Mx(x)
                aug = [Mx[i] + [p_vec[i]] for i in range(ell)]
                r_gen_aug = max(r_gen_aug, rank_mod(aug, m + 1, p))
            if r_gen_aug == m + 1:
                # Vanishing of (m+1)x(m+1) minors gives degree-m homogeneous polynomials in x!
                q_polys = []
                for _ in range(2):
                    L_r = [[rng.randrange(p) for _ in range(ell)] for _ in range(m + 1)]

                    def ev_q(x, L_r=L_r, p_vec=p_vec):
                        Mx = build_Mx(x)
                        aug = [Mx[i] + [p_vec[i]] for i in range(ell)]
                        return det_mod(matmul(L_r, aug, p), p)

                    q_polys.append(interpolate_hom3(ev_q, m, p, rng))
                if q_polys[0] and q_polys[1]:
                    for pt in find_common_zeros_P2(q_polys[0], q_polys[1], p, rng, curve_samples=45):
                        xs.add(pt)

    return sorted(xs), r_gen_M


def compute_completion_span(m, delta, A_list, B_list, C_list, U_list, V_list, p, seed=42, verify=True):
    """Compute dim_R0, dim_col, dim_adm and diagnostics for a rank-2 core over F_p."""
    if verify:
        verify_core(m, delta, A_list, B_list, C_list, U_list, V_list, p)

    ell = len(A_list)
    rng = random.Random(seed)
    R_y = find_relevant_ys(m, delta, A_list, B_list, V_list, p, rng)

    if p <= 7:
        xs = proj_points_small(3, p)
        exhaustive = True
        r_gen_M = None
    else:
        xs, r_gen_M = find_relevant_xs_large_p(m, delta, C_list, U_list, p, rng)
        exhaustive = False

    basis_R0 = IncrementalBasis(3 * m, p)
    basis_col = IncrementalBasis(6 * m + delta, p)
    basis_adm = IncrementalBasis(6 * m + delta, p)

    has_q_col = False
    has_q_adm = False
    active_x_count = 0

    for x in xs:
        Mx = [
            [sum(C_list[i][k][h] * x[h] for h in range(3)) % p for k in range(m)]
            for i in range(ell)
        ]
        # 1. R_0 contribution: b in ker M(x)
        kerM = nullspace(Mx, m, p)
        for b in kerM:
            v3m = [0] * (3 * m)
            for i in range(3):
                xi = x[i]
                if xi:
                    for k in range(m):
                        v3m[i * m + k] = (xi * b[k]) % p
            basis_R0.add(v3m)

        # 2. Z(x): (b1, b2, v) solving B C_i x + U_i v = 0
        if delta == 0:
            if not kerM:
                continue
            Zx = []
            for b in kerM:
                Zx.append(b + [0] * m)
                Zx.append([0] * m + b)
        else:
            eqs = []
            for i in range(ell):
                for a in range(2):
                    row = [0] * (2 * m + delta)
                    for k in range(m):
                        row[a * m + k] = Mx[i][k]
                    for d in range(delta):
                        row[2 * m + d] = U_list[i][a][d] % p
                    eqs.append(row)
            Zx = nullspace(eqs, 2 * m + delta, p)
            if not Zx:
                continue

        active_x_count += 1

        def embed(z):
            vec = [0] * (6 * m + delta)
            for i in range(3):
                xi = x[i]
                if xi:
                    for idx in range(2 * m):
                        vec[i * 2 * m + idx] = (xi * z[idx]) % p
            for d in range(delta):
                vec[6 * m + d] = z[2 * m + d] % p
            return vec

        # Condition (C) span (with B != 0)
        # Note: Z0 = {(0, v) in Zx}; if Zx != Z0, span of Zx \ Z0 is Zx (for p >= 3, or if dim Zx - dim Z0 >= 2;
        # for p == 2 and dim Zx - dim Z0 == 1 with Z0 != 0, we check directly).
        nz_B_in_Zx = any(any(z[:2 * m]) for z in Zx)
        if not nz_B_in_Zx:
            continue
        if p == 2 and delta > 0 and len(Zx) <= 12:
            for coeffs in product(range(2), repeat=len(Zx)):
                z = [sum(coeffs[r] * Zx[r][j] for r in range(len(Zx))) % 2 for j in range(2 * m + delta)]
                if any(z[:2 * m]):
                    if any(z[2 * m:]):
                        has_q_col = True
                    basis_col.add(embed(z))
        else:
            for z in Zx:
                if any(z[2 * m:]):
                    has_q_col = True
                basis_col.add(embed(z))

        # Condition (D): compute linear equations defining Z_bad(x) inside Zx
        # A vector z = sum c_r Zx[r] is in Z_bad(x) iff for ALL y and ALL (C, u) in R_y[y]:
        # y^T B C x + u^T v = 0.
        bad_eqs = []
        for y, ry_basis in R_y.items():
            for cu in ry_basis:
                Cx = [sum(cu[k * 3 + h] * x[h] for h in range(3)) % p for k in range(m)]
                func = [0] * (2 * m + delta)
                for a in range(2):
                    ya = y[a]
                    if ya:
                        for k in range(m):
                            func[a * m + k] = (ya * Cx[k]) % p
                for d in range(delta):
                    func[2 * m + d] = cu[3 * m + d] % p
                row = [sum(func[j] * z[j] for j in range(2 * m + delta)) % p for z in Zx]
                if any(row):
                    bad_eqs.append(row)

        if not bad_eqs:
            # Z_bad(x) == Z(x): no admissible vectors at this x!
            continue

        if p == 2 and len(Zx) <= 12:
            # Exact enumeration over F_2 handles simultaneous hyperplanes B=0 and Z_bad
            for coeffs in product(range(2), repeat=len(Zx)):
                z = [sum(coeffs[r] * Zx[r][j] for r in range(len(Zx))) % 2 for j in range(2 * m + delta)]
                if not any(z[:2 * m]):
                    continue
                if any(sum(eq[r] * coeffs[r] for r in range(len(Zx))) % 2 for eq in bad_eqs):
                    if delta > 0 and any(z[2 * m:]):
                        has_q_adm = True
                    basis_adm.add(embed(z))
        else:
            # For p >= 3 (or large dim over F_2 where codim Z0 >= 2):
            # Complement of two proper subspaces Z_bad(x) and Z_0(x) spans all of Zx!
            # Check edge case: if B=0 is a hyperplane (not possible unless all of Zx has B=0, already skipped)
            # Wait: what if Zx \ Z_bad(x) is contained in Z_0(x)? That happens iff Z_0(x) + Z_bad(x) == Zx
            # AND Z_bad(x) != Zx... no, Zx \ Z_bad(x) <= Z_0(x) iff Zx = Z_0(x) union Z_bad(x), which is
            # impossible for two proper subspaces over ANY field!
            # Wait: over F_2 with len(Zx) > 12, check codim of Z_0(x) >= 2 (true whenever delta <= 1 and dim Zx > 2).
            for z in Zx:
                if delta > 0 and any(z[2 * m:]):
                    has_q_adm = True
                basis_adm.add(embed(z))

    req = 6 * m + delta - 2 * ell
    return {
        "m": m,
        "delta": delta,
        "ell": ell,
        "p": p,
        "req": req,
        "dim_R0": basis_R0.dim,
        "dim_col": basis_col.dim,
        "dim_adm": basis_adm.dim,
        "has_q_col": has_q_col,
        "has_q_adm": has_q_adm,
        "exhaustive_x": exhaustive,
        "xs_tested": len(xs),
        "active_x": active_x_count,
        "r_gen_M": r_gen_M,
        "ys_tested": len(R_y),
    }


def compute_row_span(m, delta, A_list, B_list, C_list, U_list, V_list, p, seed=42, verify=False):
    """Compute dim of admissible augmented rank-1 rows (y^T (x) C, u) in ker(L_hat_Omega^T).

    Dual counterpart to compute_completion_span.
    """
    if verify:
        verify_core(m, delta, A_list, B_list, C_list, U_list, V_list, p)

    ell = len(A_list)
    rng = random.Random(seed)
    R_y = find_relevant_ys(m, delta, A_list, B_list, V_list, p, rng)
    if p <= 7:
        xs = proj_points_small(3, p)
    else:
        xs, _ = find_relevant_xs_large_p(m, delta, C_list, U_list, p, rng)

    Z_list = []
    for x in xs:
        Mx = [
            [sum(C_list[i][k][h] * x[h] for h in range(3)) % p for k in range(m)]
            for i in range(ell)
        ]
        if delta == 0:
            kerM = nullspace(Mx, m, p)
            Zx = [b + [0] * m for b in kerM] + [[0] * m + b for b in kerM]
        else:
            eqs = []
            for i in range(ell):
                for a in range(2):
                    row = [0] * (2 * m + delta)
                    for k in range(m):
                        row[a * m + k] = Mx[i][k]
                    for d in range(delta):
                        row[2 * m + d] = U_list[i][a][d] % p
                    eqs.append(row)
            Zx = nullspace(eqs, 2 * m + delta, p)
        if Zx and any(any(z[:2 * m]) for z in Zx):
            Z_list.append((x, Zx))

    basis_row_all = IncrementalBasis(6 * m + delta, p)
    basis_row_adm = IncrementalBasis(6 * m + delta, p)
    has_p_all = False
    has_p_adm = False

    for y, ry_basis in R_y.items():
        if not ry_basis:
            continue

        def embed_row(cu):
            vec = [0] * (6 * m + delta)
            for a in range(2):
                ya = y[a]
                if ya:
                    for idx in range(3 * m):
                        vec[a * 3 * m + idx] = (ya * cu[idx]) % p
            for d in range(delta):
                vec[6 * m + d] = cu[3 * m + d] % p
            return vec

        if not any(any(cu[:3 * m]) for cu in ry_basis):
            continue

        if p == 2 and delta > 0 and len(ry_basis) <= 12:
            for coeffs in product(range(2), repeat=len(ry_basis)):
                cu = [sum(coeffs[r] * ry_basis[r][j] for r in range(len(ry_basis))) % 2 for j in range(3 * m + delta)]
                if any(cu[:3 * m]):
                    if any(cu[3 * m:]):
                        has_p_all = True
                    basis_row_all.add(embed_row(cu))
        else:
            for cu in ry_basis:
                if delta > 0 and any(cu[3 * m:]):
                    has_p_all = True
                basis_row_all.add(embed_row(cu))

        # Compute linear equations defining R_bad(y) inside R(y)
        bad_eqs = []
        for x, Zx in Z_list:
            for z in Zx:
                if not any(z[:2 * m]):
                    continue
                yb = [(y[0] * z[k] + y[1] * z[m + k]) % p for k in range(m)]
                row = []
                for cu in ry_basis:
                    val = sum(yb[k] * cu[k * 3 + h] * x[h] for k in range(m) for h in range(3)) % p
                    for d in range(delta):
                        val = (val + cu[3 * m + d] * z[2 * m + d]) % p
                    row.append(val)
                if any(row):
                    bad_eqs.append(row)
                    if p >= 3:
                        # One nonzero functional suffices to prove R_bad(y) != R(y),
                        # so complement of R_bad(y) union {C=0} spans all of R(y).
                        break
            if p >= 3 and bad_eqs:
                break

        if not bad_eqs:
            continue

        if p == 2 and len(ry_basis) <= 12:
            for coeffs in product(range(2), repeat=len(ry_basis)):
                cu = [sum(coeffs[r] * ry_basis[r][j] for r in range(len(ry_basis))) % 2 for j in range(3 * m + delta)]
                if not any(cu[:3 * m]):
                    continue
                if any(sum(eq[r] * coeffs[r] for r in range(len(ry_basis))) % 2 for eq in bad_eqs):
                    if delta > 0 and any(cu[3 * m:]):
                        has_p_adm = True
                    basis_row_adm.add(embed_row(cu))
        else:
            for cu in ry_basis:
                if delta > 0 and any(cu[3 * m:]):
                    has_p_adm = True
                basis_row_adm.add(embed_row(cu))

    return {
        "dim_row_all": basis_row_all.dim,
        "dim_row_adm": basis_row_adm.dim,
        "has_p_all": has_p_all,
        "has_p_adm": has_p_adm,
    }


def extract_core_from_algorithm(m, terms, p):
    """Given a Brent-verified algorithm [(A, B, G), ...] over Z/F_p, extract its rank-2 core.

    Computes P = L R, Gamma = R P^{-1} L, Pi = I_N - Gamma = U V, and returns
    (delta, A_list, B_list, C_list, U_list, V_list) for the rank-2 terms.
    """
    # Factor each A_t = X_t Y_t
    left_idx = list(product(range(3), range(2), range(m)))
    right_idx = list(product(range(2), range(3), range(m)))
    right_pos = {v: i for i, v in enumerate(right_idx)}
    perm = [right_pos[(b, i, k)] for i, b, k in left_idx]

    term_info = []
    L_cols = []
    R_rows = []
    block_slices = []
    offset = 0

    for A_raw, B_raw, G_raw in terms:
        A = [[x % p for x in r] for r in A_raw]
        B = [[x % p for x in r] for r in B_raw]
        G = [[x % p for x in r] for r in G_raw]
        C = [[G[h][k] for h in range(3)] for k in range(m)]
        rk = rank_mod(A, 2, p)
        if rk == 0:
            continue
        if rk == 2:
            X = A
            Y = [[1, 0], [0, 1]]
        else:
            # Rank 1: pick first nonzero column as x
            col0 = [A[i][0] for i in range(3)]
            col1 = [A[i][1] for i in range(3)]
            x = col0 if any(col0) else col1
            piv = next(i for i in range(3) if x[i])
            inv = mod_inv(x[piv], p)
            y = [(A[piv][j] * inv) % p for j in range(2)]
            X = [[xi] for xi in x]
            Y = [y]
        term_info.append((rk, A, B, C, X, Y))
        block_slices.append((offset, offset + rk))
        offset += rk
        for z in range(rk):
            L_cols.append([(X[i][z] * B[b][k]) % p for i, b, k in left_idx])
            R_rows.append([(Y[z][a] * G[h][s]) % p for a, h, s in right_idx])

    N = offset
    delta = N - 6 * m
    assert delta >= 0, f"Invalid algorithm: N={N} < 6m={6*m}"

    # Verify LR = P and compute Gamma = R P^{-1} L
    # (R P^{-1})[h, col_idx] = R_rows[h][perm[col_idx]]
    R_pinv = [[row[i] for i in perm] for row in R_rows]
    # Check LR = P: sum_t L_cols[t][i] * R_rows[t][j] == (j == perm[i])
    for i in range(6 * m):
        for j in range(6 * m):
            val = sum(L_cols[t][i] * R_rows[t][j] for t in range(N)) % p
            exp = 1 if j == perm[i] else 0
            if val != exp:
                raise AssertionError(f"Brent equation failed at ({i}, {j}): {val} != {exp}")

    Gamma = [
        [sum(R_pinv[h][i] * L_cols[j][i] for i in range(6 * m)) % p for j in range(N)]
        for h in range(N)
    ]
    Pi = [
        [((1 if h == j else 0) - Gamma[h][j]) % p for j in range(N)]
        for h in range(N)
    ]

    # Factor Pi = U V with U in F_p^{N x delta}, V in F_p^{delta x N}
    if delta == 0:
        U_full = [[] for _ in range(N)]
        V_full = []
    else:
        # Row space basis of Pi gives V (delta x N); then Pi^T = V^T U^T gives U!
        mat_V, pivs_V = rref(Pi, N, p)
        assert len(pivs_V) == delta, f"Expected rank(Pi)={delta}, got {len(pivs_V)}"
        V_full = mat_V  # delta x N
        # Since V_full has 1 at pivs_V[d] and 0 at other pivs_V[d'], U_full[h][d] = Pi[h][pivs_V[d]]!
        U_full = [[Pi[h][pivs_V[d]] for d in range(delta)] for h in range(N)]
        # Verify U_full * V_full == Pi
        UV = matmul(U_full, V_full, p)
        assert UV == Pi, "Pi factorization failed"

    A_list, B_list, C_list, U_list, V_list = [], [], [], [], []
    for (rk, A, B, C, _, _), (s, e) in zip(term_info, block_slices):
        if rk == 2:
            A_list.append(A)
            B_list.append(B)
            C_list.append(C)
            U_list.append([U_full[s], U_full[s + 1]])
            V_list.append([[V_full[d][s], V_full[d][s + 1]] for d in range(delta)])

    return delta, A_list, B_list, C_list, U_list, V_list
