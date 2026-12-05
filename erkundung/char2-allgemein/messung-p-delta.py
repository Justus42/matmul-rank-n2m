"""Measure p_lambda and delta_T on concrete <3,2,m> decompositions.

Definitions follow erkundung/char2-allgemein/chatgpt-kernungleichung.md
((3)-(5), (8), (11)-(15), (18)-(20), (22), (24)) and the Lean definitions in
erkundung/steigung-150-31/lean (paket-1, -2, -3, -11).  The moving frame,
the decompositions and the field arithmetic are taken from the existing tools
erkundung/steigung-150-31/test/gegenprobe.py (via
erkundung/astra-lage-2/test/rangsatz.py) for F_p and
erkundung/defektprofile/messlauf.py for GF(2^16).

Exact arithmetic only.  Run:  python3 -I -B erkundung/char2-allgemein/messung-p-delta.py
"""

from csv import DictWriter
import hashlib
from pathlib import Path
from random import Random
from runpy import run_path
import signal
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
COMMAND = "python3 -I -B erkundung/char2-allgemein/messung-p-delta.py"

MESS = run_path(str(REPO / "erkundung/defektprofile/messlauf.py"))
RANGSATZ = MESS["RANGSATZ"]
BASIS = RANGSATZ["basis"]          # gegenprobe.py namespace
P = BASIS["P"]
SEEDS = (7, 31, 83)


# ---------------------------------------------------------------- fields ---

class FpField:
    name = f"F_{P}"
    char2 = False

    def __init__(self):
        b = BASIS
        self.add, self.sub, self.mul, self.scale = b["add"], b["sub"], b["mul"], b["scale"]
        self.rref, self.kernel, self.Quotient = b["rref"], b["kernel"], b["Quotient"]
        self.combine, self.image, self.preimage = b["combine"], b["image"], b["preimage"]
        self.matrices, self.moving_frame = b["matrices"], b["moving_frame"]
        self.verify_tensor = b["verify_tensor"]

    def span(self, rows):
        return BASIS["span"](rows) if rows else []

    def neg(self, v):
        return [(-x) % P for x in v]

    def smul(self, x, y):
        return x * y % P

    def ssub(self, x, y):
        return (x - y) % P

    def sadd(self, x, y):
        return (x + y) % P

    def rand(self, rng):
        return rng.randrange(P)

    def rand_nonzero(self, rng):
        return rng.randrange(1, P)


class GF2Field:
    name = "F_2^16"
    char2 = True

    def __init__(self):
        g = MESS
        self.add, self.mul, self.scale = g["gf_add"], g["gf_mul"], g["gf_scale"]
        self.rref, self.kernel, self.Quotient = g["gf_rref"], g["gf_kernel"], g["GFQuotient"]
        self.combine, self.image, self.preimage = g["gf_combine"], g["gf_image"], g["gf_preimage"]
        self.matrices, self.moving_frame = g["gf_matrices"], g["gf_moving_frame"]
        self.verify_tensor = g["gf_verify_tensor"]
        self._smul = g["gf_mul_s"]

    def sub(self, a, b):
        return self.add(a, b)

    def span(self, rows):
        if not rows:
            return []
        reduced, pivots = self.rref(rows, len(rows[0]))
        return reduced[:len(pivots)]

    def neg(self, v):
        return list(v)

    def smul(self, x, y):
        return self._smul(x, y)

    def ssub(self, x, y):
        return x ^ y

    def sadd(self, x, y):
        return x ^ y

    def rand(self, rng):
        return rng.randrange(MESS["GF_SIZE"])

    def rand_nonzero(self, rng):
        return rng.randrange(1, MESS["GF_SIZE"])


# ------------------------------------------------------------ algorithms ---

def unit(width, index):
    return [int(i == index) for i in range(width)]


