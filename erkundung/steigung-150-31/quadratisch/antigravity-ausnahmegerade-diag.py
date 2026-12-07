#!/usr/bin/env python3
"""
Diagnostic engine for exceptional lines (Ausnahmegeraden) in <3, 2, m>
bilinear decompositions, specifically targeting the atomic profile
  d = d_Omega = 1,  g = d_Y = 0
and the necessary conditions from:
  - FP3, FP4, FP5 (stabilizer blocks, collinearity, raw left-nullvector degree)
  - AT7, AT8, AT9 (7-row moment matrix [1, x, x^2, x^3, c, x*c, b0*c] rank 7)
  - IT4 (FP5 degree 1 excluded), IT7 (raw matrix span 4 on support of L)
  - IT8..IT14 (constant Q_B, U_B = 0, Y-coupling rank sum >= 5 for 3 simple Omega-fibers)

Pure Python 3 stdlib (`python3 -I -B`), importing `antigravity-empirie-core.py`.
"""

import importlib
import os
import random
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

core = importlib.import_module("antigravity-empirie-core")


# =============================================================================
# 1. Additional Exact Finite Field: GF(7^4) = F_7[X] / (X^4 + X + 1)
# =============================================================================

class GF7_4Field:
    """GF(7^4) = F_7[X] / (X^4 + X + 1) represented by 4-tuples mod 7 (2401 elements)."""

    def __init__(self):
        self.char = 7
        self.name = "F_{7^4}"
        self.zero = (0, 0, 0, 0)
        self.one = (1, 0, 0, 0)
        self._inv_cache = {}
        # Verify irreducibility / field axioms on generator X
        x = (0, 1, 0, 0)
        assert self.pow(x, 2400) == self.one
        assert self.pow(x, 48) != self.one

    def elem(self, v):
        if isinstance(v, int):
            return (v % 7, 0, 0, 0)
        return (v[0] % 7, v[1] % 7, v[2] % 7, v[3] % 7)

    def is_zero(self, a):
        return a == (0, 0, 0, 0)

    def add(self, a, b):
        return ((a[0] + b[0]) % 7, (a[1] + b[1]) % 7, (a[2] + b[2]) % 7, (a[3] + b[3]) % 7)

    def sub(self, a, b):
        return ((a[0] - b[0]) % 7, (a[1] - b[1]) % 7, (a[2] - b[2]) % 7, (a[3] - b[3]) % 7)

    def neg(self, a):
        return ((-a[0]) % 7, (-a[1]) % 7, (-a[2]) % 7, (-a[3]) % 7)

    def mul(self, a, b):
        r0 = a[0] * b[0]
        r1 = a[0] * b[1] + a[1] * b[0]
        r2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
        r3 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0]
        r4 = a[1] * b[3] + a[2] * b[2] + a[3] * b[1]
        r5 = a[2] * b[3] + a[3] * b[2]
        r6 = a[3] * b[3]
        # Reduce using X^4 = -X - 1
        c6 = r6 % 7
        if c6:
            r3 -= c6
            r2 -= c6
        c5 = r5 % 7
        if c5:
            r2 -= c5
            r1 -= c5
        c4 = r4 % 7
        if c4:
            r1 -= c4
            r0 -= c4
        return (r0 % 7, r1 % 7, r2 % 7, r3 % 7)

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
            raise ZeroDivisionError("Inverse of 0 in GF(7^4)")
        res = self._inv_cache.get(a)
        if res is None:
            res = self.pow(a, 2399)
            self._inv_cache[a] = res
        return res

    def rand(self, rng):
        return (rng.randrange(7), rng.randrange(7), rng.randrange(7), rng.randrange(7))

    def rand_nz(self, rng):
        while True:
            x = self.rand(rng)
            if x != self.zero:
                return x

    def key(self, a):
        return a


# =============================================================================
# 2. Raw Geometry Helpers (Fast Pre-Filters Before Full SC/FE Analysis)
# =============================================================================

def raw_span_dim(alphas, indices, F):
    """Dimension of span{alpha_t : t in indices} inside Mat_{3x2}(F)."""
    if not indices:
        return 0
    rows = [[alphas[t][i][l] for i in range(3) for l in range(2)] for t in indices]
    return core.mat_rank(rows, 6, F)


def raw_left_nullspace(alphas, indices, F):
    """Left nullspace {rho in F^3 : rho^T alpha_t = 0 for all t in indices}."""
    if not indices:
        return []
    cols = []
    for t in indices:
        cols.append([alphas[t][0][0], alphas[t][1][0], alphas[t][2][0]])
        cols.append([alphas[t][0][1], alphas[t][1][1], alphas[t][2][1]])
    return core.nullspace(cols, 3, F)


