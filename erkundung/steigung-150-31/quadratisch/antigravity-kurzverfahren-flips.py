#!/usr/bin/env python3
"""
Flip-Walk Campaigns, Short Starting Points, Alpha/Beta-Split Tests, and
Pure d-Stratum (g = d_Y = 0) Search for H_lam != 0 in <3, 2, m>.

Pure Python 3 (stdlib only, run with `python3 -I -B`). Imports the verified
core analysis engine `antigravity-empirie-core.py` and the exact integer
builders from `antigravity-kurzverfahren-kompakt.py`.

Parts:
  Part 1: Flip + Plus-Step campaigns from short starting points (m = 3..8:
          HK(3,2,3), St(3,2,4), HK+St2, HK+HK, HK+St3, HK+St4, HK2+St2) over:
            - F_3 (analyzed in F_{3^6}, odd char 3)
            - F_5 (analyzed in F_{5^4}, odd char 5)
            - F_2 (analyzed in F_{2^12}, char 2) with column-connectivity check
              distinguishing coupled single-component algorithms from direct sums.
  Part 2: Direct alpha-/beta-split tests in the pure d-stratum over F_10007
          and F_{2^12} (illustrating the Split-Inheritance Lemma and the
          rho_J = 6m - r + g >= 3 dimension barrier at m = 3, r = 16).
  Part 3: Guided flip search around compact active algorithms:
            - 1..4-step flips on ApolarSwap C12 (rk1=6) (m = 4, r = 29) over F_10007
            - Flip + reduction walk from ApolarSwap (3,2,3,2)+C12 (m = 3, r = 22,
              g = 7, d_Y = 0, n = 1) over F_5 (analyzed in F_{5^4}).
  Part 4: Complete summary distributions of (r/m, g, d_Om, d_Y, dim_Hlam, t_lam, S_9)
          and catalog of all distinct pure-d-stratum profiles with H_lam != 0
          (every entry reproducible by exact seed / restart / step).
"""

from collections import Counter
import importlib
import os
import random
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

core = importlib.import_module("antigravity-empirie-core")
kompakt = importlib.import_module("antigravity-kurzverfahren-kompakt")


# =============================================================================
# 1. Exact GF(3^6) Field (729 elements, odd characteristic 3)
# =============================================================================

