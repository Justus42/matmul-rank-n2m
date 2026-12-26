"""Verification script for the saturation rigidity theorem and g=10 boundary check.

Checks:
1. All 3,505 inactive models in chatgpt-14-3-h5-saettigung/ref/inactive.jsonl
   against the hypotheses and conclusion of the saturation rigidity theorem.
2. Exhaustive finite-geometry checks for the structural lemmas (affine plane
   cancellation for k0=k1=2, corner-point f1 collision for k0=2,k1=3,k=0,
   the K_{2,3} k=1 witness showing k=1 needs S', and Subcases (i)/(ii) for
   m_rel=9, k=1).
3. Concrete g=10, b=24, j=14, h=5, k=0 models satisfying K4, f1<=1, direct
   pure tensors, exact D-tilde factorization, and Lemma S on all group subsets.
4. Intentionally falsified counter-test (--false): drops f1<=1 in Lemma 3(a),
   shows the s=4 affine-plane configuration achieves full cross-rank 4 with
   nonzero h, prints FALSE_COUNTERTEST_DETECTED, and exits with code 1.
"""

from collections import Counter
import itertools
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
INACTIVE_PATH = HERE.parent / "chatgpt-14-3-h5-saettigung" / "ref" / "inactive.jsonl"


def basis(vecs):
    """Return an F2 row-echelon basis (descending pivots) of vecs."""
    b = []
    for v in vecs:
        for x in b:
            v = min(v, v ^ x)
        if v:
            b.append(v)
            b.sort(reverse=True)
    return b


def rank(vecs):
    return len(basis(vecs))


def span_vals(b):
    out = {0}
    for v in b:
        out |= {x ^ v for x in out}
    return out


def tens(p, v, dim):
    """Encode p tensor v in F2^3 tensor F2^dim as an integer."""
    out = 0
    for bit in range(3):
        if (p >> bit) & 1:
            out |= v << (bit * dim)
    return out


def nullspace_vectors(cols):
    """Return a basis of {u in F2^n : sum_i u_i cols[i] == 0} as bitmasks."""
    # Map each bit position in cols to a row bitmask over 0..n-1.
    rows = {}
    for i, c in enumerate(cols):
        bit = 0
        while c:
            if c & 1:
                rows[bit] = rows.get(bit, 0) ^ (1 << i)
            c >>= 1
            bit += 1
    piv = {}
    for r in rows.values():
        while r:
            msb = r.bit_length() - 1
            if msb in piv:
                r ^= piv[msb]
            else:
                piv[msb] = r
                break
    n = len(cols)
    free = [i for i in range(n) if i not in piv]
    ns = []
    for f in free:
        vec = 1 << f
        for msb in sorted(piv):
            # Set pivot bit msb iff piv[msb] has odd overlap with vec so far.
            if (piv[msb] & vec).bit_count() & 1:
                vec |= 1 << msb
        assert all((r & vec).bit_count() % 2 == 0 for r in piv.values())
        ns.append(vec)
    return ns