def fp5_degree(alphas, indices, F):
    """Determine FP5 degree (0, 1, or 2) of primitive left nullvector rho(z)
    for raw columns A_t + z B_t (t in indices).
    Returns (deg, rho_info) where for deg=0 rho_info is rho0 in F^3."""
    ns0 = raw_left_nullspace(alphas, indices, F)
    if ns0:
        return 0, ns0[0]
    # Check degree 1: rho0^T A_t = 0, rho0^T B_t + rho1^T A_t = 0, rho1^T B_t = 0
    eqs = []
    z = F.zero
    for t in indices:
        A0, A1, A2 = alphas[t][0][0], alphas[t][1][0], alphas[t][2][0]
        B0, B1, B2 = alphas[t][0][1], alphas[t][1][1], alphas[t][2][1]
        eqs.append([A0, A1, A2, z, z, z])
        eqs.append([B0, B1, B2, A0, A1, A2])
        eqs.append([z, z, z, B0, B1, B2])
    ns1 = core.nullspace(eqs, 6, F)
    if ns1:
        return 1, ns1[0]
    return 2, None


def find_grad0_planes(alphas, F):
    """Find all distinct 2D left planes V_0 = ker(rho^T) in F^3 that contain
    at least one rank-2 alpha_t (or at least two independent rank-1 alpha_t's).
    Returns list of dicts with rho, om_idxs, y_idxs, raw_span, sorted by total count."""
    r = len(alphas)
    rk_list = [core.mat_rank(alphas[t], 2, F) for t in range(r)]
    om_all = [t for t in range(r) if rk_list[t] == 2]
    y_all = [t for t in range(r) if rk_list[t] == 1]

    planes = {}  # normalized rho tuple -> plane dict

    def norm_rho(v):
        for x in v:
            if not F.is_zero(x):
                inv = F.inv(x)
                return tuple(F.key(F.mul(c, inv)) for c in v), [F.mul(c, inv) for c in v]
        return None, None

    # Every rank-2 alpha_t uniquely determines a plane V_0 = im(alpha_t)
    for t in om_all:
        ns = raw_left_nullspace(alphas, [t], F)
        if len(ns) == 1:
            k, v = norm_rho(ns[0])
            if k not in planes:
                planes[k] = v

    out = []
    for k, rho in planes.items():
        om_in = []
        y_in = []
        for t in range(r):
            d0 = F.add(F.add(F.mul(rho[0], alphas[t][0][0]), F.mul(rho[1], alphas[t][1][0])),
                       F.mul(rho[2], alphas[t][2][0]))
            d1 = F.add(F.add(F.mul(rho[0], alphas[t][0][1]), F.mul(rho[1], alphas[t][1][1])),
                       F.mul(rho[2], alphas[t][2][1]))
            if F.is_zero(d0) and F.is_zero(d1):
                if rk_list[t] == 2:
                    om_in.append(t)
                else:
                    y_in.append(t)
        span_all = raw_span_dim(alphas, om_in + y_in, F)
        span_om = raw_span_dim(alphas, om_in, F)
        out.append({
            "rho": rho,
            "om_idxs": om_in,
            "y_idxs": y_in,
            "raw_span_all": span_all,
            "raw_span_om": span_om,
        })
    out.sort(key=lambda d: (len(d["om_idxs"]) + len(d["y_idxs"]), len(d["om_idxs"]), d["raw_span_all"]), reverse=True)
    return out


def compute_rank_AT(om_fiber_reps, y_fiber_reps, x_vec, c_lam_vec, b0_vec, F):
    """Compute exact rank of the 7-row (AT) matrix:
      [1, x, x^2, x^3, c_lam, x*c_lam, b0*c_lam]
    evaluated on the distinct Omega-fibers (using c_lam, b0) and Y-fibers (c_lam = 0).
    Returns (rank_AT, N_fibers, rows_7)."""
    n_om = len(om_fiber_reps)
    n_y = len(y_fiber_reps)
    N = n_om + n_y
    if N == 0:
        return 0, 0, []
    r0, r1, r2, r3, r4, r5, r6 = [], [], [], [], [], [], []
    z, o = F.zero, F.one
    for t in om_fiber_reps:
        xv = x_vec[t]
        x2 = F.mul(xv, xv)
        x3 = F.mul(x2, xv)
        cv = c_lam_vec[t]
        bv = b0_vec[t]
        r0.append(o)
        r1.append(xv)
        r2.append(x2)
        r3.append(x3)
        r4.append(cv)
        r5.append(F.mul(xv, cv))
        r6.append(F.mul(bv, cv))
    for t in y_fiber_reps:
        xv = x_vec[t]
        x2 = F.mul(xv, xv)
        x3 = F.mul(x2, xv)
        r0.append(o)
        r1.append(xv)
        r2.append(x2)
        r3.append(x3)
        r4.append(z)
        r5.append(z)
        r6.append(z)
    rows = [r0, r1, r2, r3, r4, r5, r6]
    rk = core.mat_rank(rows, N, F)
    return rk, N, rows