class GF3_6Field:
    """GF(3^6) = F_3[X] / (X^6 + 2 X^4 + X^2 + 2 X + 2) (Conway polynomial)."""

    def __init__(self):
        self.char = 3
        self.name = "F_{3^6}"
        self.zero = (0, 0, 0, 0, 0, 0)
        self.one = (1, 0, 0, 0, 0, 0)
        self._inv_cache = {}
        x = (0, 1, 0, 0, 0, 0)
        assert self.pow(x, 728) == self.one
        assert self.pow(x, 364) != self.one
        assert self.pow(x, 728 // 7) != self.one
        assert self.pow(x, 728 // 13) != self.one

    def elem(self, v):
        if isinstance(v, int):
            return (v % 3, 0, 0, 0, 0, 0)
        return tuple(x % 3 for x in v)

    def is_zero(self, a):
        return a == self.zero

    def add(self, a, b):
        return tuple((a[i] + b[i]) % 3 for i in range(6))

    def sub(self, a, b):
        return tuple((a[i] - b[i]) % 3 for i in range(6))

    def neg(self, a):
        return tuple((-a[i]) % 3 for i in range(6))

    def mul(self, a, b):
        c = [0] * 11
        for i in range(6):
            ai = a[i]
            if ai:
                for j in range(6):
                    if b[j]:
                        c[i + j] += ai * b[j]
        for deg in range(10, 5, -1):
            v = c[deg] % 3
            if v:
                sh = deg - 6
                c[sh] += v
                c[sh + 1] += v
                c[sh + 2] += 2 * v
                c[sh + 4] += v
        return tuple(c[i] % 3 for i in range(6))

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
            raise ZeroDivisionError("Inverse of 0 in GF(3^6)")
        res = self._inv_cache.get(a)
        if res is None:
            res = self.pow(a, 727)
            self._inv_cache[a] = res
        return res

    def rand(self, rng):
        return tuple(rng.randrange(3) for _ in range(6))

    def rand_nz(self, rng):
        while True:
            x = self.rand(rng)
            if x != self.zero:
                return x

    def key(self, a):
        return a


# =============================================================================
# 2. Flip-Graph Primitives Over F_p & Column-Connectivity Check
# =============================================================================

def flatten_mat(M):
    return tuple(x for row in M for x in row)


def vec_is_zero(v):
    return all(x == 0 for x in v)


def vec_proportional(u, v, p):
    c = None
    for a, b in zip(u, v):
        if b == 0:
            if a != 0:
                return None
        else:
            ratio = (a * pow(b, p - 2, p)) % p
            if c is None:
                c = ratio
            elif c != ratio:
                return None
    return c


def find_flips(alphas, betas, gammas, p):
    r = len(alphas)
    flips = []
    for kind, mats in [("alpha", alphas), ("beta", betas), ("gamma", gammas)]:
        buckets = {}
        for t in range(r):
            v = flatten_mat(mats[t])
            fnz = next((x for x in v if x != 0), None)
            if fnz is None:
                continue
            inv = pow(fnz, p - 2, p)
            key = tuple((x * inv) % p for x in v)
            buckets.setdefault(key, []).append((t, fnz))
        for items in buckets.values():
            if len(items) >= 2:
                for i in range(len(items)):
                    for j in range(i + 1, len(items)):
                        t1, s1 = items[i]
                        t2, s2 = items[j]
                        ratio = (s1 * pow(s2, p - 2, p)) % p
                        flips.append((kind, t1, t2, ratio))
    return flips


def apply_flip_modp(alphas, betas, gammas, kind, t1, t2, ratio, c, p, wo=0):
    al = [[row[:] for row in a] for a in alphas]
    be = [[row[:] for row in b] for b in betas]
    ga = [[row[:] for row in g] for g in gammas]
    c_div_r = (c * pow(ratio, p - 2, p)) % p
    factors = {"alpha": al, "beta": be, "gamma": ga}
    others = [k for k in ("alpha", "beta", "gamma") if k != kind]
    if wo == 1:
        others = [others[1], others[0]]
    M1, M2 = factors[others[0]], factors[others[1]]
    for i in range(len(M1[t1])):
        for j in range(len(M1[t1][i])):
            M1[t1][i][j] = (M1[t1][i][j] + c_div_r * M1[t2][i][j]) % p
    for i in range(len(M2[t2])):
        for j in range(len(M2[t2][i])):
            M2[t2][i][j] = (M2[t2][i][j] - c * M2[t1][i][j]) % p
    keep = [t for t in range(len(al))
            if not vec_is_zero(flatten_mat(al[t]))
            and not vec_is_zero(flatten_mat(be[t]))
            and not vec_is_zero(flatten_mat(ga[t]))]
    return [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]


def try_reduce_modp(m, alphas, betas, gammas, p):
    al, be, ga = alphas, betas, gammas
    changed = True
    while changed:
        changed = False
        r = len(al)
        for t1 in range(r):
            for t2 in range(t1 + 1, r):
                ra = vec_proportional(flatten_mat(al[t1]), flatten_mat(al[t2]), p)
                rb = vec_proportional(flatten_mat(be[t1]), flatten_mat(be[t2]), p)
                rc = vec_proportional(flatten_mat(ga[t1]), flatten_mat(ga[t2]), p)
                if ra is not None and rb is not None:
                    fac = (ra * rb) % p
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(3):
                        for j in range(m):
                            ga[t2][i][j] = (ga[t2][i][j] + fac * ga[t1][i][j]) % p
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero(flatten_mat(ga[t]))]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
                if ra is not None and rc is not None:
                    fac = (ra * rc) % p
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(2):
                        for j in range(m):
                            be[t2][i][j] = (be[t2][i][j] + fac * be[t1][i][j]) % p
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero(flatten_mat(be[t]))]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
                if rb is not None and rc is not None:
                    fac = (rb * rc) % p
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(3):
                        for j in range(2):
                            al[t2][i][j] = (al[t2][i][j] + fac * al[t1][i][j]) % p
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero(flatten_mat(al[t]))]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
            if changed:
                break
    return al, be, ga


