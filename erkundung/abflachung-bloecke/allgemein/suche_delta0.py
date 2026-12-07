"""Search and completion-span tests for Delta_A = 0 (exact rank-2 cores).

1. Exhaustive extension test of all 30 dim W_0 = 11 cores (m=6, F_2) into m=7
   checking for any ell = 8 = m + 1 exact core.
2. Low-dim-F beam / randomized backtracking search for ell = m + 1 exact cores
   at m = 6 (F_3, F_10007) and m = 7, 8 (F_2, F_3, F_10007).
3. Completion-span tests on non-HK71 exact cores with ell = m (m = 4..8 across
   F_2, F_3, F_10007) to check whether dim_adm < 4m ever occurs at Delta_A = 0.
"""

import ast
import random
import sys
import time
from collections import Counter
from itertools import combinations, product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import span_engine as se


# ---------------------------------------------------------------------------
# Fast F_2 bitmask exact-core compatibility test (for m = 6, 7, 8)
# ---------------------------------------------------------------------------

def mat_to_masks_A(A):
    return tuple(sum((A[r][c] & 1) << r for r in range(3)) for c in range(2))


def mat_to_masks_B(B, m):
    return tuple(sum((B[r][c] & 1) << c for c in range(m)) for r in range(2))


def forms_f2(a, b, m):
    return tuple(
        (r if x & 1 else 0) ^ (r << m if x & 2 else 0) ^ (r << (2 * m) if x & 4 else 0)
        for x in a
        for r in b
    )


def reduce_vec_f2(v, pivs):
    while v:
        b = v.bit_length() - 1
        if b in pivs:
            v ^= pivs[b]
        else:
            return v
    return 0


def add_pivs_f2(pivs, vecs):
    res = dict(pivs)
    for v in vecs:
        while v:
            b = v.bit_length() - 1
            if b in res:
                v ^= res[b]
            else:
                res[b] = v
                break
    return res


def compatible_f2(block_forms):
    k = len(block_forms)
    for t in range(k):
        pivs = {}
        for u in range(k):
            if u == t:
                continue
            pivs = add_pivs_f2(pivs, block_forms[u])
        res = [reduce_vec_f2(r, pivs) for r in block_forms[t]]
        or_all = res[0] | res[1] | res[2] | res[3]
        cols = []
        while or_all:
            lsb = or_all & -or_all
            or_all ^= lsb
            c = (
                (1 if res[0] & lsb else 0)
                | ((1 if res[1] & lsb else 0) << 1)
                | ((1 if res[2] & lsb else 0) << 2)
                | ((1 if res[3] & lsb else 0) << 3)
            )
            cols.append(c)
        ok = False
        for c in cols:
            a, b, cc, d = c & 1, (c >> 1) & 1, (c >> 2) & 1, (c >> 3) & 1
            if (a & d) ^ (b & cc):
                ok = True
                break
        if not ok:
            cols_u = list(set(cols))
            for i1 in range(len(cols_u)):
                c1 = cols_u[i1]
                a, b, cc, d = c1 & 1, (c1 >> 1) & 1, (c1 >> 2) & 1, (c1 >> 3) & 1
                for i2 in range(i1 + 1, len(cols_u)):
                    c2 = cols_u[i2]
                    e, f, g, h = c2 & 1, (c2 >> 1) & 1, (c2 >> 2) & 1, (c2 >> 3) & 1
                    if (a & h) ^ (d & e) ^ (b & g) ^ (cc & f):
                        ok = True
                        break
                if ok:
                    break
        if not ok:
            return False
    return True