def fp_algorithms():
    """Existing F_p decompositions (rangsatz.py) plus parameter variants."""
    hk = {}
    for name, m, terms in RANGSATZ["algorithms"]():
        if name.endswith("-hk71"):
            hk[m] = terms
        yield name, m, terms, "Werkzeug"
    F = FIELDS["fp"]
    for m in (5, 7, 8):
        yield from variants(F, hk[m], m, f"3x2x{m}-hk71")
    yield from sum_variants(F, hk)


def gf_algorithms():
    hk = {}
    for name, m, terms in MESS["gf_algorithms"]():
        if name.endswith("-hk71"):
            hk[m] = terms
        yield name, m, terms, "Werkzeug"
    F = FIELDS["gf"]
    for m in (5, 7, 8):
        yield from variants(F, hk[m], m, f"3x2x{m}-hk71")
    yield from sum_variants(F, hk)


def redundant_pair(F, rng, m):
    """The pair construction of hk_redundant / HK-Summe: (a,b,g), (a,b,-g)."""
    alpha, beta, gamma = ([F.rand_nonzero(rng) for _ in range(size)]
                          for size in (6, 2 * m, 3 * m))
    return [(alpha, beta, gamma), (alpha, beta, F.neg(gamma))]


def variants(F, terms, m, stem):
    """Split of several output columns (as hk_split) and 1, 2, 4, 6 redundant pairs."""
    for count in (2, 3):
        new = list(terms[count:])
        extra = []
        for t in range(count):
            alpha, beta, gamma = terms[t]
            part = unit(3 * m, t)
            extra += [(alpha, beta, part), (alpha, beta, F.sub(gamma, part))]
        yield f"{stem}-Split{count}", m, extra + new, "Variante"
    # Split of rank-two terms, as "HK5-Omega-Split" in erkundung/astra-lage-3/projektion.py
    rank_two = [t for t, (alpha, _, _) in enumerate(terms)
                if any(F.ssub(F.smul(alpha[2 * j], alpha[2 * k + 1]),
                              F.smul(alpha[2 * k], alpha[2 * j + 1]))
                       for j, k in ((0, 1), (0, 2), (1, 2)))]
    for count in (1, 2, 3):
        chosen = rank_two[:count]
        new = []
        for t, (alpha, beta, gamma) in enumerate(terms):
            if t in chosen:
                part = unit(3 * m, chosen.index(t))
                new += [(alpha, beta, part), (alpha, beta, F.sub(gamma, part))]
            else:
                new.append((alpha, beta, gamma))
        yield f"{stem}-OmegaSplit{count}", m, new, "Variante"
    for pairs in (1, 2, 4, 6):
        rng = Random(1000 * m + pairs)
        extra = []
        for _ in range(pairs):
            extra += redundant_pair(F, rng, m)
        yield f"{stem}-Redundanz{pairs}", m, terms + extra, "Variante"


def sum_variants(F, hk):
    """Column direct sums of HK blocks with 0, 2 or 3 redundant pairs."""
    pad_rows = RANGSATZ["pad_rows"]
    for widths, pairs in (((5, 5, 5), 0), ((5, 5, 5), 1), ((5, 5, 5, 5, 5), 2),
                          ((5, 5, 5, 5, 5), 3), ((5, 7, 8), 1), ((5, 7, 8), 2)):
        m = sum(widths)
        offset, terms = 0, []
        for block, width in enumerate(widths):
            frame = F.matrices(hk[width], width, Random(201 + block))
            for a, b, beta, gamma in frame:
                alpha = [value for pair in zip(a, b) for value in pair]
                terms.append((alpha, pad_rows(beta, width, offset, m),
                              pad_rows(gamma, width, offset, m)))
            offset += width
        rng = Random(500 + 10 * len(widths) + pairs)
        for _ in range(pairs):
            terms += redundant_pair(F, rng, m)
        yield f"HK-Summe({'+'.join(map(str, widths))})-Paare{pairs}", m, terms, "Variante"


# ------------------------------------------------------------- measuring ---