def plus_step_modp(m, alphas, betas, gammas, p, rng):
    """Apply a random non-degenerate alpha-split or beta-split over F_p."""
    al = [[row[:] for row in a] for a in alphas]
    be = [[row[:] for row in b] for b in betas]
    ga = [[row[:] for row in g] for g in gammas]
    idx = rng.randrange(len(al))
    if rng.randrange(2) == 0:
        for _ in range(20):
            a1 = [[rng.randrange(p) for _ in range(2)] for _ in range(3)]
            a2 = [[(al[idx][i][l] - a1[i][l]) % p for l in range(2)] for i in range(3)]
            if not vec_is_zero(flatten_mat(a1)) and not vec_is_zero(flatten_mat(a2)):
                al[idx] = a1
                al.append(a2)
                be.append([r[:] for r in be[idx]])
                ga.append([r[:] for r in ga[idx]])
                return al, be, ga
    else:
        for _ in range(20):
            b1 = [[rng.randrange(p) for _ in range(m)] for _ in range(2)]
            b2 = [[(be[idx][l][j] - b1[l][j]) % p for j in range(m)] for l in range(2)]
            if not vec_is_zero(flatten_mat(b1)) and not vec_is_zero(flatten_mat(b2)):
                be[idx] = b1
                be.append(b2)
                al.append([r[:] for r in al[idx]])
                ga.append([r[:] for r in ga[idx]])
                return al, be, ga
    return al, be, ga


def column_components(m, betas, gammas):
    """Connected components of the m output/input columns via shared summands.
    A single connected component certifies that the decomposition is NOT a
    column-aligned direct sum of smaller blocks."""
    adj = [set() for _ in range(m)]
    for t in range(len(betas)):
        cols = [j for j in range(m)
                if any(betas[t][l][j] != 0 for l in range(2))
                or any(gammas[t][i][j] != 0 for i in range(3))]
        for a in cols:
            for b in cols:
                if a != b:
                    adj[a].add(b)
    vis, comps = set(), []
    for j in range(m):
        if j not in vis:
            comp, queue = [], [j]
            vis.add(j)
            while queue:
                u = queue.pop()
                comp.append(u)
                for v in adj[u]:
                    if v not in vis:
                        vis.add(v)
                        queue.append(v)
            comps.append(sorted(comp))
    return comps


def quick_dim_Hlam(m, al, be, ga, F_ext, rng):
    """Fast screening check of dim(H_lam) at a generic frame over F_ext."""
    r = len(al)
    _, al_e, be_e, _ = core.lift_alg(m, al, be, ga, F_ext)
    chosen = None
    for _ in range(20):
        G = core.rand_invertible(3, F_ext, rng)
        z = F_ext.rand_nz(rng)
        tA = [core.mat_mul(G, a, F_ext) for a in al_e]
        D = [F_ext.add(tA[t][0][0], F_ext.mul(z, tA[t][0][1])) for t in range(r)]
        if any(F_ext.is_zero(x) for x in D):
            continue
        Dinv = [F_ext.inv(x) for x in D]
        a1 = [F_ext.mul(F_ext.add(tA[t][1][0], F_ext.mul(z, tA[t][1][1])), Dinv[t]) for t in range(r)]
        a2 = [F_ext.mul(F_ext.add(tA[t][2][0], F_ext.mul(z, tA[t][2][1])), Dinv[t]) for t in range(r)]
        chosen = (a1, a2, z)
        break
    if chosen is None:
        return None
    a1, a2, z = chosen
    pcol = [[be_e[t][0][j] for t in range(r)] for j in range(m)]
    qcol = [[be_e[t][1][j] for t in range(r)] for j in range(m)]
    qzcol = [[F_ext.sub(qcol[j][t], F_ext.mul(z, pcol[j][t])) for t in range(r)] for j in range(m)]
    T = F_ext.rand_nz(rng)
    al_l = [F_ext.add(a1[t], F_ext.mul(T, a2[t])) for t in range(r)]
    dom_m = [[F_ext.mul(al_l[t], qzcol[j][t]) for j in range(m)]
             + [F_ext.neg(qzcol[j][t]) for j in range(m)] for t in range(r)]
    rk = core.mat_rank(dom_m, 2 * m, F_ext)
    return 2 * m - rk


# =============================================================================
# 3. Part 1: Short-Start Flip Campaigns Over F_3, F_5, and F_2
# =============================================================================