def test_w0_11_extensions_m7_f2():
    """Exhaustively check all 30 dim W_0=11 m=6 cores embedded in m=7 for ell=8 extensions."""
    t0 = time.monotonic()
    w0_path = Path(__file__).resolve().parent / "w0_m6_f2.txt"
    lines = w0_path.read_text().splitlines()
    cores = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("dim W_0=11"):
            cores.append([ast.literal_eval(lines[i + 1 + k]) for k in range(6)])
            i += 7
        else:
            i += 1

    p3 = [(a, b) for a in range(1, 8) for b in range(a + 1, 8) if (a ^ b) > b]
    p7 = [(a, b) for a in range(1, 128) for b in range(a + 1, 128) if (a ^ b) > b]
    assert len(p3) == 7 and len(p7) == 2667

    # Precompute all 18,669 4-tuples of bitmasks once
    all_f = [forms_f2(a, b, 7) for a in p3 for b in p7]

    # Note: for an 8th block to exist in 3*7=21 dims, stage 7 MUST have dim F <= 20!
    stage7_dim_hist = Counter()
    stage7_le20 = 0
    stage8_hits = 0
    tested_stage8 = 0

    for c_idx, blocks in enumerate(cores):
        base6 = [forms_f2(mat_to_masks_A(blk[0]), mat_to_masks_B(blk[1], 6), 7) for blk in blocks]
        base_pivs = {}
        for f in base6:
            base_pivs = add_pivs_f2(base_pivs, f)
        assert len(base_pivs) == 17
        ext7 = []
        for f7 in all_f:
            # Fast check: count how many of the 4 vectors of f7 are independent of base_pivs
            p_new = add_pivs_f2(base_pivs, f7)
            d7 = len(p_new)
            if d7 <= 20:
                if compatible_f2(base6 + [f7]):
                    stage7_dim_hist[d7] += 1
                    stage7_le20 += 1
                    ext7.append((d7, f7, p_new))
        # For every dim F <= 20 survivor at stage 7, compute F_7^perp (dim 1 if d7==20!)
        # An 8th block f8 MUST have an invertible evaluation on F_7^perp!
        for d7, f7, p7_pivs in ext7:
            # Extract nullspace basis of p7_pivs in 21 bits
            free_bits = [b for b in range(21) if b not in p7_pivs]
            c8_basis = []
            for fb in free_bits:
                vec = 1 << fb
                for pb, prow in sorted(p7_pivs.items()):
                    if (prow & vec).bit_count() & 1:
                        vec |= (1 << pb)
                c8_basis.append(vec)
            # Fast filter over all 18,669 candidates
            for f8 in all_f:
                if len(c8_basis) == 1:
                    c8 = c8_basis[0]
                    e0 = (f8[0] & c8).bit_count() & 1
                    e1 = (f8[1] & c8).bit_count() & 1
                    e2 = (f8[2] & c8).bit_count() & 1
                    e3 = (f8[3] & c8).bit_count() & 1
                    if ((e0 & e3) ^ (e1 & e2)) == 0:
                        continue
                tested_stage8 += 1
                if compatible_f2(base6 + [f7, f8]):
                    stage8_hits += 1
        if (c_idx + 1) % 10 == 0:
            print(f"  Fortschritt m=7 F_2: {c_idx+1}/30 Kerne, ext7(<=20)={stage7_le20}, stufe8_filter={tested_stage8}, treffer={stage8_hits} ({time.monotonic()-t0:.1f}s)", flush=True)
    print(
        f"[m=7, F_2] Alle 30 dim W_0=11 Kerne (dim F=17) -> Stufe 7 (dim F<=20): "
        f"{stage7_le20} vertraeglich ({dict(sorted(stage7_dim_hist.items()))}); "
        f"Stufe 8 nach C_8-Filter getestet: {tested_stage8}, Treffer ell=8: {stage8_hits} ({time.monotonic()-t0:.2f}s)",
        flush=True,
    )
    return stage8_hits


# ---------------------------------------------------------------------------
# General F_p compatibility check & randomized low-dim-F beam search
# ---------------------------------------------------------------------------

def block_forms_fp(A_cols, B_rows, m, p):
    # A_cols: two length-3 vectors; B_rows: two length-m vectors
    return [
        [(a[h] * b[k]) % p for h in range(3) for k in range(m)]
        for a in A_cols
        for b in B_rows
    ]


def compatible_fp(blocks, m, p):
    k = len(blocks)
    w = 3 * m
    for t in range(k):
        foreign = [row for u in range(k) if u != t for row in blocks[u]]
        mat, pivs = se.rref(foreign, w, p)
        # Reduce each of the 4 own rows against mat
        residues = []
        for row in blocks[t]:
            r = row[:]
            for ri, pc in enumerate(pivs):
                f = r[pc]
                if f:
                    pr = mat[ri]
                    r = [(r[j] - f * pr[j]) % p for j in range(w)]
            residues.append(r)
        # Collect nonzero columns (length 4)
        vecs = [v for v in zip(*residues) if any(v)]
        ok = False
        for a, b, c, d in vecs:
            if (a * d - b * c) % p != 0:
                ok = True
                break
        if not ok:
            # Check determinant polar form on pairs
            for (a, b, c, d), (e, f, g, h) in combinations(vecs[:40], 2):
                if (a * h + d * e - b * g - c * f) % p != 0:
                    ok = True
                    break
        if not ok:
            return False
    return True