def fiber_property(F, frozen):
    """(FE) for the moving algorithm, checked as identities of polynomials in z."""
    def poly_eq(x0, x1, y0, y1, u0, u1, v0, v1):
        """(x0 + z x1)(u0 + z u1) == (y0 + z y1)(v0 + z v1) as polynomials in z."""
        left = (F.smul(x0, u0), F.sadd(F.smul(x0, u1), F.smul(x1, u0)), F.smul(x1, u1))
        right = (F.smul(y0, v0), F.sadd(F.smul(y0, v1), F.smul(y1, v0)), F.smul(y1, v1))
        return left == right

    def rank_one(a, b):
        return all(F.ssub(F.smul(a[0], b[i]), F.smul(a[i], b[0])) == 0 for i in (1, 2))

    r = len(frozen)
    for t in range(r):
        a, b = frozen[t][0], frozen[t][1]
        for u in range(t + 1, r):
            a2, b2 = frozen[u][0], frozen[u][1]
            same_point = all(poly_eq(a[i], b[i], a2[i], b2[i], a2[0], b2[0], a[0], b[0])
                             for i in (1, 2))
            if not same_point:
                continue
            # b_i = B_i / (A0 + z B0): B_i (A0' + z B0') == B_i' (A0 + z B0)
            same_alpha = all(poly_eq(b[i], 0, b2[i], 0, a2[0], b2[0], a[0], b[0])
                             for i in range(3))
            if not (same_alpha or (rank_one(a, b) and rank_one(a2, b2))):
                return False
    return True


