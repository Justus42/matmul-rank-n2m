#!/usr/bin/env python3
"""
Compute Block 2: Characteristic-2 Control & Guided Flip/Plus-Step Campaign
Over F_2 and F_4 (Analyzed in F_{2^12}) Targeting Coupled Algorithms with
  d = d_Omega = 1,  g = d_Y = 0,  dim H_lambda >= 1
and a Long FP5 Grad-0 Ausnahmegerade (IT7 = 4, rank(AT) = 7, supp_L_rank_AT, G(H_lam)).

Pure Python 3 stdlib (`python3 -I -B`), importing `antigravity-empirie-core.py`,
`antigravity-ausnahmegerade-diag.py`, and `antigravity-ausnahmegerade-block1-handbau.py`.

Key mathematical motivation:
  - All theorems AT1-AT9 and IT1-IT14 are characteristic-free.
  - Over F_2 alone, |P^1(F_2)| = 3 caps b_Y <= 3 on any Grad-0 line V_0.
  - Over F_4 = {0, 1, w, w^2} embedded inside F_{2^12}, |P^1(F_4)| = 5 and
    |PGL_2(F_4)| = 60, allowing 3 Omega + 5 Y and >=4 Omega + 3..5 Y on V_0
    while preserving HK(3,2,3)'s characteristic-2 H_lambda != 0 structure!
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
flips_mod = importlib.import_module("antigravity-kurzverfahren-flips")
diag = importlib.import_module("antigravity-ausnahmegerade-diag")
block1 = importlib.import_module("antigravity-ausnahmegerade-block1-handbau")


# =============================================================================
# 1. Exact GF(4) Subfield Inside GF(2^12) and Field-Generic Flip Primitives
# =============================================================================

class GF4SubfieldIn2_12:
    """Exact GF(4) = {0, 1, w, w^2} represented directly by its canonical elements
    inside GF(2^12) (mod 0x1053), so lifting to GF(2^12) is the identity map!"""

    def __init__(self, F212):
        self.F212 = F212
        self.char = 2
        self.name = "F_4"
        self.zero = 0
        self.one = 1
        # Find an element of multiplicative order 3 in F_{2^12}^* (4095 / 3 = 1365)
        w = None
        for cand in range(2, 4096):
            cand_w = F212.pow(cand, 1365)
            if cand_w not in (0, 1):
                w = cand_w
                break
        assert w is not None
        w2 = F212.mul(w, w)
        assert F212.mul(w, w2) == 1
        assert F212.add(1, F212.add(w, w2)) == 0
        self.w = w
        self.w2 = w2
        self.elems = [0, 1, w, w2]
        self.nz_elems = [1, w, w2]

    def elem(self, v):
        if v in self.elems:
            return v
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
        return self.F212.mul(a, b)

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("Inverse of 0 in GF(4)")
        return self.F212.inv(a)

    def rand(self, rng):
        return rng.choice(self.elems)

    def rand_nz(self, rng):
        return rng.choice(self.nz_elems)

    def key(self, a):
        return a


def flatten_mat(M):
    return tuple(x for row in M for x in row)


def vec_is_zero_F(v, F):
    return all(F.is_zero(x) for x in v)


def vec_proportional_F(u, v, F):
    c = None
    for a, b in zip(u, v):
        if F.is_zero(b):
            if not F.is_zero(a):
                return None
        else:
            ratio = F.mul(a, F.inv(b))
            if c is None:
                c = ratio
            elif c != ratio:
                return None
    return c


def find_flips_F(alphas, betas, gammas, F):
    r = len(alphas)
    flips = []
    for kind, mats in [("alpha", alphas), ("beta", betas), ("gamma", gammas)]:
        buckets = {}
        for t in range(r):
            v = flatten_mat(mats[t])
            fnz = next((x for x in v if not F.is_zero(x)), None)
            if fnz is None:
                continue
            inv = F.inv(fnz)
            key = tuple(F.key(F.mul(x, inv)) for x in v)
            buckets.setdefault(key, []).append((t, fnz))
        for items in buckets.values():
            if len(items) >= 2:
                for i in range(len(items)):
                    for j in range(i + 1, len(items)):
                        t1, s1 = items[i]
                        t2, s2 = items[j]
                        ratio = F.mul(s1, F.inv(s2))
                        flips.append((kind, t1, t2, ratio))
    return flips


def apply_flip_F(alphas, betas, gammas, kind, t1, t2, ratio, c, F, wo=0):
    al = [[row[:] for row in a] for a in alphas]
    be = [[row[:] for row in b] for b in betas]
    ga = [[row[:] for row in g] for g in gammas]
    c_div_r = F.mul(c, F.inv(ratio))
    factors = {"alpha": al, "beta": be, "gamma": ga}
    others = [k for k in ("alpha", "beta", "gamma") if k != kind]
    if wo == 1:
        others = [others[1], others[0]]
    M1, M2 = factors[others[0]], factors[others[1]]
    for i in range(len(M1[t1])):
        for j in range(len(M1[t1][i])):
            M1[t1][i][j] = F.add(M1[t1][i][j], F.mul(c_div_r, M1[t2][i][j]))
    for i in range(len(M2[t2])):
        for j in range(len(M2[t2][i])):
            M2[t2][i][j] = F.sub(M2[t2][i][j], F.mul(c, M2[t1][i][j]))
    keep = [
        t for t in range(len(al))
        if not vec_is_zero_F(flatten_mat(al[t]), F)
        and not vec_is_zero_F(flatten_mat(be[t]), F)
        and not vec_is_zero_F(flatten_mat(ga[t]), F)
    ]
    return [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]


def try_reduce_F(m, alphas, betas, gammas, F):
    al, be, ga = alphas, betas, gammas
    changed = True
    while changed:
        changed = False
        r = len(al)
        for t1 in range(r):
            for t2 in range(t1 + 1, r):
                ra = vec_proportional_F(flatten_mat(al[t1]), flatten_mat(al[t2]), F)
                rb = vec_proportional_F(flatten_mat(be[t1]), flatten_mat(be[t2]), F)
                rc = vec_proportional_F(flatten_mat(ga[t1]), flatten_mat(ga[t2]), F)
                if ra is not None and rb is not None:
                    fac = F.mul(ra, rb)
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(3):
                        for j in range(m):
                            ga[t2][i][j] = F.add(ga[t2][i][j], F.mul(fac, ga[t1][i][j]))
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero_F(flatten_mat(ga[t]), F)]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
                if ra is not None and rc is not None:
                    fac = F.mul(ra, rc)
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(2):
                        for j in range(m):
                            be[t2][i][j] = F.add(be[t2][i][j], F.mul(fac, be[t1][i][j]))
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero_F(flatten_mat(be[t]), F)]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
                if rb is not None and rc is not None:
                    fac = F.mul(rb, rc)
                    al = [[row[:] for row in a] for a in al]
                    be = [[row[:] for row in b] for b in be]
                    ga = [[row[:] for row in g] for g in ga]
                    for i in range(3):
                        for j in range(2):
                            al[t2][i][j] = F.add(al[t2][i][j], F.mul(fac, al[t1][i][j]))
                    keep = [t for t in range(r) if t != t1 and not vec_is_zero_F(flatten_mat(al[t]), F)]
                    al, be, ga = [al[t] for t in keep], [be[t] for t in keep], [ga[t] for t in keep]
                    changed = True
                    break
            if changed:
                break
    return al, be, ga


def plus_step_F(m, alphas, betas, gammas, F, rng, prefer_v0=True):
    """Apply a random non-degenerate alpha-split (preferring V_0 summands) or beta-split."""
    al = [[row[:] for row in a] for a in alphas]
    be = [[row[:] for row in b] for b in betas]
    ga = [[row[:] for row in g] for g in gammas]
    v0_idxs = [t for t in range(len(al)) if F.is_zero(al[t][2][0]) and F.is_zero(al[t][2][1])]
    if prefer_v0 and v0_idxs and rng.random() < 0.7:
        idx = rng.choice(v0_idxs)
    else:
        idx = rng.randrange(len(al))
    if rng.randrange(2) == 0:
        in_v0 = F.is_zero(al[idx][2][0]) and F.is_zero(al[idx][2][1])
        for _ in range(25):
            if in_v0 and prefer_v0:
                a1 = [[F.rand(rng), F.rand(rng)], [F.rand(rng), F.rand(rng)], [F.zero, F.zero]]
            else:
                a1 = [[F.rand(rng) for _ in range(2)] for _ in range(3)]
            a2 = [[F.sub(al[idx][i][l], a1[i][l]) for l in range(2)] for i in range(3)]
            if not vec_is_zero_F(flatten_mat(a1), F) and not vec_is_zero_F(flatten_mat(a2), F):
                al[idx] = a1
                al.append(a2)
                be.append([r[:] for r in be[idx]])
                ga.append([r[:] for r in ga[idx]])
                return al, be, ga
    else:
        for _ in range(25):
            b1 = [[F.rand(rng) for _ in range(m)] for _ in range(2)]
            b2 = [[F.sub(be[idx][l][j], b1[l][j]) for j in range(m)] for l in range(2)]
            if not vec_is_zero_F(flatten_mat(b1), F) and not vec_is_zero_F(flatten_mat(b2), F):
                be[idx] = b1
                be.append(b2)
                al.append([r[:] for r in al[idx]])
                ga.append([r[:] for r in ga[idx]])
                return al, be, ga
    return al, be, ga


def fast_v0_stats_F(alphas, F):
    """Fast pre-filter counting distinct Omega and Y fibers on the plane V_0 (row 2 = 0)
    plus raw span dimension (IT7)."""
    om_f, y_f = set(), set()
    v0_idxs = []
    for t, a in enumerate(alphas):
        if not (F.is_zero(a[2][0]) and F.is_zero(a[2][1])):
            continue
        v0_idxs.append(t)
        a00, a01, a10, a11 = a[0][0], a[0][1], a[1][0], a[1][1]
        det = F.sub(F.mul(a00, a11), F.mul(a01, a10))
        if not F.is_zero(det):
            tup = (a00, a01, a10, a11)
            fnz = next(x for x in tup if not F.is_zero(x))
            inv = F.inv(fnz)
            om_f.add(tuple(F.key(F.mul(x, inv)) for x in tup))
        else:
            u0, u1 = (a00, a10) if not (F.is_zero(a00) and F.is_zero(a10)) else (a01, a11)
            inv = F.inv(u0 if not F.is_zero(u0) else u1)
            y_f.add((F.key(F.mul(u0, inv)), F.key(F.mul(u1, inv))))
    sp = diag.raw_span_dim(alphas, v0_idxs, F) if v0_idxs else 0
    return len(om_f), len(y_f), sp


# =============================================================================
# 2. Campaign Runner
# =============================================================================

def run_char2_campaign(F_base, F212, seed, n_restarts=18, n_steps=80):
    rng = random.Random(seed)
    hk = core.build_hk_323(F_base)
    st2 = core.build_strassen_32m(2, F_base, rng, extra=0, apply_gl=False)
    hk_st2 = core.direct_sum_algs(hk, st2, F_base)
    hk_hk = core.direct_sum_algs(hk, hk, F_base)

    starts = [
        ("HK(m=3)", hk),
        ("HK+St2(m=5)", hk_st2),
        ("HK+HK(m=6)", hk_hk),
    ]
    if F_base.name == "F_4":
        om4_hk = block1.build_4om_coupled_k_hk(1, F_base, seed=2026, extra_ycol=False)
        # Add rotated Y-column with the two F_4-directions (1, w) and (1, w^2) -> 5 distinct Y-fibers in V_0!
        P_f4 = [[F_base.one, F_base.one], [F_base.w, F_base.w2]]
        ycol_f4 = block1.add_row2_sb(*block1.make_221_y_col(P_f4, F_base), F_base)
        om4_hk_y = core.direct_sum_algs(om4_hk, ycol_f4, F_base)
        starts.append(("4Om+HK(m=4)", om4_hk))
        starts.append(("4Om+HK+Y(m=5)", om4_hk_y))

    print(f"\n--- Char-2 Guided Campaign over {F_base.name} (analyzed in {F212.name}, seed={seed}) ---", flush=True)
    screened = 0
    analyzed = 0
    hits_profile = 0
    hits_AT7 = 0
    hits_GH_nz = 0
    hits_tlam = 0
    distinct_catalog = {}  # key -> (count, tag, diag)

    for sname, alg0 in starts:
        m, al0, be0, ga0 = alg0
        r_init = len(al0)
        loc_prof = 0
        loc_at7 = 0
        loc_max_at = 0
        loc_max_lat = 0
        for restart in range(n_restarts):
            al = [[r[:] for r in a] for a in al0]
            be = [[r[:] for r in b] for b in be0]
            ga = [[r[:] for r in g] for g in ga0]
            # Optional plus-steps in V_0 on some restarts to cross flip barriers
            if restart % 3 == 1:
                al, be, ga = plus_step_F(m, al, be, ga, F_base, rng, prefer_v0=True)
            elif restart % 3 == 2:
                al, be, ga = plus_step_F(m, al, be, ga, F_base, rng, prefer_v0=True)
                al, be, ga = plus_step_F(m, al, be, ga, F_base, rng, prefer_v0=True)

            for step in range(n_steps):
                fl = find_flips_F(al, be, ga, F_base)
                if not fl:
                    al, be, ga = plus_step_F(m, al, be, ga, F_base, rng, prefer_v0=True)
                    fl = find_flips_F(al, be, ga, F_base)
                    if not fl:
                        break
                # Bias 65% toward flips involving V_0 summands or beta/gamma flips (which change alpha!)
                v0_fl = [
                    f for f in fl
                    if (F_base.is_zero(al[f[1]][2][0]) and F_base.is_zero(al[f[1]][2][1]))
                    and (F_base.is_zero(al[f[2]][2][0]) and F_base.is_zero(al[f[2]][2][1]))
                ]
                if v0_fl and rng.random() < 0.65:
                    kind, t1, t2, ratio = rng.choice(v0_fl)
                else:
                    kind, t1, t2, ratio = rng.choice(fl)
                c = F_base.rand_nz(rng)
                wo = rng.randrange(2)
                al, be, ga = apply_flip_F(al, be, ga, kind, t1, t2, ratio, c, F_base, wo)
                al, be, ga = try_reduce_F(m, al, be, ga, F_base)
                if len(al) > r_init + 4:
                    break

                if step % 8 == 7 or step == n_steps - 1:
                    screened += 1
                    if len(al) > 6 * m - 2:
                        continue
                    # Lift to F212 (identity for F_4!)
                    al_e = al if F_base.name == "F_4" else [[[F212.elem(x) for x in r] for r in a] for a in al]
                    be_e = be if F_base.name == "F_4" else [[[F212.elem(x) for x in r] for r in b] for b in be]
                    ga_e = ga if F_base.name == "F_4" else [[[F212.elem(x) for x in r] for r in g] for g in ga]
                    dh = flips_mod.quick_dim_Hlam(m, al_e, be_e, ga_e, F212, rng)
                    if dh is None or dh == 0:
                        continue
                    analyzed += 1
                    try:
                        d = diag.analyze_exceptional_line(
                            m, al_e, be_e, ga_e, F212, random.Random(70000 + restart * 100 + step),
                            check_brent_flag=False, check_second_dir=False
                        )
                    except AssertionError:
                        continue
                    cr = d["core"]
                    if cr["g"] == 0 and cr["d"] == 1 and cr["d_Om"] == 1 and cr["d_Y"] == 0 and cr["dim_Hlam"] >= 1:
                        hits_profile += 1
                        loc_prof += 1
                        n_comps = len(flips_mod.column_components(m, be, ga))
                        el = d["exc_line"]
                        bl = d["best_grad0_line"]
                        eb = d["exc_blocks"][0] if d["exc_blocks"] else None
                        at_rk = el["rank_AT"] if el else (bl["rank_AT"] if bl else 0)
                        lat_rk = el["dual"]["supp_L_rank_AT"] if el else 0
                        gh_dim = el["dual"]["G_Hlam_dim"] if el else 0
                        if at_rk > loc_max_at:
                            loc_max_at = at_rk
                        if lat_rk > loc_max_lat:
                            loc_max_lat = lat_rk
                        if el is not None and el["rank_AT"] == 7:
                            hits_AT7 += 1
                            loc_at7 += 1
                        if gh_dim > 0:
                            hits_GH_nz += 1
                        if cr["t_lam"] >= 1:
                            hits_tlam += 1
                        key = (
                            F_base.name, m, len(al), n_comps == 1, cr["dim_Hlam"], cr["t_lam"],
                            eb["fp5_deg"] if (eb and eb["collinear"]) else -1,
                            eb["b_B"] if eb else 0, eb["size_B"] if eb else 0,
                            el["b_y"] if el else (bl["b_y"] if bl else 0),
                            at_rk, lat_rk, gh_dim,
                        )
                        tag = f"block2:{F_base.name}:{sname}:seed={seed}:R={restart}:S={step}"
                        if key not in distinct_catalog:
                            # Verify Brent on every newly recorded distinct profile!
                            ok, msg = core.verify_brent(m, al, be, ga, F_base)
                            assert ok, f"Brent failed for {tag}: {msg}"
                            distinct_catalog[key] = [1, tag, d, n_comps]
                            if (el is not None and el["rank_AT"] >= 6) or gh_dim > 0 or cr["t_lam"] >= 1:
                                print(f"  [HIT comps={n_comps}] " + diag.format_diag_summary(tag, d), flush=True)
                        else:
                            distinct_catalog[key][0] += 1
        print(
            f"  {sname:15s}: profile_hits={loc_prof:3d}, exc_AT7={loc_at7:3d}, "
            f"max_AT={loc_max_at}, max_L_AT={loc_max_lat}",
            flush=True,
        )

    print(
        f"  TOTAL {F_base.name}: screened={screened}, full_analyzed={analyzed}, "
        f"profile(d=dO=1,g=dY=0,H>=1)={hits_profile}, exc_AT7={hits_AT7}, "
        f"G(H_lam)>0={hits_GH_nz}, t_lam>=1={hits_tlam}",
        flush=True,
    )
    return distinct_catalog


def main():
    t0 = time.time()
    F2 = core.PrimeField(2)
    F212 = core.GF2ExtField(12, 0x1053)
    F4 = GF4SubfieldIn2_12(F212)

    print("=" * 165)
    print("COMPUTE BLOCK 2: CHAR-2 GUIDED CAMPAIGN (F_2 & F_4 -> F_{2^12}) FOR d=d_Om=1, g=d_Y=0, H_lam>=1 + LONG GRAD-0 LINE")
    print("=" * 165)

    cat_f2 = run_char2_campaign(F2, F212, seed=2401, n_restarts=15, n_steps=70)
    cat_f4 = run_char2_campaign(F4, F212, seed=2402, n_restarts=18, n_steps=80)

    print("\n" + "=" * 165)
    print("CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0, dim H_lam >= 1) PROFILES FOUND IN BLOCK 2")
    print("=" * 165)
    merged = {}
    merged.update(cat_f2)
    merged.update(cat_f4)
    for key in sorted(merged.keys(), key=lambda k: (-k[5], -k[10], -k[11], -k[12], k[1], k[2])):
        cnt, tag, d, n_comps = merged[key]
        print(f"  cnt={cnt:3d} [comps={n_comps}] " + diag.format_diag_summary(tag, d))

    print(f"\nBlock 2 complete: distinct_profiles={len(merged)}, elapsed={time.time()-t0:.2f}s")


if __name__ == "__main__":
    main()