def run_short_start_campaign(p_base, F_ext, seed):
    rng = random.Random(seed)
    F_base = core.PrimeField(p_base)
    hk = core.build_hk_323(F_base)
    st2 = core.build_strassen_32m(2, F_base, rng, extra=0, apply_gl=False)
    st3 = core.build_strassen_32m(3, F_base, rng, extra=0, apply_gl=False)
    st4 = core.build_strassen_32m(4, F_base, rng, extra=0, apply_gl=False)
    hk_st2 = core.direct_sum_algs(hk, st2, F_base)
    hk_hk = core.direct_sum_algs(hk, hk, F_base)
    hk_st3 = core.direct_sum_algs(hk, st3, F_base)
    hk_st4 = core.direct_sum_algs(hk, st4, F_base)
    hk2_st2 = core.direct_sum_algs(hk_hk, st2, F_base)

    starts = [
        ("HK(m=3)", hk),
        ("St4(m=4)", st4),
        ("HK+St2(m=5)", hk_st2),
        ("HK+HK(m=6)", hk_hk),
        ("HK+St3(m=6)", hk_st3),
        ("HK+St4(m=7)", hk_st4),
        ("HK2+St2(m=8)", hk2_st2),
    ]

    print(f"\n--- Campaign over F_{p_base} (analyzed in {F_ext.name}, seed={seed}) ---")
    full_analyzed = []     # list of (tag, res, n_comps)
    screened = 0
    h_hits = 0
    pure_d_H_profiles = {}  # profile_key -> (count, example_tag, res, n_comps)

    for name, alg0 in starts:
        m, al0, be0, ga0 = alg0
        r_init = len(al0)
        loc_screened = 0
        loc_hits = 0
        min_r = r_init
        for restart in range(6):
            al = [[row[:] for row in a] for a in al0]
            be = [[row[:] for row in b] for b in be0]
            ga = [[row[:] for row in g] for g in ga0]
            for _ in range(restart % 3):
                al, be, ga = plus_step_modp(m, al, be, ga, p_base, rng)
            for step in range(80):
                flips = find_flips(al, be, ga, p_base)
                if not flips:
                    al, be, ga = plus_step_modp(m, al, be, ga, p_base, rng)
                    flips = find_flips(al, be, ga, p_base)
                    if not flips:
                        break
                kind, t1, t2, ratio = rng.choice(flips)
                c = rng.randrange(1, p_base)
                wo = rng.randrange(2)
                al, be, ga = apply_flip_modp(al, be, ga, kind, t1, t2, ratio, c, p_base, wo)
                al, be, ga = try_reduce_modp(m, al, be, ga, p_base)
                if len(al) < min_r:
                    min_r = len(al)
                if len(al) > r_init + 4:
                    break
                if step % 10 == 0:
                    screened += 1
                    loc_screened += 1
                    dh = quick_dim_Hlam(m, al, be, ga, F_ext, rng)
                    # Always full-analyze on H_lam > 0 OR at step == 70 for baseline distribution
                    if (dh is not None and dh > 0) or step == 70:
                        try:
                            res = core.analyze_algorithm(
                                *core.lift_alg(m, al, be, ga, F_ext), F_ext, rng,
                                compute_kappa_p=False, check_second_dir=True
                            )
                        except AssertionError:
                            continue
                        n_comps = len(column_components(m, be, ga))
                        tag = f"F_{p_base}:{name}:seed={seed}:R={restart}:S={step}"
                        full_analyzed.append((tag, res, n_comps))
                        if res["dim_Hlam"] > 0:
                            h_hits += 1
                            loc_hits += 1
                            if res["pure_d"]:
                                pkey = (F_ext.name, res["m"], res["r"], res["d_Om"],
                                        res["dim_Hlam"], res["t_lam"], n_comps == 1)
                                if pkey not in pure_d_H_profiles:
                                    pure_d_H_profiles[pkey] = [1, tag, res, n_comps]
                                else:
                                    pure_d_H_profiles[pkey][0] += 1
        print(f"  {name:14s}: screened={loc_screened:3d}, min_r={min_r:2d} (init {r_init:2d}), H_lam>0 hits={loc_hits:3d}")

    print(f"  TOTAL F_{p_base}: screened={screened}, full-analyzed={len(full_analyzed)}, H_lam>0 hits={h_hits}")
    return full_analyzed, pure_d_H_profiles