# =============================================================================
# 3. Full Exceptional-Line & Stabilizer-Block Analyzer (FP3-FP5, AT, IT)
# =============================================================================

def analyze_exceptional_line(m, alphas, betas, gammas, F, rng=None,
                             G_mat=None, z_val=None, T_val=None,
                             check_brent_flag=True, check_second_dir=True,
                             compute_kappa_p=False):
    """
    Runs full Brent + SC + FE + invariant analysis (consistent with core.py)
    and extracts the exact stabilizer blocks of M_Omega, FP5 normal form degree,
    exceptional line fibers (Omega and Y), IT7 raw span, AT 7-row rank,
    IT8-IT14 coupling ranks, dual form L diagnostics, and exact obstruction
    when d = d_Omega = 1, g = d_Y = 0, t_lam = 0.
    """
    if rng is None:
        rng = random.Random(2026)
    r = len(alphas)
    if check_brent_flag:
        ok, msg = core.verify_brent(m, alphas, betas, gammas, F)
        assert ok, f"Brent check failed: {msg}"

    # Pick generic (G, z) satisfying SC and FE (exact same logic as core.py)
    is_qz = isinstance(F, core.RatQField)
    if is_qz:
        z = F.z if z_val is None else z_val
        G_cands = [
            [[1, 2, 4], [0, 1, 3], [0, 0, 1]],
            [[1, 3, 7], [2, 1, 5], [1, 4, 2]],
            [[2, 5, 11], [3, 7, 13], [5, 2, 17]],
        ] if G_mat is None else [G_mat]
        chosen = None
        for Gc in G_cands:
            G = [[F.elem(x) for x in row] for row in Gc]
            tA = [core.mat_mul(G, al, F) for al in alphas]
            D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
            if all(not F.is_zero(x) for x in D):
                chosen = (G, tA, D, z)
                break
        assert chosen is not None, "Failed to find SC frame over Q(z)"
    else:
        chosen = None
        for _ in range(200):
            G = core.rand_invertible(3, F, rng) if G_mat is None else G_mat
            z = F.rand_nz(rng) if z_val is None else z_val
            tA = [core.mat_mul(G, al, F) for al in alphas]
            D = [F.add(tA[t][0][0], F.mul(z, tA[t][0][1])) for t in range(r)]
            if not all(not F.is_zero(x) for x in D):
                if G_mat is not None and z_val is not None:
                    raise ValueError("Given (G, z) violates SC")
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
            if not (all(core.mat_rank(alphas[t], 2, F) == 2 for t in Om_t)
                    and all(core.mat_rank(alphas[t], 2, F) == 1 for t in Y_t)):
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
            chosen = (G, tA, D, z)
            break
        assert chosen is not None, "Failed to find SC/FE generic frame"
    G, tA, D, z = chosen

    # Pick good direction T (non-vanishing c_lam on Omega)
    Dinv = [F.inv(x) for x in D]
    A = [[tA[t][i][0] for t in range(r)] for i in range(3)]
    B_mat = [[tA[t][i][1] for t in range(r)] for i in range(3)]
    Az = [[F.add(A[i][t], F.mul(z, B_mat[i][t])) for t in range(r)] for i in range(3)]
    a = [[F.mul(Az[i][t], Dinv[t]) for t in range(r)] for i in range(3)]
    b = [[F.mul(B_mat[i][t], Dinv[t]) for t in range(r)] for i in range(3)]
    c = [[F.sub(b[i][t], F.mul(a[i][t], b[0][t])) for t in range(r)] for i in range(3)]
    Omega = [t for t in range(r) if not (F.is_zero(c[1][t]) and F.is_zero(c[2][t]))]
    Y = [t for t in range(r) if F.is_zero(c[1][t]) and F.is_zero(c[2][t])]

    if T_val is None:
        if is_qz:
            cand_Ts = [F.elem(3), F.elem(7), F.elem(13)]
        else:
            cand_Ts = [F.rand_nz(rng) for _ in range(50)]
        T_chosen = None
        for Tc in cand_Ts:
            cl = [F.add(c[1][t], F.mul(Tc, c[2][t])) for t in range(r)]
            if all(not F.is_zero(cl[t]) for t in Omega):
                T_chosen = Tc
                break
        assert T_chosen is not None, "Could not find good direction T"
    else:
        T_chosen = T_val

    # Run official core analysis with the exact same (G, z, T_chosen)
    base_res = core.analyze_algorithm(
        m, alphas, betas, gammas, F, rng=rng,
        G_mat=G, z_val=z, T_val=T_chosen,
        check_brent_flag=False, check_second_dir=False,
        compute_kappa_p=compute_kappa_p,
    )

    # Rebuild core spaces at this exact frame
    GinvT = core.mat_transpose(core.mat_inv(G, F))
    tG = [core.mat_mul(GinvT, ga, F) for ga in gammas]
    Wout = [[tG[t][i][j] for t in range(r)] for i in range(3) for j in range(m)]
    C_raw = core.nullspace(Wout, r, F)
    Kp = [core.vmul(Dinv, cv, F) for cv in C_raw]

    pcol = [[betas[t][0][j] for t in range(r)] for j in range(m)]
    qcol = [[betas[t][1][j] for t in range(r)] for j in range(m)]
    qzcol = [[F.sub(qcol[j][t], F.mul(z, pcol[j][t])) for t in range(r)] for j in range(m)]

    S_basis, _ = core.rref(
        qzcol + [core.vmul(a[1], v, F) for v in qzcol] + [core.vmul(a[2], v, F) for v in qzcol], r, F
    )
    Kpp_basis, _ = core.rref(
        Kp + [core.vmul(a[1], v, F) for v in Kp] + [core.vmul(a[2], v, F) for v in Kp], r, F
    )

    F_Om = [[F.one if t == om else F.zero for t in range(r)] for om in Omega]
    U_basis = core.intersect_spaces(Kp, F_Om, r, F)
    M_Om = core.intersect_spaces(Kpp_basis, F_Om, r, F)

    # Syzygy space Z
    syz_mat = [[F.mul(a[i][t], qzcol[j][t]) for i in range(3) for j in range(m)] for t in range(r)]
    syz_ns = core.nullspace(syz_mat, 3 * m, F)
    Z_basis = []
    for sv in syz_ns:
        zv = [F.zero] * r
        for i in range(3):
            for j in range(m):
                if not F.is_zero(sv[i * m + j]):
                    for t in range(r):
                        zv[t] = F.add(zv[t], F.mul(sv[i * m + j], F.mul(b[i][t], qzcol[j][t])))
        Z_basis.append(zv)

    x_vec = [F.add(a[1][t], F.mul(T_chosen, a[2][t])) for t in range(r)]
    c_lam = [F.add(c[1][t], F.mul(T_chosen, c[2][t])) for t in range(r)]

    # H_lambda basis
    dom_m = [[F.mul(x_vec[t], qzcol[j][t]) for j in range(m)]
             + [F.neg(qzcol[j][t]) for j in range(m)] for t in range(r)]
    dom_ns = core.nullspace(dom_m, 2 * m, F)
    Hlam_vecs = []
    for vec in dom_ns:
        h = [F.zero] * r
        for j in range(m):
            if not F.is_zero(vec[j]):
                for t in range(r):
                    h[t] = F.add(h[t], F.mul(vec[j], qzcol[j][t]))
        Hlam_vecs.append(h)

    # -------------------------------------------------------------------------
    # A. Exact Stabilizer Algebra A_M and Stabilizer Blocks of M_Omega (FP3)
    # -------------------------------------------------------------------------
    om_pos = {t: idx for idx, t in enumerate(Omega)}
    om_fib_map = {}
    for t in Omega:
        fk = (F.key(a[1][t]), F.key(a[2][t]))
        om_fib_map.setdefault(fk, []).append(t)
    om_fib_keys = list(om_fib_map.keys())
    om_fibs = [om_fib_map[fk] for fk in om_fib_keys]
    n_om_fib = len(om_fibs)

    blocks = []
    if Omega:
        M_Om_loc = [[v[t] for t in Omega] for v in M_Om]
        N_Om_loc = core.nullspace(M_Om_loc, len(Omega), F)
        eqs_stab = []
        for v in M_Om_loc:
            for w in N_Om_loc:
                row = []
                for fib in om_fibs:
                    acc = F.zero
                    for t in fib:
                        p_idx = om_pos[t]
                        if not F.is_zero(w[p_idx]) and not F.is_zero(v[p_idx]):
                            acc = F.add(acc, F.mul(w[p_idx], v[p_idx]))
                    row.append(acc)
                if any(not F.is_zero(val) for val in row):
                    eqs_stab.append(row)
        stab_basis = core.nullspace(eqs_stab, n_om_fib, F)

        block_groups = {}
        for f_idx in range(n_om_fib):
            sig = tuple(F.key(phi[f_idx]) for phi in stab_basis)
            block_groups.setdefault(sig, []).append(f_idx)

        for f_idxs in block_groups.values():
            B_summands = [t for fi in f_idxs for t in om_fibs[fi]]
            B_reps = [om_fibs[fi][0] for fi in f_idxs]
            nB = len(B_summands)
            M_B, _ = core.rref([[v[t] for t in B_summands] for v in M_Om], nB, F)
            Nhat_B = core._compute_inner_step(
                M_B, [a[1][t] for t in B_summands], [a[2][t] for t in B_summands], nB, F
            )
            U_B, _ = core.rref([[v[t] for t in B_summands] for v in U_basis], nB, F)
            Z_B, _ = core.rref([[v[t] for t in B_summands] for v in Z_basis], nB, F)
            delta_B = len(M_B) - len(Nhat_B)
            tau_B = nB - len(M_B)

            aff_rows = [
                [F.one] * nB,
                [a[1][t] for t in B_summands],
                [a[2][t] for t in B_summands],
            ]
            rk_aff = core.mat_rank(aff_rows, nB, F)
            collinear = (rk_aff <= 2)
            b0_affine = (
                core.mat_rank(aff_rows + [[b[0][t] for t in B_summands]], nB, F) == rk_aff
            )
            deg_fp5, rho_fp5 = fp5_degree(alphas, B_summands, F) if collinear else (-1, None)

            blocks.append({
                "summands": B_summands,
                "fiber_reps": B_reps,
                "fiber_sizes": [len(om_fibs[fi]) for fi in f_idxs],
                "size_B": nB,
                "b_B": len(f_idxs),
                "dim_MB": len(M_B),
                "dim_NhatB": len(Nhat_B),
                "dim_UB": len(U_B),
                "dim_ZB": len(Z_B),
                "delta_B": delta_B,
                "tau_B": tau_B,
                "collinear": collinear,
                "b0_affine": b0_affine,
                "fp5_deg": deg_fp5,
                "rho_fp5": rho_fp5,
            })
        blocks.sort(key=lambda d: (d["delta_B"], d["b_B"], d["size_B"]), reverse=True)

    # Group Y into distinct Y-fibers
    y_fib_map = {}
    for t in Y:
        fk = (F.key(a[1][t]), F.key(a[2][t]))
        y_fib_map.setdefault(fk, []).append(t)

    # -------------------------------------------------------------------------
    # B. Line Analysis (Exc. block line + longest Grad-0 plane V_0)
    # -------------------------------------------------------------------------
    def analyze_line_geometry(om_set, rho0, tag_name):
        """Given a Grad-0 plane V_0 = ker(rho0^T) and an Omega-subset `om_set` in V_0,
        collect all Y-summands in V_0 and evaluate IT7, AT, IT14, and dual form L."""
        # Collect Y-summands lying in V_0
        y_on_line = []
        for t in Y:
            d0 = F.add(F.add(F.mul(rho0[0], alphas[t][0][0]), F.mul(rho0[1], alphas[t][1][0])),
                       F.mul(rho0[2], alphas[t][2][0]))
            d1 = F.add(F.add(F.mul(rho0[0], alphas[t][0][1]), F.mul(rho0[1], alphas[t][1][1])),
                       F.mul(rho0[2], alphas[t][2][1]))
            if F.is_zero(d0) and F.is_zero(d1):
                y_on_line.append(t)

        # Distinct fibers on om_set and y_on_line
        om_f = {}
        for t in om_set:
            fk = (F.key(a[1][t]), F.key(a[2][t]))
            om_f.setdefault(fk, []).append(t)
        y_f = {}
        for t in y_on_line:
            fk = (F.key(a[1][t]), F.key(a[2][t]))
            y_f.setdefault(fk, []).append(t)

        om_reps = [v[0] for v in om_f.values()]
        y_reps = [v[0] for v in y_f.values()]
        b_om = len(om_reps)
        b_y = len(y_reps)

        span_all = raw_span_dim(alphas, om_set + y_on_line, F)
        span_om = raw_span_dim(alphas, om_set, F)
        rk_AT, N_fib, _ = compute_rank_AT(om_reps, y_reps, x_vec, c_lam, b[0], F)

        # IT14 coupling rank sum_y rk(F_y) (exact when d_Y == 0 and dim U_B == 0)
        U_set, _ = core.rref([[v[t] for t in om_set] for v in U_basis], len(om_set), F) if om_set else ([], [])
        dim_U_set = len(U_set)
        coupling_ranks = []
        coupling_sum = None
        rho_rel_rank = None
        if base_res["d_Y"] == 0 and om_set:
            # Compute raw relation rank if span_om == 3
            if span_om == 3:
                # Choose 2 basis vectors of V_0 to express alpha_t in Mat_{2x2}
                v0_basis = core.nullspace([rho0], 3, F)
                assert len(v0_basis) == 2
                # Project each alpha_t onto v0_basis: solve V0 * C = alpha_t
                V0_mat = [[v0_basis[0][i], v0_basis[1][i]] for i in range(3)]
                rows_4 = []
                for t in om_set:
                    C2 = core.solve_linear(V0_mat, alphas[t], F)
                    rows_4.append([C2[0][0], C2[0][1], C2[1][0], C2[1][1]])
                ns_rel = core.nullspace(rows_4, 4, F)
                if len(ns_rel) == 1:
                    rv = ns_rel[0]
                    rho_rel_rank = core.mat_rank([[rv[0], rv[1]], [rv[2], rv[3]]], 2, F)

            # For each Y-fiber y on V_0, compute {v|_om_set : v in C_raw, v|_{Y \ y} = 0}
            # Note: C_raw is a basis of k = r - 3m vectors in F^r
            k_dim = len(C_raw)
            tot_rk = 0
            for y_fk, y_members in y_f.items():
                y_mem_set = set(y_members)
                other_Y = [t for t in Y if t not in y_mem_set]
                if other_Y:
                    eqs_y = [[C_raw[j][t] for j in range(k_dim)] for t in other_Y]
                    lifts = core.nullspace(eqs_y, k_dim, F)
                else:
                    lifts = [[F.one if i == j else F.zero for j in range(k_dim)] for i in range(k_dim)]
                proj_vecs = []
                for lv in lifts:
                    pv = [F.zero] * len(om_set)
                    for j in range(k_dim):
                        if not F.is_zero(lv[j]):
                            for idx_b, tb in enumerate(om_set):
                                if not F.is_zero(C_raw[j][tb]):
                                    pv[idx_b] = F.add(pv[idx_b], F.mul(lv[j], C_raw[j][tb]))
                    proj_vecs.append(pv)
                # Also compute modulo U_set if dim_U_set > 0
                if dim_U_set == 0:
                    rk_fy = core.mat_rank(proj_vecs, len(om_set), F) if proj_vecs else 0
                else:
                    # Quotient rank mod U_set (raw D*U_set)
                    DU_set = [[F.mul(D[om_set[i]], u_v[i]) for i in range(len(om_set))] for u_v in U_set]
                    rk_fy = (core.mat_rank(DU_set + proj_vecs, len(om_set), F) - len(DU_set)) if proj_vecs else 0
                coupling_ranks.append((len(y_members), rk_fy))
                tot_rk += rk_fy
            coupling_sum = tot_rk

        # Dual form L diagnostics: find all L in K''^perp supported on om_set U y_on_line
        supp_allowed = om_set + y_on_line
        n_supp = len(supp_allowed)
        L_eqs = [[v[t] for t in supp_allowed] for v in Kpp_basis]
        L_ns = core.nullspace(L_eqs, n_supp, F)
        # Filter to those with L|_{om_set} != 0
        L_om_nonzero = [lv for lv in L_ns if any(not F.is_zero(lv[i]) for i in range(len(om_set)))]

        dual_info = {
            "dim_L_space": len(L_ns),
            "has_L_on_Om": len(L_om_nonzero) > 0,
            "supp_L_om_fibers": 0,
            "supp_L_y_fibers": 0,
            "supp_L_raw_span": 0,
            "supp_L_rank_AT": 0,
            "dim_G_J": 0,
            "dim_G_S": 0,
            "rank_M3_Mxc": 0,
            "L_bch_nonzero": False,
            "G_Hlam_dim": 0,
        }
        if L_om_nonzero:
            # Take a generic combination of L_om_nonzero (or first one if dim=1)
            if len(L_om_nonzero) == 1:
                L_loc = L_om_nonzero[0]
            else:
                # Deterministic combination with powers of 3 (or 1 in char 2? use random coeffs)
                L_loc = [F.zero] * n_supp
                for idx_lv, lv in enumerate(L_om_nonzero):
                    coeff = F.rand_nz(rng) if not is_qz else F.elem(idx_lv + 1)
                    for i in range(n_supp):
                        L_loc[i] = F.add(L_loc[i], F.mul(coeff, lv[i]))
            L_full = [F.zero] * r
            for i, t in enumerate(supp_allowed):
                L_full[t] = L_loc[i]

            nz_supp = [supp_allowed[i] for i in range(n_supp) if not F.is_zero(L_loc[i])]
            # Active fibers in E(L)
            E_om_fibs = []
            for fk, members in om_f.items():
                if any(not F.is_zero(L_full[t]) for t in members):
                    E_om_fibs.append(members)
            E_y_fibs = []
            for fk, members in y_f.items():
                if any(not F.is_zero(L_full[t]) for t in members):
                    E_y_fibs.append(members)
            E_all = E_om_fibs + E_y_fibs
            rk_AT_E, _, _ = compute_rank_AT(
                [fib[0] for fib in E_om_fibs], [fib[0] for fib in E_y_fibs],
                x_vec, c_lam, b[0], F
            )

            # Fiber aggregation G(v)_e = sum_{t in e} L_t v_t
            def agg(v):
                out = []
                for fib in E_all:
                    acc = F.zero
                    for t in fib:
                        if not F.is_zero(L_full[t]) and not F.is_zero(v[t]):
                            acc = F.add(acc, F.mul(L_full[t], v[t]))
                    out.append(acc)
                return out

            GJ = [agg(v) for v in qzcol]
            GS = [agg(v) for v in S_basis]
            GH = [agg(h) for h in Hlam_vecs]
            dim_GJ = core.mat_rank(GJ, len(E_all), F) if E_all else 0
            dim_GS = core.mat_rank(GS, len(E_all), F) if E_all else 0
            dim_GH = core.mat_rank(GH, len(E_all), F) if (E_all and GH) else 0

            # Moments M_3(j) = L(x^3 j) and M_xc(j) = L(x c j) on J
            M3_row, Mxc_row = [], []
            for jv in qzcol:
                m3 = F.zero
                mxc = F.zero
                for t in nz_supp:
                    lt = L_full[t]
                    xv = x_vec[t]
                    x3 = F.mul(F.mul(xv, xv), xv)
                    m3 = F.add(m3, F.mul(lt, F.mul(x3, jv[t])))
                    mxc = F.add(mxc, F.mul(lt, F.mul(F.mul(xv, c_lam[t]), jv[t])))
                M3_row.append(m3)
                Mxc_row.append(mxc)
            rk_M = core.mat_rank([M3_row, Mxc_row], m, F)

            l_bch_nz = False
            for h in Hlam_vecs:
                acc = F.zero
                for t in nz_supp:
                    acc = F.add(acc, F.mul(L_full[t], F.mul(b[0][t], F.mul(c_lam[t], h[t]))))
                if not F.is_zero(acc):
                    l_bch_nz = True
                    break

            dual_info.update({
                "supp_L_om_fibers": len(E_om_fibs),
                "supp_L_y_fibers": len(E_y_fibs),
                "supp_L_raw_span": raw_span_dim(alphas, nz_supp, F),
                "supp_L_rank_AT": rk_AT_E,
                "dim_G_J": dim_GJ,
                "dim_G_S": dim_GS,
                "rank_M3_Mxc": rk_M,
                "L_bch_nonzero": l_bch_nz,
                "G_Hlam_dim": dim_GH,
            })

        return {
            "tag": tag_name,
            "n_om_summands": len(om_set),
            "n_y_summands": len(y_on_line),
            "b_om": b_om,
            "b_y": b_y,
            "N_fibers": N_fib,
            "raw_span_om": span_om,
            "raw_span_all": span_all,
            "rank_AT": rk_AT,
            "dim_U_set": dim_U_set,
            "rho_rel_rank": rho_rel_rank,
            "coupling_ranks": coupling_ranks,
            "coupling_sum": coupling_sum,
            "dual": dual_info,
        }

    # Analyze the exceptional block(s) with delta_B >= 1
    exc_blocks = [blk for blk in blocks if blk["delta_B"] >= 1]
    exc_line = None
    if exc_blocks:
        blk = exc_blocks[0]
        if blk["collinear"] and blk["fp5_deg"] == 0:
            exc_line = analyze_line_geometry(blk["summands"], blk["rho_fp5"], "exc_block_grad0")
            # Also check the full plane V_0 containing this block (if more Omega-summands lie in V_0)
            rho0 = blk["rho_fp5"]
            all_om_v0 = [
                t for t in Omega
                if F.is_zero(F.add(F.add(F.mul(rho0[0], alphas[t][0][0]), F.mul(rho0[1], alphas[t][1][0])),
                                   F.mul(rho0[2], alphas[t][2][0])))
                and F.is_zero(F.add(F.add(F.mul(rho0[0], alphas[t][0][1]), F.mul(rho0[1], alphas[t][1][1])),
                                    F.mul(rho0[2], alphas[t][2][1])))
            ]
            if len(all_om_v0) > len(blk["summands"]):
                exc_line["full_plane_V0"] = analyze_line_geometry(all_om_v0, rho0, "full_plane_V0")

    # Also find the longest Grad-0 plane V_0 overall (even if delta_B == 0 or block != V_0)
    planes = find_grad0_planes(alphas, F)
    best_grad0_line = None
    for pl in planes[:5]:
        lg = analyze_line_geometry(pl["om_idxs"], pl["rho"], "grad0_plane")
        if best_grad0_line is None or (lg["rank_AT"], lg["N_fibers"], lg["b_om"]) > (
            best_grad0_line["rank_AT"], best_grad0_line["N_fibers"], best_grad0_line["b_om"]
        ):
            best_grad0_line = lg

    # Determine exact obstruction when d = d_Om = 1, g = d_Y = 0, t_lam = 0
    obstruction = []
    if base_res["d"] == 1 and base_res["d_Om"] == 1 and base_res["g"] == 0 and base_res["d_Y"] == 0:
        if base_res["t_lam"] >= 1:
            obstruction.append("ACTIVE_COUNTEREXAMPLE_t_lam>=1")
        else:
            if base_res["dim_Hlam"] == 0:
                obstruction.append("H_lam=0")
            if not exc_blocks:
                obstruction.append("no_delta_B=1_block(M_Om_stabilizer_invariant)")
            else:
                b0 = exc_blocks[0]
                if not b0["collinear"]:
                    obstruction.append(f"exc_block_non_collinear(b_B={b0['b_B']})")
                else:
                    if b0["fp5_deg"] == 1:
                        obstruction.append("FP5_deg=1(excluded_by_IT4)")
                    if b0["tau_B"] == 0:
                        obstruction.append("tau_B=0(M_B=F^B)")
                    if b0["b_B"] < 3:
                        obstruction.append(f"b_B={b0['b_B']}<3(FP3/FP4)")
                    if b0["b0_affine"]:
                        obstruction.append("b0_affine_on_B(FP4)")
                    if exc_line is not None:
                        if exc_line["raw_span_all"] < 4:
                            obstruction.append(f"raw_span={exc_line['raw_span_all']}<4(IT7)")
                        if exc_line["rank_AT"] < 7:
                            obstruction.append(f"rank_AT={exc_line['rank_AT']}<7(AT7)")
                        if b0["size_B"] == 3 and b0["b_B"] == 3 and exc_line["coupling_sum"] is not None:
                            if exc_line["dim_U_set"] > 0:
                                obstruction.append(f"U_B={exc_line['dim_U_set']}>0(IT9)")
                            if exc_line["coupling_sum"] < 5:
                                obstruction.append(f"IT14_coupling_sum={exc_line['coupling_sum']}<5")
                        dl = exc_line["dual"]
                        if not dl["has_L_on_Om"]:
                            obstruction.append("no_dual_L_supported_on_line")
                        else:
                            if dl["supp_L_raw_span"] < 4:
                                obstruction.append(f"supp_L_raw_span={dl['supp_L_raw_span']}<4(IT7)")
                            if dl["supp_L_rank_AT"] < 7:
                                obstruction.append(f"supp_L_rank_AT={dl['supp_L_rank_AT']}<7(AT7)")
                            if dl["rank_M3_Mxc"] < 2:
                                obstruction.append(f"rank(M3,Mxc)={dl['rank_M3_Mxc']}<2(AT3.1)")
                            if dl["dim_G_S"] < 5:
                                obstruction.append(f"dim_G(S)={dl['dim_G_S']}<5(IT13)")
                            if base_res["dim_Hlam"] > 0 and dl["G_Hlam_dim"] == 0:
                                obstruction.append("G(H_lam)=0_on_line")
                            elif base_res["dim_Hlam"] > 0 and not dl["L_bch_nonzero"]:
                                obstruction.append("L(b0*c*h)=0_for_all_h_in_Hlam(AT3)")

    return {
        "core": base_res,
        "blocks": blocks,
        "exc_blocks": exc_blocks,
        "exc_line": exc_line,
        "best_grad0_line": best_grad0_line,
        "obstruction": obstruction,
    }