def measure(F, name, m, terms, seed, source):
    add, sub, mul, scale = F.add, F.sub, F.mul, F.scale
    span, Quotient, preimage, image, kernel = F.span, F.Quotient, F.preimage, F.image, F.kernel

    def rank(rows):
        return len(span(rows))

    frozen = F.matrices(terms, m, Random(seed))
    rng = Random(seed)
    z, moved = F.moving_frame(terms, m, rng)
    F.verify_tensor(f"{name}, Seed {seed}", m, moved)
    r = len(moved)
    a = [list(row) for row in zip(*(alpha[::2] for alpha, _, _ in moved))]
    b = [list(row) for row in zip(*(alpha[1::2] for alpha, _, _ in moved))]
    if any(v != 1 for v in a[0]):
        raise ValueError(f"{name}: Rahmen nicht skaliert")
    beta_columns = [list(row) for row in zip(*(beta for _, beta, _ in moved))]
    p, q = beta_columns[:m], beta_columns[m:]
    c = [sub(bi, mul(ai, b[0])) for ai, bi in zip(a, b)]
    omega = [i for i in range(r) if c[1][i] or c[2][i]]
    yset = [i for i in range(r) if not (c[1][i] or c[2][i])]
    fe = fiber_property(F, frozen)

    def on(idx, v):
        return [v[i] for i in idx]

    zero = [0] * r

    # J, pi
    j_space = Quotient(q, r)
    qp, pivots = F.rref([v + w for v, w in zip(q, p)], r)
    if len(pivots) != m:
        raise ValueError(f"{name}, Seed {seed}: Rang(q_z)")
    pi_rows = [row[r:] for row in qp]

    def pi(h):
        if any(j_space(h)):
            raise ValueError(f"{name}, Seed {seed}: pi außerhalb J")
        return F.combine([h[i] for i in pivots], pi_rows, r)

    # K', K'', S, syzygies, Theta, u, w
    out_rows = list(zip(*(gamma for _, _, gamma in moved)))
    kprime = kernel(out_rows, r)
    kprime_q = Quotient(kprime, r)
    kpp_gen = [mul(ai, v) for ai in a for v in kprime]
    kpp = Quotient(kpp_gen, r)
    dim_kpp = len(kpp.basis)
    s_gen = [mul(ai, v) for ai in a for v in q]
    s_space = Quotient(s_gen, r)
    dim_s = len(s_space.basis)
    syz = kernel(list(zip(*s_gen)), 3 * m)
    theta_gen = [mul(bi, v) for bi in b for v in q]
    z_j = rank(image(syz, theta_gen, r))
    if z_j != len(syz):
        raise ValueError(f"{name}, Seed {seed}: Theta nicht injektiv")
    u_gen = [sub(mul(ai, pk), mul(bi, qk)) for ai, bi in zip(a, b) for pk, qk in zip(p, q)]
    u_all = image(syz, u_gen, r)
    q_y = rank([on(yset, u) for u in u_all]) if yset else 0

    # H, V0
    h_space = image(preimage(q, *([j_space(mul(ai, row)) for row in q] for ai in a[1:])), q, r)
    n = len(h_space)
    h_q = Quotient(h_space, r) if h_space else None
    if h_space:
        v0 = image(preimage(h_space, *([h_q(mul(ai, h)) for h in h_space] for ai in a[1:])),
                   h_space, r)
    else:
        v0 = []
    s = len(v0)

    k = len(kprime)
    g = k - dim_s
    d = dim_kpp - k - z_j
    e = 3 * k - 3 * m + n - dim_kpp
    v = n - s
    h_star = z_j - 3 * n + s
    x = 5 * r - 24 * m

    # L0, U, S cap U, S cap L0
    def intersect(space_a, quotient_b):
        if not space_a:
            return []
        return image(preimage(space_a, [quotient_b(w) for w in space_a]), space_a, r)

    l0 = image(preimage(kprime, [kpp(mul(b[0], w)) for w in kprime]), kprime, r) if kprime else []
    usp = image(preimage(kprime, [on(yset, w) for w in kprime]), kprime, r) \
        if (kprime and yset) else list(kprime)
    s_cap_u = intersect(usp, s_space)
    s_cap_l0 = intersect(s_space.basis, Quotient(l0, r)) if l0 else []
    tau = len(s_cap_u)
    u_cap_l0 = len(intersect(usp, Quotient(l0, r))) if l0 else 0
    p_omega = rank([kpp(mul(b[0], w)) for w in s_cap_u])

    # psi, E = H_e, u_1, u_2
    def u_dir(h, ell, c_l):
        return add(sub(pi(mul(ell, h)), mul(ell, pi(h))), mul(c_l, h))

    def w_dir(h, ell, c_l):
        return sub(mul(b[0], pi(mul(ell, h))), mul(add(mul(ell, b[0]), c_l), pi(h)))

    def psi(h):
        return on(omega, add(pi(h), mul(b[0], h)))

    if h_space and omega:
        e_space = image(preimage(h_space, [psi(h) for h in h_space]), h_space, r)
    else:
        e_space = list(h_space)
    big_n = len(e_space)
    b_e = n - big_n
    u1_e = [u_dir(h, a[1], c[1]) for h in e_space]
    u2_e = [u_dir(h, a[2], c[2]) for h in e_space]
    ee = span(u1_e + u2_e)
    dim_ee = len(ee)
    dim_ee_omega = rank([on(omega, w) for w in ee]) if omega else 0

    # direction lambda = (1, T)
    good = False
    for _ in range(50):
        t = F.rand(rng)
        c_l = add(c[1], scale(t, c[2]))
        if not all(c_l[i] for i in omega):
            continue
        ell = add(a[1], scale(t, a[2]))
        r_e = {lab: rank([u_dir(h, ae, ce) for h in e_space])
               for lab, ae, ce in (("1", a[1], c[1]), ("2", a[2], c[2]), ("l", ell, c_l))}
        nu_h = {lab: (rank([on(yset, u_dir(h, ae, ce)) for h in h_space]) if yset else 0)
                for lab, ae, ce in (("1", a[1], c[1]), ("2", a[2], c[2]), ("l", ell, c_l))}
        if (r_e["1"] <= r_e["l"] and r_e["2"] <= r_e["l"]
                and nu_h["1"] <= nu_h["l"] and nu_h["2"] <= nu_h["l"]):
            good = True
            break
    if not good:
        raise ValueError(f"{name}, Seed {seed}: keine gute Richtung gefunden")

    h_lam = image(preimage(q, [j_space(mul(ell, row)) for row in q]), q, r)
    u_lam = [u_dir(h, ell, c_l) for h in h_lam]
    w_lam = [w_dir(h, ell, c_l) for h in h_lam]
    eps = rank(u_lam)
    nu = rank([on(yset, u) for u in u_lam]) if yset else 0
    ker_u = preimage(h_lam, u_lam) if h_lam else []
    w_ker = span(image(ker_u, w_lam, r))
    sigma = len(w_ker)
    p_lam = rank([kpp(mul(b[0], w)) for w in w_ker])
    w_cap_l0 = len(preimage(w_ker, [kpp(mul(b[0], w)) for w in w_ker])) if w_ker else 0
    rank_pair = rank([u + w for u, w in zip(u_lam, w_lam)])
    rank_pair_h = rank([u_dir(h, ell, c_l) + w_dir(h, ell, c_l) for h in h_space])
    r_el = r_e["l"]
    # W_lambda inside S cap U: in S, in K', zero on Y
    w_outside = rank([s_space(w) + kprime_q(w) + on(yset, w) for w in w_ker])

    # quadratic evaluation on E^6, K2
    weights = [[1] * r, a[1], a[2], mul(a[1], a[1]), mul(a[1], a[2]), mul(a[2], a[2])]
    domain6 = [(i, kk) for i in range(6) for kk in range(big_n)]
    quad_vals = [mul(weights[i], e_space[kk]) for i, kk in domain6]
    k2 = kernel(list(zip(*quad_vals)), 6 * big_n) if big_n else []
    dim_k2 = len(k2)
    hp2 = rank([mul(wt, h) for wt in weights for h in h_space])

    def six(xvec):
        """The six E-components of a coordinate vector in E^6."""
        return [F.combine(xvec[i * big_n:(i + 1) * big_n], e_space, r) if big_n else zero
                for i in range(6)]

    def u_on_j(j):
        return sub(add(*(mul(a[i], pi(j[i])) for i in range(3))),
                   add(*(mul(b[i], j[i]) for i in range(3))))

    def theta(j):
        return add(*(mul(b[i], j[i]) for i in range(3)))

    def syz_map(j):
        return add(*(mul(a[i], j[i]) for i in range(3)))

    def rows_times_a(T):
        return [add(*(mul(a[kk], T[i][kk]) for kk in range(3))) for i in range(3)]

    def row_error(row):
        return add(u_dir(row[1], a[1], c[1]), u_dir(row[2], a[2], c[2]))

    def triangular(X):
        return [[X[0], X[1], X[2]], [zero, X[3], X[4]], [zero, zero, X[5]]]

    def symmetric_old(X):
        two = 0 if F.char2 else 2
        return [[scale(two, X[0]), X[1], X[2]], [X[1], scale(two, X[3]), X[4]],
                [X[2], X[4], scale(two, X[5])]]

    def witness(T):
        j = rows_times_a(T)
        errs = [row_error(T[i]) for i in range(3)]
        return (sum((on(omega, e_) for e_ in errs), []) + on(yset, u_on_j(j)))

    coupling_fail = 0
    syz_fail = 0
    k2_vectors = [six(xv) for xv in k2]
    coupling_tests = list(k2_vectors)
    rng_c = Random(seed + 1)
    for _ in range(3 if big_n else 0):
        coupling_tests.append(six([F.rand(rng_c) for _ in range(6 * big_n)]))
    for idx, X in enumerate(coupling_tests):
        T = triangular(X)
        j = rows_times_a(T)
        TT = [[add(T[i][kk], T[kk][i]) for kk in range(3)] for i in range(3)]
        j_a = rows_times_a(TT)
        lhs = add(*(mul(a[i], row_error(T[i])) for i in range(3)))
        rhs = add(u_on_j(j), theta(j_a))
        if on(omega, lhs) != on(omega, rhs):
            coupling_fail += 1
        if idx < len(k2_vectors):
            if any(syz_map(j)):
                syz_fail += 1
            if F.char2 and any(syz_map(j_a)):
                syz_fail += 1

    wt_vals = [witness(triangular(X)) for X in k2_vectors]
    null_wt = dim_k2 - rank(wt_vals) if k2 else 0
    wold_vals = [witness(symmetric_old(X)) for X in k2_vectors]
    null_old = dim_k2 - rank(wold_vals) if k2 else 0
    # kernel of W_T: is it diagonal (x1 = x2 = x4 = 0)?
    if k2:
        ker_wt = image(preimage(k2, wt_vals), k2, 6 * big_n)
        ker_wt_mixed = rank([xv[1 * big_n:3 * big_n] + xv[4 * big_n:5 * big_n]
                             for xv in ker_wt]) if big_n else 0
    else:
        ker_wt, ker_wt_mixed = [], 0

    # D_* from (8)
    if big_n:
        dom3 = range(3 * big_n)
        a1sq, a2sq = mul(a[1], a[1]), mul(a[2], a[2])
        cond = []
        for col in dom3:
            blk, kk = divmod(col, big_n)
            h = e_space[kk]
            hs = [zero, zero, zero]
            hs[blk] = h
            rel = add(hs[0], mul(a1sq, hs[1]), mul(a2sq, hs[2]))
            u1h = on(omega, u_dir(hs[1], a[1], c[1]))
            u2h = on(omega, u_dir(hs[2], a[2], c[2]))
            uj = u_on_j([hs[0], mul(a[1], hs[1]), mul(a[2], hs[2])])
            cond.append(rel + u1h + u2h + uj)
        dstar = kernel(list(zip(*cond)), 3 * big_n)
        dlist = [[zero, zero, zero] for _ in dstar]
        # diagonal relation only (ker D) and the u_i|Omega kernels for (10)
        ker_dg = len(kernel(list(zip(*[c_[:r] for c_ in cond])), 3 * big_n))
        ker_u1 = big_n - rank([on(omega, w) for w in u1_e]) if omega else big_n
        ker_u2 = big_n - rank([on(omega, w) for w in u2_e]) if omega else big_n
        # D_* inside ker W_T (as diagonal elements x = (h0,0,0,h1,0,h2))
        emb = []
        for dv in dstar:
            xv = [0] * (6 * big_n)
            for kk in range(big_n):
                xv[0 * big_n + kk] = dv[kk]
                xv[3 * big_n + kk] = dv[big_n + kk]
                xv[5 * big_n + kk] = dv[2 * big_n + kk]
            emb.append(xv)
        if emb:
            dstar_in_k2 = rank([F.Quotient(k2, 6 * big_n)(xv) for xv in emb]) == 0 if k2 \
                else False
            dstar_in_kerwt = (rank(ker_wt + emb) == len(ker_wt)) if ker_wt else False
        else:
            dstar_in_k2 = dstar_in_kerwt = True
        delta_t = len(dstar)
    else:
        delta_t = ker_dg = ker_u1 = ker_u2 = 0
        dstar_in_k2 = dstar_in_kerwt = True

    # identity (18) on V0
    id18_fail = 0
    for h in v0:
        ah = mul(ell, h)
        lhs = mul(mul(c_l, c_l), h)
        rhs = add(mul(add(c_l, mul(ell, b[0])), u_dir(h, ell, c_l)),
                  F.neg(mul(b[0], u_dir(ah, ell, c_l))),
                  w_dir(ah, ell, c_l), F.neg(mul(ell, w_dir(h, ell, c_l))))
        if lhs != rhs:
            id18_fail += 1
    # (18) is an algebraic identity on X = H_lam cap ell^{-1} H_lam; test it there as well
    x_space = image(preimage(h_lam, [j_space(mul(ell, mul(ell, h))) for h in h_lam]),
                    h_lam, r) if h_lam else []
    for h in x_space:
        ah = mul(ell, h)
        lhs = mul(mul(c_l, c_l), h)
        rhs = add(mul(add(c_l, mul(ell, b[0])), u_dir(h, ell, c_l)),
                  F.neg(mul(b[0], u_dir(ah, ell, c_l))),
                  w_dir(ah, ell, c_l), F.neg(mul(ell, w_dir(h, ell, c_l))))
        if lhs != rhs:
            id18_fail += 1
    inj18 = rank([u_dir(h, ell, c_l) + w_dir(h, ell, c_l) + u_dir(mul(ell, h), ell, c_l)
                  + w_dir(mul(ell, h), ell, c_l) for h in v0]) == s

    t_signed = sigma - (eps - nu)
    k_eff = delta_t + 6 * t_signed - 2 * nu - 12 * (g + 2 * d - eps)

    row = dict(
        Feld=F.name, Verfahren=name, Quelle=source, Seed=seed, m=m, r=r, x=x,
        v=v, g=g, d=d, e=e, h_star=h_star, n=n, s=s, FE=int(fe),
        eps=eps, nu=nu, sigma=sigma, p_lam=p_lam, delta_T=delta_t, K_eff=k_eff,
        t=t_signed, tau=tau, p_Omega=p_omega, dim_W_cap_L0=w_cap_l0,
        dim_S_cap_L0=len(s_cap_l0), N=big_n, b_E=b_e, r_E=r_el, dim_EE=dim_ee,
        dim_EE_Omega=dim_ee_omega, q_Y=q_y, dim_K2=dim_k2, dim_HP2=hp2,
        null_W_T=null_wt, null_W_alt=null_old, ker_W_T_gemischt=ker_wt_mixed,
        dim_ker_D=ker_dg, ker_u1_Omega=ker_u1, ker_u2_Omega=ker_u2,
        rk_pair=rank_pair, rk_pair_H=rank_pair_h, Omega=len(omega),
        dim_U=len(usp), dim_U_cap_L0=u_cap_l0, dim_X18=len(x_space), nt_V0=int(s > 0), nt_K2=int(dim_k2 > 0), nt_E=int(big_n > 0),
        nt_W=int(sigma > 0), nt_SU=int(tau > 0), Abgleich_gleiches_T="",
    )
    checks = [
        ("DIM1 x = v+g+2d+2e+h*", x == v + g + 2 * d + 2 * e + h_star),
        ("DIM3 5n = 3m-3x+5(g+d+e)", 5 * n == 3 * m - 3 * x + 5 * (g + d + e)),
        ("dim(S cap L0) = d", len(s_cap_l0) == d),
        ("(5) Kopplung auf Omega", coupling_fail == 0),
        ("j, j_A in J30", syz_fail == 0),
        ("(18) Identitaet auf V0", id18_fail == 0),
        ("(18) Injektivitaet h -> (F(h),F(ah))", inj18),
        ("(11) W_lam in S cap U", w_outside == 0),
        ("(12) rk(u,w) = eps+sigma", rank_pair == eps + sigma),
        ("(13) b_E+r_E = rk F|H <= eps+sigma", b_e + r_el == rank_pair_h <= eps + sigma),
        ("(15) sigma = dim(W cap L0)+p_lam", sigma == w_cap_l0 + p_lam),
        ("(15) dim(W cap L0) <= d", w_cap_l0 <= d),
        ("(15) p_lam <= p_Omega, sigma <= tau", p_lam <= p_omega and sigma <= tau),
        ("eps <= g+2d", eps <= g + 2 * d),
        ("dim HP2 <= n+5v", hp2 <= n + 5 * v),
        ("dim EE <= 2 r_E", dim_ee <= 2 * r_el),
        ("q_Y <= 4nu+h*", q_y <= 4 * nu + h_star),
        ("(19) s <= 2(eps+sigma) <= 2g+6d+2p_lam",
         s <= 2 * (eps + sigma) <= 2 * g + 6 * d + 2 * p_lam),
        ("(20) s <= 3x+2p_lam", s <= 3 * x + 2 * p_lam),
        ("(22) 5s <= 6(eps+sigma)+4nu+h*+delta_T",
         5 * s <= 6 * (eps + sigma) + 4 * nu + h_star + delta_t),
        ("(10) delta_T <= dim ker D <= 2N, <= ker u1|O + ker u2|O",
         delta_t <= ker_dg <= 2 * big_n and delta_t <= ker_u1 + ker_u2),
    ]
    if F.char2:
        checks += [
            ("(8) ker W_T = D_* (Dimension)", null_wt == delta_t),
            ("(8) D_* in K2 und in ker W_T", dstar_in_k2 and dstar_in_kerwt),
            ("(8) ker W_T rein diagonal", ker_wt_mixed == 0),
            ("(9) dim K2 <= q_Y+3dim EE|O+delta_T",
             dim_k2 <= q_y + 3 * dim_ee_omega + delta_t),
        ]
    else:
        checks += [
            ("alt: quadratic_kernel_bound dim K2 <= q_Y+3dim EE", dim_k2 <= q_y + 3 * dim_ee),
            ("alt: alter Zeuge injektiv", null_old == 0),
        ]
    if F.char2:
        ref = MESS["measure_gf2_chain"](name, m, terms, seed)
        checks.append(("Abgleich messlauf.py (n, s)", (ref["n"], ref["s"]) == (n, s)))
    else:
        ref, _ = BASIS["evaluate"](name, m, terms, seed)
        mine = (g, d, e, v, s, h_star, n, eps, b_e, r_el, rank_pair_h, sigma, len(s_cap_l0))
        theirs = tuple(ref[key] for key in (
            "g", "d", "e", "v", "s", "h_star", "n", "epsilon_lambda", "b_e", "r_e",
            "rank_F_lambda_H", "dim_w_lambda_ker_u_lambda", "dim_S_inter_L0"))
        same_t = ref["T"] == t
        checks.append(("Abgleich gegenprobe.py (g,d,e,v,s,h*,n,eps,b_E,r_E,rkF,sigma)",
                       mine == theirs or not same_t))
        row["Abgleich_gleiches_T"] = int(same_t)
    if d == 0 and fe:
        checks.append(("P11: d=0, FE => sigma = p_lam = 0, S cap U = 0",
                       sigma == 0 and p_lam == 0 and tau == 0))
    return row, checks