def check_inactive_models():
    """Verify hypotheses and conclusion of the theorem on all 3,505 models."""
    if not INACTIVE_PATH.exists():
        raise FileNotFoundError(f"Missing reference file: {INACTIVE_PATH}")
    hist = Counter()
    total = 0
    with INACTIVE_PATH.open() as f:
        for line in f:
            m_rel, triples, d_dim, nus, k, ab, bcs, wcs, j, dc = json.loads(line)
            assert len(triples) == 11
            assert m_rel in (9, 10, 11)
            assert k in (0, 1)
            dim_x = 3 * d_dim + k
            groups = [[] for _ in range(21)]
            gr_cols = []
            two_col_cols = [[], [], []]
            cross = []
            rights = []
            for i, (p0, p1, p2) in enumerate(triples):
                assert p0 and p1 and p2 and (p0 ^ p1 == p2)
                x, y = ab[2 * i], ab[2 * i + 1]
                z = x ^ y
                assert x and y and z, "Zero right endpoint violates K4"
                nu = nus[i]
                assert nu != 0, "Zero nu violates k<=1"
                # Check alignment E(rho) = l tensor nu (low 3*d_dim bits).
                mask = (1 << (3 * d_dim)) - 1
                assert (x & mask) == tens(p0, nu, d_dim)
                assert (y & mask) == tens(p1, nu, d_dim)
                assert (z & mask) == tens(p2, nu, d_dim)
                rights.extend((x, y))
                cross.append(tens(p0, y, dim_x))
                gr = 0
                for c, (p, v) in enumerate(zip((p0, p1, p2), (x, y, z))):
                    groups[c * 7 + p - 1].append(v)
                    gr |= v << (dim_x * (c * 7 + p - 1))
                gr_cols.append(gr)
                for cfree in range(3):
                    tc = 0
                    for c, (p, v) in enumerate(zip((p0, p1, p2), (x, y, z))):
                        if c != cfree:
                            tc |= v << (dim_x * (c * 7 + p - 1))
                    two_col_cols[cfree].append(tc)

            # Group-tuple rank and unique nonzero relation M.
            ns = nullspace_vectors(gr_cols)
            assert len(ns) == 1, f"Expected dim ker T == 1, got {len(ns)}"
            rel_mask = ns[0]
            assert rel_mask.bit_count() == m_rel
            assert rel_mask == (1 << m_rel) - 1

            # Observed groups, saturation, f1, directness, K4.
            g_bas = [basis(g) for g in groups]
            b = sum(len(g) for g in g_bas)
            j_obs = rank(rights)
            assert j_obs == j and 11 <= j <= 14 and b - j == 10
            seen = set()
            for gb in g_bas:
                sv = span_vals(gb) - {0}
                assert not (seen & sv), "f1 violated"
                seen |= sv
            pt = [tens(idx % 7 + 1, v, dim_x) for idx, gb in enumerate(g_bas) for v in gb]
            assert rank(pt) == b
            assert rank(pt + cross) == b + 11

            # Check b_c == v_c and exact 2-color nullity == 1 (generated by M).
            obs_bcs = [sum(len(g_bas[7 * c + p]) for p in range(7)) for c in range(3)]
            obs_vcs = [rank([v for p in range(7) for v in g_bas[7 * c + p]]) for c in range(3)]
            assert obs_bcs == bcs and obs_vcs == wcs
            assert obs_bcs == obs_vcs and dc == [0, 0, 0]
            for cfree in range(3):
                ns2 = nullspace_vectors(two_col_cols[cfree])
                assert ns2 == [rel_mask], f"Unexpected 2-color relation for cfree={cfree}"

            hist[(k, m_rel, d_dim, j)] += 1
            total += 1
    print(f"inactive_models={total} all_saturated=True all_bc_eq_vc=True all_2col_nullity_eq_1=True")
    for key, cnt in sorted(hist.items()):
        print(f"  hist k={key[0]} m_rel={key[1]} d={key[2]} j={key[3]}: {cnt}")