def random_plane(dim, p, rng, sparse_pool=None):
    while True:
        if sparse_pool is not None and rng.random() < 0.7:
            v1 = rng.choice(sparse_pool)
            v2 = rng.choice(sparse_pool)
        else:
            v1 = [rng.randrange(p) for _ in range(dim)]
            v2 = [rng.randrange(p) for _ in range(dim)]
        if any(v1) and any(v2) and se.rank_mod([v1, v2], dim, p) == 2:
            return (v1, v2)


def beam_search_delta0(m, p, beam_width=25, cand_per_parent=120, seed=42):
    """Low-dim-F beam search for exact (Delta_A=0) cores up to ell = m + 1."""
    t0 = time.monotonic()
    rng = random.Random(seed)
    # Build sparse pool of vectors (weight 1 and 2, plus some weight 3) to encourage low dim W_0
    pool_m = []
    for i in range(m):
        v = [0] * m
        v[i] = 1
        pool_m.append(v)
    for i, j in combinations(range(m), 2):
        for s in (1, p - 1) if p > 2 else (1,):
            v = [0] * m
            v[i] = 1
            v[j] = s
            pool_m.append(v)
    pool_3 = []
    for i in range(3):
        v = [0] * 3
        v[i] = 1
        pool_3.append(v)
    for i, j in combinations(range(3), 2):
        for s in (1, p - 1) if p > 2 else (1,):
            v = [0] * 3
            v[i] = 1
            v[j] = s
            pool_3.append(v)
    pool_3.append([1, 1, 1])
    if p > 2:
        pool_3.extend([[1, 1, p - 1], [1, p - 1, 1], [p - 1, 1, 1]])

    # Start with standard first block (e0, e1) x (f0, f1)
    first_A = ([1, 0, 0], [0, 1, 0])
    first_B = ([1] + [0] * (m - 1), [0, 1] + [0] * (m - 2))
    first_forms = block_forms_fp(first_A, first_B, m, p)
    beam = [([(first_A, first_B)], [first_forms], 4)]

    max_stage_reached = 1
    min_w0_by_stage = {1: 3}
    ell_m_samples = []
    ell_m1_hits = []

    for stage in range(2, m + 2):
        next_cands = []
        seen_sigs = set()
        for pairs, forms_list, dim_f in beam:
            # Base echelon for fast dim check
            base_rows = [r for blk in forms_list for r in blk]
            base_mat, base_pivs = se.rref(base_rows, 3 * m, p)
            base_dim = len(base_pivs)
            for _ in range(cand_per_parent):
                A_c = random_plane(3, p, rng, pool_3)
                B_c = random_plane(m, p, rng, pool_m)
                f_c = block_forms_fp(A_c, B_c, m, p)
                # Fast dim F check: cannot exceed 3*m, and for stage <= m, want dim F <= 3m - (m+1 - stage)
                # Actually, allow any dim F <= 3m - (m + 1 - stage) to still leave room for ell = m+1!
                # Wait: also allow dim F <= 3m at stage == m to collect ell=m samples!
                new_dim = se.rank_mod(base_mat + f_c, 3 * m, p)
                if new_dim == base_dim:
                    continue  # M_u cannot be independent of W_0 if dim F didn't grow
                if stage < m and new_dim > 3 * m - (m + 1 - stage):
                    continue
                if compatible_fp(forms_list + [f_c], m, p):
                    sig = (new_dim, tuple(tuple(r) for r in f_c[:2]))
                    if sig in seen_sigs:
                        continue
                    seen_sigs.add(sig)
                    next_cands.append((new_dim, pairs + [(A_c, B_c)], forms_list + [f_c]))
        if not next_cands:
            break
        max_stage_reached = stage
        # Sort by smallest dim F (minimizing dim W_0 = dim F - stage)
        next_cands.sort(key=lambda x: x[0])
        min_w0_by_stage[stage] = next_cands[0][0] - stage
        beam = [(pr, fl, df) for df, pr, fl in next_cands[:beam_width]]
        if stage == m:
            ell_m_samples = beam[:5]
        if stage == m + 1:
            ell_m1_hits = beam[:5]

    print(
        f"[Beam Delta=0] m={m}, F_{p:<5d}: max_ell={max_stage_reached}/{m+1}, "
        f"min_dim_W0_by_stage={min_w0_by_stage}, hits(ell=m+1)={len(ell_m1_hits)} ({time.monotonic()-t0:.2f}s)",
        flush=True,
    )
    return ell_m_samples, ell_m1_hits