def format_diag_summary(label, diag):
    r = diag["core"]
    eb = diag["exc_blocks"][0] if diag["exc_blocks"] else None
    el = diag["exc_line"]
    bl = diag["best_grad0_line"]
    nf = "none"
    if eb is not None:
        if not eb["collinear"]:
            nf = f"non-col(bB={eb['b_B']},|B|={eb['size_B']})"
        else:
            nf = f"Grad{eb['fp5_deg']}(bB={eb['b_B']},|B|={eb['size_B']},tau={eb['tau_B']})"
    if el is not None:
        line_str = (f"exc[Om={el['b_om']}({el['n_om_summands']}),Y={el['b_y']}({el['n_y_summands']}),"
                    f"sp={el['raw_span_all']},AT={el['rank_AT']},L_AT={el['dual']['supp_L_rank_AT']},"
                    f"IT14={el['coupling_sum']}]")
    elif bl is not None:
        line_str = (f"maxV0[Om={bl['b_om']}({bl['n_om_summands']}),Y={bl['b_y']}({bl['n_y_summands']}),"
                    f"sp={bl['raw_span_all']},AT={bl['rank_AT']},L_AT={bl['dual']['supp_L_rank_AT']}]")
    else:
        line_str = "no_grad0"
    obs_str = ";".join(diag["obstruction"]) if diag["obstruction"] else "-"
    return (
        f"{label:32s} | {r['field']:8s} | m={r['m']:2d} r={r['r']:2d} | "
        f"g={r['g']} d={r['d']}(O={r['d_Om']},Y={r['d_Y']}) H={r['dim_Hlam']} tL={r['t_lam']} | "
        f"NF={nf:22s} | {line_str:48s} | {obs_str}"
    )


if __name__ == "__main__":
    # Self-test on HK(3,2,3) over F_5^4, F_7^4, F_10007, F_{2^12} and known Char-2 d_Om=1 profiles
    flips = importlib.import_module("antigravity-kurzverfahren-flips")
    F5_4 = core.GF5_4Field()
    F7_4 = GF7_4Field()
    F2_12 = core.GF2ExtField(12, 0x1053)
    F10007 = core.PrimeField(10007)

    for name, Fcur in [("HK F_5^4", F5_4), ("HK F_7^4", F7_4), ("HK F_10007", F10007), ("HK F_2^12", F2_12)]:
        alg = core.build_hk_323(Fcur)
        d = analyze_exceptional_line(*alg, Fcur, random.Random(42))
        print(format_diag_summary(name, d))