FIELDS = {}


def main():
    signal.alarm(30 * 60)
    t0 = time.perf_counter()
    FIELDS["fp"] = FpField()
    FIELDS["gf"] = GF2Field()
    rows, failures = [], []
    for key, gen in (("gf", gf_algorithms), ("fp", fp_algorithms)):
        F = FIELDS[key]
        for name, m, terms, source in gen():
            F.verify_tensor(name, m, terms)
            for seed in SEEDS:
                t1 = time.perf_counter()
                row, checks = measure(F, name, m, terms, seed, source)
                row["Pruefungen"] = len(checks)
                row["verletzt"] = ";".join(lab for lab, ok in checks if not ok)
                row["Sekunden"] = round(time.perf_counter() - t1, 2)
                rows.append(row)
                for lab, ok in checks:
                    if not ok:
                        failures.append((F.name, name, seed, lab))
                print(F.name, name, seed, row["d"], row["p_lam"], row["delta_T"],
                      row["K_eff"], row["verletzt"] or "ok", row["Sekunden"], flush=True)
    elapsed = time.perf_counter() - t0
    with (HERE / "messung-p-delta.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = DictWriter(stream, fieldnames=tuple(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    sha = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(f"elapsed {elapsed:.1f} s, rows {len(rows)}, failures {len(failures)}, sha256 {sha}")
    for f in failures:
        print("FAIL", *f)
    signal.alarm(0)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