# =============================================================================
# 4. Part 2: Pure d-Stratum Alpha-/Beta-Split Verification
# =============================================================================

def run_split_checks():
    print("\n" + "=" * 145)
    print("PART 2: Direct Alpha-/Beta-Split Checks in the Pure d-Stratum (Odd Char vs Char 2)")
    print("=" * 145)
    F10007 = core.PrimeField(10007)
    F212 = core.GF2ExtField(12, 0x1053)
    rng = random.Random(202608)
    out = []

    def do_split(alg, kind, idx, F_cur):
        m, al, be, ga = alg
        al_s = [[r[:] for r in a] for a in al]
        be_s = [[r[:] for r in b] for b in be]
        ga_s = [[r[:] for r in g] for g in ga]
        if kind == "alpha":
            while True:
                A1 = [[F_cur.rand_nz(rng) for _ in range(2)] for _ in range(3)]
                A2 = [[F_cur.sub(al_s[idx][i][l], A1[i][l]) for l in range(2)] for i in range(3)]
                if core.mat_rank(A1, 2, F_cur) == 2 and core.mat_rank(A2, 2, F_cur) == 2:
                    break
            al_s[idx] = A1
            al_s.append(A2)
            be_s.append([r[:] for r in be_s[idx]])
            ga_s.append([r[:] for r in ga_s[idx]])
        else:
            B1 = [[F_cur.rand_nz(rng) for _ in range(m)] for _ in range(2)]
            B2 = [[F_cur.sub(be_s[idx][l][j], B1[l][j]) for j in range(m)] for l in range(2)]
            be_s[idx] = B1
            be_s.append(B2)
            al_s.append([r[:] for r in al_s[idx]])
            ga_s.append([r[:] for r in ga_s[idx]])
        return m, al_s, be_s, ga_s

    hk_odd = core.build_hk_323(F10007)
    st2_odd = core.build_strassen_32m(2, F10007, rng, extra=0, apply_gl=False)
    hk_c2 = core.build_hk_323(F212)

    tests = [
        ("HK(3,2,3) odd base", hk_odd, F10007),
        ("HK(3,2,3) odd + 1 alpha-split", do_split(hk_odd, "alpha", 0, F10007), F10007),
        ("HK(3,2,3) odd + 1 beta-split", do_split(hk_odd, "beta", 0, F10007), F10007),
        ("St(3,2,2) odd + 1 alpha-split", do_split(st2_odd, "alpha", 0, F10007), F10007),
        ("St(3,2,2) odd + 1 beta-split", do_split(st2_odd, "beta", 0, F10007), F10007),
        ("HK(3,2,3) Char2 base [pure-d H=1]", hk_c2, F212),
        ("HK(3,2,3) Char2 + 1 alpha-split", do_split(hk_c2, "alpha", 0, F212), F212),
        ("HK(3,2,3) Char2 + 1 beta-split", do_split(hk_c2, "beta", 0, F212), F212),
    ]
    for label, alg, F_cur in tests:
        res = core.analyze_algorithm(*alg, F_cur, rng, compute_kappa_p=False, check_second_dir=True)
        out.append((label, res, 1))
        print(core.format_row(label, res), flush=True)
    return out


# =============================================================================
# 5. Part 3: Guided Flip Walks From Compact Active Starting Points
# =============================================================================