def check_structural_lemmas():
    """Exhaustively check the finite-geometry lemmas used in the proof."""
    # 1. Lemma 3(a): for every pair P0={p1,p2} and Q={q1,q2} in A \ span(P0),
    #    q1^q2 == p1^p2 and the two color-2 sums at r1, r2 coincide.
    pairs_checked = 0
    for p1, p2 in itertools.combinations(range(1, 8), 2):
        p_span = {0, p1, p2, p1 ^ p2}
        h_plane = [q for q in range(1, 8) if q not in p_span]
        for q1, q2 in itertools.combinations(h_plane, 2):
            assert (q1 ^ q2) in p_span
            if (q1 ^ q2) in (p1, p2):
                # Then {p1, p2, q1, q2} has a collinear triple in P0 x {q1,q2} -> Lemma 3(2).
                continue
            assert (q1 ^ q2) == (p1 ^ p2)
            assert (p1 ^ q1) == (p2 ^ q2) and (p1 ^ q2) == (p2 ^ q1)
            assert (p1 ^ q1) != (p1 ^ q2)
            pairs_checked += 1
    print(f"lemma3a_affine_planes_checked={pairs_checked}")

    # 2. Corner-point lemma (k0=2, k1=3, k=0): every 3-subset P1 of H = A \ span(P0)
    #    has a unique corner qb in P1 with qb == p1^qa == p2^qc.
    triples_checked = 0
    for p1, p2 in itertools.combinations(range(1, 8), 2):
        p_span = {0, p1, p2, p1 ^ p2}
        h_plane = [q for q in range(1, 8) if q not in p_span]
        for p1_set in itertools.combinations(h_plane, 3):
            corners = []
            for qb in p1_set:
                others = [q for q in p1_set if q != qb]
                if {qb ^ others[0], qb ^ others[1]} == {p1, p2}:
                    corners.append(qb)
            assert len(corners) == 1
            triples_checked += 1
    print(f"corner_point_3subsets_checked={triples_checked}")

    # 3. K_{2,3} with k=1 witness: passes f1, direct, K4, Lemma S with dc=[0,0,1].
    k23_triples = [(1, 4, 5), (1, 5, 4), (1, 6, 7), (2, 4, 6), (2, 5, 7), (2, 6, 4)]
    dim_n = 2
    dim_x = 3 * dim_n + 1
    n1, n2, n3 = 1, 2, 3
    k23_pairs = [
        (tens(1, n1, dim_n), tens(4, n1, dim_n)),
        (tens(1, n2, dim_n), tens(5, n2, dim_n)),
        (tens(1, n3, dim_n), tens(6, n3, dim_n) ^ (1 << 6)),
        (tens(2, n1, dim_n), tens(4, n1, dim_n)),
        (tens(2, n2, dim_n), tens(5, n2, dim_n)),
        (tens(2, n3, dim_n), tens(6, n3, dim_n) ^ (1 << 6)),
    ]
    g_k23 = [[] for _ in range(21)]
    c_k23 = []
    r_k23 = []
    for (p0, p1, p2), (x, y) in zip(k23_triples, k23_pairs):
        r_k23.extend((x, y))
        c_k23.append(tens(p0, y, dim_x))
        for col, (p, v) in enumerate(zip((p0, p1, p2), (x, y, x ^ y))):
            g_k23[col * 7 + p - 1].append(v)
    gb_k23 = [basis(g) for g in g_k23]
    b_k23 = sum(len(g) for g in gb_k23)
    j_k23 = rank(r_k23)
    seen = set()
    for g in gb_k23:
        sv = span_vals(g) - {0}
        assert not (seen & sv)
        seen |= sv
    pt_k23 = [tens(i % 7 + 1, v, dim_x) for i, g in enumerate(gb_k23) for v in g]
    assert rank(pt_k23) == b_k23 and rank(pt_k23 + c_k23) == b_k23 + 6
    bcs = [sum(len(gb_k23[7 * c + p]) for p in range(7)) for c in range(3)]
    wcs = [rank([v for p in range(7) for v in gb_k23[7 * c + p]]) for c in range(3)]
    assert (b_k23, j_k23, bcs, wcs) == (13, 7, [4, 3, 6], [4, 3, 5])
    # Check Lemma S on all subsets of nonempty groups of K_{2,3} (k=1).
    ne = [g for g in gb_k23 if g]
    for r in range(1, len(ne) + 1):
        for comb in itertools.combinations(range(len(ne)), r):
            bj = sum(len(ne[i]) for i in comb)
            jj = rank([v for i in comb for v in ne[i]])
            assert bj <= 2 * jj - 1
    print("k23_k1_witness: b=13 j=7 bcs=[4,3,6] wcs=[4,3,5] f1=True direct=True K4=True lemmaS_groups=True")

    # 4. Exhaustive check of Subcases (i) and (ii) for m_rel=9, k=1, S=K_{2,3}, S'=S_7.
    # Fix P0={1,2}, P1={4,5,6}; check all 3 choices of qb in {4,5,6}.
    sub1_checked = 0
    sub2a_checked = 0
    sub2b_checked = 0
    for qb in (4, 5, 6):
        e1, e2 = (1, qb, 1 ^ qb), (2, qb, 2 ^ qb)
        a_set = [(p, q, p ^ q) for p in (1, 2) for q in (4, 5, 6) if q != qb]
        # Subcase (i): S' has (k0',k1')=(2,3), P0'={1,2}, so M avoids color-0 points outside {1,2}.
        for qset in itertools.combinations(range(4, 8), 3):
            if qb not in qset:
                continue
            for pa in (1, 2):
                for qd in qset:
                    sp = [(p, q, p ^ q) for p in (1, 2) for q in qset]
                    sp.append((pa, qd, pa ^ qd))
                    b0 = list(sp)
                    b0.remove(e1)
                    b0.remove(e2)
                    m_set = a_set + b0
                    lines = {frozenset(t) for t in m_set}
                    assert len(lines) <= 5
                    sub1_checked += 1
        # Subcase (ii): S' has (k0',k1')=(3,2), P1'={qb, qstar}, P0'={1,2,p3}.
        for qstar in range(1, 8):
            if qstar == qb:
                continue
            spanq = {qb, qstar, qb ^ qstar}
            if 1 in spanq or 2 in spanq:
                continue
            for p3 in range(1, 8):
                if p3 in (1, 2) or p3 in spanq:
                    continue
                for pa in (1, 2, p3):
                    for qd in (qb, qstar):
                        sp = [(p, q, p ^ q) for p in (1, 2, p3) for q in (qb, qstar)]
                        sp.append((pa, qd, pa ^ qd))
                        b0 = list(sp)
                        b0.remove(e1)
                        b0.remove(e2)
                        m_set = a_set + b0
                        lines = {frozenset(t) for t in m_set}
                        if qstar == (qb ^ 3):
                            assert len(lines) <= 4
                            sub2a_checked += 1
                        else:
                            assert qstar == 3
                            c2_cnt = Counter(t[2] for t in m_set)
                            assert any(v == 1 for v in c2_cnt.values())
                            sub2b_checked += 1
    print(f"m9_subcases_checked: sub1={sub1_checked} sub2a={sub2a_checked} sub2b={sub2b_checked}")