def solve_exact_core_from_planes(m, pairs, p):
    """Given compatible (A_cols, B_rows) pairs, solve for C_t and normalize A_t so B_u C_t A_u = delta_{tu} I_2."""
    ell = len(pairs)
    As, Bs, Cs = [], [], []
    rng = random.Random(77)
    for t in range(ell):
        eqs = []
        for u in range(ell):
            if u == t:
                continue
            A_c, B_r = pairs[u]
            for a in A_c:
                for b in B_r:
                    eqs.append([(a[h] * b[k]) % p for k in range(m) for h in range(3)])
        ns = se.nullspace(eqs, 3 * m, p)
        A_raw = [[pairs[t][0][j][h] for j in range(2)] for h in range(3)]
        B_t = [list(r) for r in pairs[t][1]]
        found = None
        for vec in ns:
            C = [[vec[k * 3 + h] for h in range(3)] for k in range(m)]
            M = se.matmul(se.matmul(B_t, C, p), A_raw, p)
            detM = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
            if detM != 0:
                found = (C, M, detM)
                break
        if found is None:
            for _ in range(50):
                cs = [rng.randrange(p) for _ in range(len(ns))]
                vec = [sum(cs[r] * ns[r][idx] for r in range(len(ns))) % p for idx in range(3 * m)]
                C = [[vec[k * 3 + h] for h in range(3)] for k in range(m)]
                M = se.matmul(se.matmul(B_t, C, p), A_raw, p)
                detM = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % p
                if detM != 0:
                    found = (C, M, detM)
                    break
        assert found is not None
        C, M, detM = found
        idM = se.mod_inv(detM, p)
        Mi = [[(M[1][1] * idM) % p, (-M[0][1] * idM) % p], [(-M[1][0] * idM) % p, (M[0][0] * idM) % p]]
        As.append(se.matmul(A_raw, Mi, p))
        Bs.append(B_t)
        Cs.append(C)
    se.verify_core(m, 0, As, Bs, Cs, [[[], []] for _ in range(ell)], [[] for _ in range(ell)], p)
    return As, Bs, Cs


def main():
    t0 = time.monotonic()
    print("=== TEIL 1: Erschoepfende m=7-Erweiterung aller 30 dim W_0=11 Kerne (m=6, F_2) ===")
    test_w0_11_extensions_m7_f2()

    print("\n=== TEIL 2: Low-dim-F Beam-Suche nach Delta_A=0, ell=m+1 (m=6,7,8; F_2, F_3, F_10007) ===")
    targets = [
        (6, 3), (6, 10007),
        (7, 2), (7, 3), (7, 10007),
        (8, 2), (8, 3), (8, 10007),
    ]
    ell_m_span_results = []
    for m, p in targets:
        samples_m, hits_m1 = beam_search_delta0(m, p, beam_width=20, cand_per_parent=120, seed=100 * m + p)
        if hits_m1:
            print(f"  TREFFER ell=m+1 bei m={m}, F_{p}! Pruefe Ergaenzungsspann...")
            for pairs, _, df in hits_m1[:2]:
                As, Bs, Cs = solve_exact_core_from_planes(m, pairs, p)
                res = se.compute_completion_span(m, 0, As, Bs, Cs, [[[], []] for _ in range(m + 1)], [[] for _ in range(m + 1)], p)
                print(f"    dim F={df}: {res}")
        if samples_m:
            # Check completion span of sampled non-HK71 exact cores at ell = m!
            spans = []
            for pairs, _, df in samples_m[:3]:
                As, Bs, Cs = solve_exact_core_from_planes(m, pairs, p)
                res = se.compute_completion_span(m, 0, As, Bs, Cs, [[[], []] for _ in range(m)], [[] for _ in range(m)], p)
                spans.append((df - m, res["dim_R0"], res["dim_col"], res["dim_adm"], res["req"]))
            ell_m_span_results.append((m, p, spans))

    print("\n=== TEIL 3: Ergaenzungsspann fuer nicht-HK71 exakte Kerne (Delta_A=0, ell=m) ===")
    for m, p, spans in ell_m_span_results:
        print(f"  m={m}, F_{p:<5d}: (dim_W0, dim_R0, dim_col, dim_adm, req) = {spans}")
    print(f"Gesamtlaufzeit: {time.monotonic() - t0:.2f} s")


if __name__ == "__main__":
    main()