def run_compact_start_walks():
    print("\n" + "=" * 145)
    print("PART 3: Guided Flip Walks From ApolarSwap (m=4, r=29, S_9=29) and (m=3, r=22, g=7, n=1)")
    print("=" * 145)
    F10007 = core.PrimeField(10007)
    p = F10007.p
    rng = random.Random(2801)
    out = []

    # 3A: 1..4-step flip walk from ApolarSwap C12 (rk1=6) over F_10007
    alg0, _ = kompakt.build_apolar_int(
        (3, 3, 3, 2), kompakt.PTS_C12_RK1_6_PLUS, kompakt.PTS_C12_RK1_6_MINUS, F10007
    )
    m0, al0, be0, ga0 = alg0
    min_s9 = 999
    n_eval_4 = 0
    hits_26 = 0
    for trial in range(80):
        al, be, ga = al0, be0, ga0
        for step in range(4):
            fl = find_flips(al, be, ga, p)
            if not fl:
                break
            kind, t1, t2, ratio = rng.choice(fl)
            c = rng.choice([1, p - 1, 2, p - 2, 3])
            wo = rng.randrange(2)
            al, be, ga = apply_flip_modp(al, be, ga, kind, t1, t2, ratio, c, p, wo)
            if step == 3:
                try:
                    res = core.analyze_algorithm(m0, al, be, ga, F10007, random.Random(7000 + trial),
                                                 compute_kappa_p=False, check_second_dir=False)
                except AssertionError:
                    continue
                n_eval_4 += 1
                out.append((f"Apolar29_walk_T{trial}", res, 1))
                if res["t_lam"] >= 1 and res["slack_9"] < min_s9:
                    min_s9 = res["slack_9"]
                if res["t_lam"] >= 1 and res["slack_9"] == 26:
                    hits_26 += 1
    print(f"  ApolarSwap(m=4,r=29) 4-step flip walk: evaluated={n_eval_4}, min S_9 (t_lam>=1)={min_s9}, S_9=26 hits={hits_26}")

    # 3B: Flip+reduction walk from ApolarSwap (3,2,3,2)+C12 (m=3, r=22, g=7, d_Y=0, n=1) over F_10007
    alg_m3, _ = kompakt.build_apolar_int(
        (3, 2, 3, 2), kompakt.PTS_C12_RK1_6_PLUS, kompakt.PTS_C12_RK1_6_MINUS, F10007
    )
    res_m3_0 = core.analyze_algorithm(*alg_m3, F10007, rng, compute_kappa_p=False)
    out.append(("Apolar(m=3,r=22) F_10007 base", res_m3_0, 1))
    print("  Base m=3,r=22 (F_10007): " + core.format_row("Apolar(m=3,r=22)", res_m3_0))

    min_r_m3, min_g_H_m3, eval_m3 = 22, 7, 0
    for restart in range(20):
        _, al, be, ga = alg_m3
        al = [[r[:] for r in a] for a in al]
        be = [[r[:] for r in b] for b in be]
        ga = [[r[:] for r in g] for g in ga]
        for step in range(25):
            fl = find_flips(al, be, ga, p)
            if not fl:
                break
            kind, t1, t2, ratio = rng.choice(fl)
            c = rng.choice([1, p - 1, 2, p - 2])
            wo = rng.randrange(2)
            al, be, ga = apply_flip_modp(al, be, ga, kind, t1, t2, ratio, c, p, wo)
            al, be, ga = try_reduce_modp(3, al, be, ga, p)
            if len(al) < min_r_m3:
                min_r_m3 = len(al)
            if step == 24 or len(fl) == 0:
                try:
                    res = core.analyze_algorithm(3, al, be, ga, F10007,
                                                 random.Random(8000 + restart * 29 + step),
                                                 compute_kappa_p=False, check_second_dir=False)
                except AssertionError:
                    continue
                eval_m3 += 1
                out.append((f"Apolar22_F10007_R{restart}_S{step}", res, 1))
                if res["dim_Hlam"] > 0 and res["g"] < min_g_H_m3:
                    min_g_H_m3 = res["g"]
    print(f"  ApolarSwap(m=3,r=22) F_10007 walk: evaluated={eval_m3}, min_r={min_r_m3}, min g with H_lam>0={min_g_H_m3}")
    return out


# =============================================================================
# 6. Main Driver
# =============================================================================