def check_g10_model(name, cand):
    """Verify a concrete g=10, b=24, j=14, h=5, k=0 model with exact D-tilde."""
    h = 5
    dim_x = 3 * h
    groups = [[] for _ in range(21)]
    gr_cols = []
    cross = []
    rights = []
    piv = {}
    for (p0, p1, p2), nu in cand:
        assert p0 ^ p1 == p2 and nu != 0
        x = tens(p0, nu, h)
        y = tens(p1, nu, h)
        z = x ^ y
        rights.extend((x, y))
        cross.append(tens(p0, y, dim_x))
        gr = 0
        for col, (p, v) in enumerate(zip((p0, p1, p2), (x, y, z))):
            groups[col * 7 + p - 1].append(v)
            gr |= v << (dim_x * (col * 7 + p - 1))
        gr_cols.append(gr)
        for v, d_val in ((x, nu), (y, nu << h), (z, nu ^ (nu << h))):
            while v:
                msb = v.bit_length() - 1
                if msb in piv:
                    v ^= piv[msb][0]
                    d_val ^= piv[msb][1]
                else:
                    piv[msb] = (v, d_val)
                    break
            else:
                assert d_val == 0, "D-tilde failed to factor through s"
    gb = [basis(g) for g in groups]
    b = sum(len(g) for g in gb)
    j = rank(rights)
    rg = rank(gr_cols)
    assert (rg, b, j, len(piv)) == (10, 24, 14, 14)
    im_d = rank([d_val for _, d_val in piv.values()])
    assert im_d == 10
    seen = set()
    for g in gb:
        sv = span_vals(g) - {0}
        assert not (seen & sv)
        seen |= sv
    pt = [tens(i % 7 + 1, v, dim_x) for i, g in enumerate(gb) for v in g]
    assert rank(pt) == 24 and rank(pt + cross) == 34
    bcs = [sum(len(gb[7 * c + p]) for p in range(7)) for c in range(3)]
    wcs = [rank([v for p in range(7) for v in gb[7 * c + p]]) for c in range(3)]
    ne = [g for g in gb if g]
    for r in range(1, len(ne) + 1):
        for comb in itertools.combinations(range(len(ne)), r):
            bj = sum(len(ne[i]) for i in comb)
            jj = rank([v for i in comb for v in ne[i]])
            lim = (2 * jj - 1) if jj <= 11 else (22 if jj == 12 else (24 if jj == 13 else 999))
            assert bj <= lim
    print(f"g10_model={name} rg={rg} b={b} j={j} h={h} k=0 dim_im_D={im_d} dim_ker_D={j - im_d} bcs={bcs} wcs={wcs} lemmaS_groups=True")


def run_false_countertest():
    """Intentionally falsified check: drop f1<=1 in Lemma 3(a)."""
    triples = [(1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 7, 5)]
    n = len(triples)
    # Formal variables: x1=0, x2=1, y1=2, y2=3.
    vars_t = [(0, 2), (0, 3), (1, 2), (1, 3)]

    def vec_tens(p, mask):
        out = 0
        for i in range(n):
            if (mask >> i) & 1:
                for bit in range(3):
                    if (p >> bit) & 1:
                        out |= 1 << (bit * n + i)
        return out

    ends = []
    cross = []
    for (p0, p1, p2), (xi, yi) in zip(triples, vars_t):
        ends.append(vec_tens(p0, 1 << xi))
        ends.append(vec_tens(p1, 1 << yi))
        ends.append(vec_tens(p2, (1 << xi) ^ (1 << yi)))
        cross.append(vec_tens(p0, 1 << yi))
    eb = basis(ends)

    def red_e(v):
        for x in eb:
            v = min(v, v ^ x)
        return v

    cr = rank([red_e(c) for c in cross])
    h_5 = ((1 << 0) ^ (1 << 2)) ^ ((1 << 1) ^ (1 << 3))
    h_6 = ((1 << 0) ^ (1 << 3)) ^ ((1 << 1) ^ (1 << 2))
    assert cr == 4 and h_5 == h_6 and h_5 != 0
    print(f"FALSE_COUNTERTEST_DETECTED cross_rank={cr} h5_eq_h6={h_5 == h_6} h5_mask={h_5}")
    return 1


def main():
    if "--false" in sys.argv:
        sys.exit(run_false_countertest())
    check_inactive_models()
    check_structural_lemmas()
    c789 = [
        ((1, 4, 5), 1), ((1, 4, 5), 2), ((1, 5, 4), 4), ((1, 5, 4), 8),
        ((2, 4, 6), 16), ((2, 5, 7), 16), ((3, 4, 7), 16), ((3, 5, 6), 28),
        ((1, 7, 6), 1), ((1, 7, 6), 7),
    ]
    c888 = [
        ((1, 4, 5), 1), ((1, 4, 5), 2), ((1, 5, 4), 4), ((1, 5, 4), 8),
        ((2, 4, 6), 16), ((2, 5, 7), 16), ((3, 4, 7), 16), ((3, 5, 6), 24),
        ((1, 6, 7), 13), ((2, 7, 5), 1),
    ]
    check_g10_model("c789", c789)
    check_g10_model("c888", c888)


if __name__ == "__main__":
    main()