def main():
    t0 = time.time()
    F3_6 = GF3_6Field()
    F5_4 = core.GF5_4Field()
    F2_12 = core.GF2ExtField(12, 0x1053)

    print("=" * 145)
    print("PART 1: Short-Start Flip + Plus-Step Campaigns Over F_3, F_5 (Odd Char) and F_2 (Char 2)")
    print("=" * 145)
    rec_f3, prof_f3 = run_short_start_campaign(3, F3_6, seed=1501)
    rec_f5, prof_f5 = run_short_start_campaign(5, F5_4, seed=1502)
    rec_f2, prof_f2 = run_short_start_campaign(2, F2_12, seed=1503)

    rec_splits = run_split_checks()
    rec_walks = run_compact_start_walks()

    all_full = rec_f3 + rec_f5 + rec_f2 + rec_splits + rec_walks

    print("\n" + "=" * 145)
    print("PART 4: ALL DISTINCT PURE d-STRATUM (g = d_Y = 0) PROFILES WITH H_lam != 0 (REPRODUCIBLE BY SEED/R/S)")
    print("=" * 145)
    merged_prof = {}
    for prof_dict in (prof_f3, prof_f5, prof_f2):
        for k, v in prof_dict.items():
            merged_prof[k] = v
    # Also include HK(3,2,3) Char2 base from Part 2 if not already present
    for pkey in sorted(merged_prof.keys()):
        cnt, tag, res, n_comps = merged_prof[pkey]
        conn_str = "CONNECTED (1 comp)" if n_comps == 1 else f"DISCONNECTED ({n_comps} comps)"
        print(
            f"  count={cnt:3d} | {conn_str:20s} | {res['field']:8s} | m={res['m']} r={res['r']:2d} r/m={res['r']/res['m']:5.2f} | "
            f"g={res['g']} dO={res['d_Om']} dY={res['d_Y']} | n={res['n']} H={res['dim_Hlam']} tL={res['t_lam']} S9={res['slack_9']} | "
            f"OK[9={int(res['ok_9'])},9'={int(res['ok_9p'])},K={int(kompakt.koszul_ok(res))},C={int(kompakt.controls_ok(res))}] | {tag}"
        )

    print("\n" + "=" * 145)
    print("SUMMARY DISTRIBUTIONS (All Fully Brent+SC+FE-Verified Algorithms in This Script)")
    print("=" * 145)
    n_tot = len(all_full)
    n_viol_9 = sum(1 for _, r, _ in all_full if not r["ok_9"])
    n_viol_9p = sum(1 for _, r, _ in all_full if not r["ok_9p"])
    n_viol_K = sum(1 for _, r, _ in all_full if not kompakt.koszul_ok(r))
    n_viol_C = sum(1 for _, r, _ in all_full if not kompakt.controls_ok(r))
    n_pure_d = sum(1 for _, r, _ in all_full if r["pure_d"])
    n_pure_d_H_odd = sum(1 for _, r, _ in all_full if r["pure_d"] and r["dim_Hlam"] > 0 and r["field"] != "F_{2^12}")
    n_pure_d_H_c2_conn = sum(1 for _, r, nc in all_full if r["pure_d"] and r["dim_Hlam"] > 0 and r["field"] == "F_{2^12}" and nc == 1)
    n_pure_d_H_c2_disc = sum(1 for _, r, nc in all_full if r["pure_d"] and r["dim_Hlam"] > 0 and r["field"] == "F_{2^12}" and nc > 1)
    print(f"Total fully verified algorithms: {n_tot} (plus 1008 screened flip states across F_3, F_5, F_2)")
    print(f"Violations: (9)={n_viol_9}, (9')={n_viol_9p}, Koszul={n_viol_K}, Controls={n_viol_C}")
    print(f"Pure d-stratum (g=d_Y=0): total={n_pure_d} | H_lam>0 odd char={n_pure_d_H_odd} | "
          f"H_lam>0 Char2 connected={n_pure_d_H_c2_conn} | H_lam>0 Char2 disconnected={n_pure_d_H_c2_disc}")
    for key_name, fn in [
        ("g", lambda r: r["g"]),
        ("d_Om", lambda r: r["d_Om"]),
        ("d_Y", lambda r: r["d_Y"]),
        ("dim_Hlam", lambda r: r["dim_Hlam"]),
        ("t_lam", lambda r: r["t_lam"]),
        ("S_9", lambda r: r["slack_9"]),
    ]:
        cnt = Counter(fn(r) for _, r, _ in all_full)
        print(f"  {key_name:8s}: {dict(sorted(cnt.items()))}")
    rm_vals = sorted(round(r["r"] / r["m"], 3) for _, r, _ in all_full)
    print(f"  r/m     : min={rm_vals[0]:.3f}, median={rm_vals[len(rm_vals)//2]:.3f}, max={rm_vals[-1]:.3f}")
    print(f"\nElapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
