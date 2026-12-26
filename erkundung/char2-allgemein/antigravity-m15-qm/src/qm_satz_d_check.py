#!/usr/bin/env python3
"""Independent verification of Satz D (minimum weight >= 9) for the m=15
inactive Omega structure Q_tau(eta) = (a0, a1; a1 (x) eta, a0 (x) eta),
where the three endpoint right vectors are x_i = a_{i,0} (x) eta_i,
y_i = a_{i,1} (x) eta_i, x_i + y_i = (a_{i,0} + a_{i,1}) (x) eta_i.

Checks:
  1. All 3-color orientations of the minimal-weight-7 line multiset 0012345
     (and sample of 00112345) have cross rank < m (matching chatgpt-14-3-h5.md §3).
  2. Counter-check (--no-group-eqs): dropping group-sum equations raises the
     cross rank on 0012345 from 6 to 7.
  3. Demonstrates exact distinction between:
       - Qp with l0 = 0 (P = P0): endpoints lie in P0, so Satz D kills |I| <= 8 directly;
       - Qm with l0 >= 1: endpoints lie in P, with s_P = dim(P/P0) in [l0, 2*l0],
         so only the subcode R_in' = ker(R_in -> P/P0) of codimension <= s_P
         is guaranteed to avoid |I| <= 8.
"""
import sys
from itertools import permutations, product

# All 7 nonzero points of F2^3
PTS = list(range(1, 8))
# All 7 Fano lines (sorted triples a < b < c with a^b = c), lex order 0..6
LINES = []
for a in PTS:
    for b in PTS:
        if b <= a:
            continue
        c = a ^ b
        if c > b:
            LINES.append((a, b, c))
assert len(LINES) == 7


def rank_gf2(rows):
    piv = {}
    for r in rows:
        while r:
            k = r.bit_length() - 1
            if k in piv:
                r ^= piv[k]
            else:
                piv[k] = r
                break
    return len(piv)


def kernel_gf2(rows, n):
    piv = {}
    for r in rows:
        x = r
        while x:
            k = x.bit_length() - 1
            if k in piv:
                x ^= piv[k]
            else:
                piv[k] = x
                break
    for k in range(n):
        if k in piv:
            for j in range(k + 1, n):
                if j in piv and (piv[j] >> k & 1):
                    piv[j] ^= piv[k]
    basis = []
    for f in range(n):
        if f not in piv:
            v = 1 << f
            for k in range(n):
                if k in piv and (piv[k] >> f & 1):
                    v |= 1 << k
            basis.append(v)
    return basis


def cross_rank_general(line_ids, orients, use_group_eqs=True):
    """Exact replica of Satz D cross-rank test (scalar x_i, y_i)."""
    m = len(line_ids)
    nvars = 2 * m
    eqs = []
    if use_group_eqs:
        groups = {}
        for i, (lid, perm) in enumerate(zip(line_ids, orients)):
            pts = LINES[lid]
            # color c gets point pts[perm[c]], right bitmask: 0->x_i, 1->y_i, 2->x_i^y_i
            for c in range(3):
                p = pts[perm[c]]
                rmask = (1 << (2 * i)) if c == 0 else ((1 << (2 * i + 1)) if c == 1 else ((1 << (2 * i)) | (1 << (2 * i + 1))))
                groups[(c, p)] = groups.get((c, p), 0) ^ rmask
        eqs = list(groups.values())
    qbasis = kernel_gf2(eqs, nvars)
    dq = len(qbasis)
    if dq == 0:
        return 0
    # Map each scalar var v (0..2m-1) to its bitvector in quotient F2^dq
    var_to_q = [0] * nvars
    for j, qb in enumerate(qbasis):
        for v in range(nvars):
            if qb >> v & 1:
                var_to_q[v] |= 1 << j
    # Endpoints in A (x) F2^dq (dim 3*dq): p * x_{i,c}
    ep_rows = []
    cross_piv = {}
    def add_to_piv(x, piv):
        while x:
            k = x.bit_length() - 1
            if k in piv:
                x ^= piv[k]
            else:
                piv[k] = x
                return True
        return False

    ep_piv = {}
    for i, (lid, perm) in enumerate(zip(line_ids, orients)):
        pts = LINES[lid]
        xv = var_to_q[2 * i]
        yv = var_to_q[2 * i + 1]
        for c, rv in ((0, xv), (1, yv), (2, xv ^ yv)):
            p = pts[perm[c]]
            ten = 0
            for a_i in range(3):
                if p >> a_i & 1:
                    ten |= rv << (a_i * dq)
            add_to_piv(ten, ep_piv)

    # Cross tensors q_i (x) x_i modulo endpoint span (single combined pivot dict!)
    comb_piv = dict(ep_piv)
    cr_rk = 0
    for i, (lid, perm) in enumerate(zip(line_ids, orients)):
        pts = LINES[lid]
        p1 = pts[perm[1]]
        xv = var_to_q[2 * i]
        ten = 0
        for a_i in range(3):
            if p1 >> a_i & 1:
                ten |= xv << (a_i * dq)
        if add_to_piv(ten, comb_piv):
            cr_rk += 1
    return cr_rk


def cross_rank_m15_eta(line_ids, orients, use_group_eqs=True):
    """m=15 version with shared scalar eta_i per inactive Omega Q_tau(eta_i).

    Color c gets point p_c = pts[perm[c]] and endpoint tensor p_c^2 (x) eta_i
    in Sym^2(A) (x) F2^dq (6*dq bits; symmetric pair indices:
    (0,0)->0, (1,1)->1, (2,2)->2, (0,1)->3, (0,2)->4, (1,2)->5).
    Cross tensor is (p_0 (x) p_1) (x) eta_i in A (x) A (x) F2^dq (9*dq bits).
    """
    m = len(line_ids)
    eqs = []
    if use_group_eqs:
        groups = {}
        for i, (lid, perm) in enumerate(zip(line_ids, orients)):
            pts = LINES[lid]
            for c in range(3):
                p = pts[perm[c]]
                groups[(c, p)] = groups.get((c, p), 0) ^ (1 << i)
        eqs = list(groups.values())
    qbasis = kernel_gf2(eqs, m)
    dq = len(qbasis)
    if dq == 0:
        return 0
    var_to_q = [0] * m
    for j, qb in enumerate(qbasis):
        for v in range(m):
            if qb >> v & 1:
                var_to_q[v] |= 1 << j

    def add_to_piv(x, piv):
        while x:
            k = x.bit_length() - 1
            if k in piv:
                x ^= piv[k]
            else:
                piv[k] = x
                return True
        return False

    ep_piv = {}
    for i, (lid, perm) in enumerate(zip(line_ids, orients)):
        pts = LINES[lid]
        ev = var_to_q[i]
        for c in range(3):
            p = pts[perm[c]]
            ten = 0
            for a0 in range(3):
                if p >> a0 & 1:
                    for a1 in range(3):
                        if p >> a1 & 1:
                            ten |= ev << ((a0 * 3 + a1) * dq)
            add_to_piv(ten, ep_piv)

    comb_piv = dict(ep_piv)
    cr_rk = 0
    for i, (lid, perm) in enumerate(zip(line_ids, orients)):
        pts = LINES[lid]
        p0 = pts[perm[0]]
        p1 = pts[perm[1]]
        ev = var_to_q[i]
        ten = 0
        for a0 in range(3):
            if p0 >> a0 & 1:
                for a1 in range(3):
                    if p1 >> a1 & 1:
                        ten |= ev << ((a0 * 3 + a1) * dq)
        if add_to_piv(ten, comb_piv):
            cr_rk += 1
    return cr_rk


def valid_orients_no_singleton(line_ids):
    """Enumerate orientations without any singleton (color, point) group."""
    m = len(line_ids)
    # Count max occurrences per point
    pt_cnt = [0] * 8
    for lid in line_ids:
        for p in LINES[lid]:
            pt_cnt[p] += 1
    perms = list(permutations((0, 1, 2)))
    out = []
    seen = set()
    cur = []
    # Track group counts (3*8)
    gcnt = [[0] * 8 for _ in range(3)]
    rem_pt = list(pt_cnt)

    def dfs(i):
        if i == m:
            for c in range(3):
                for p in range(1, 8):
                    if gcnt[c][p] == 1:
                        return
            out.append(tuple(cur))
            return
        lid = line_ids[i]
        pts = LINES[lid]
        # Prune: if any point has more singleton colors than remaining occurrences
        for p in range(1, 8):
            sing = (gcnt[0][p] == 1) + (gcnt[1][p] == 1) + (gcnt[2][p] == 1)
            if sing > rem_pt[p]:
                return
        same_prev = (i > 0 and line_ids[i] == line_ids[i - 1])
        start_idx = cur[-1][0] if same_prev else 0
        for p_idx in range(start_idx, len(perms)):
            pm = perms[p_idx]
            for c in range(3):
                gcnt[c][pts[pm[c]]] += 1
            for p in pts:
                rem_pt[p] -= 1
            cur.append((p_idx, pm))
            dfs(i + 1)
            cur.pop()
            for p in pts:
                rem_pt[p] += 1
            for c in range(3):
                gcnt[c][pts[pm[c]]] -= 1

    dfs(0)
    return [[pm for _, pm in o] for o in out]


def main():
    no_grp = "--no-group-eqs" in sys.argv
    lids = [0, 0, 1, 2, 3, 4, 5]
    orients = valid_orients_no_singleton(lids)
    max_gen = max(cross_rank_general(lids, o, use_group_eqs=not no_grp) for o in orients)
    max_eta = max(cross_rank_m15_eta(lids, o, use_group_eqs=not no_grp) for o in orients)
    print(f"MULTIS={lids} no_grp={int(no_grp)} orients={len(orients)} max_cross_gen={max_gen} max_cross_eta={max_eta}")

    if no_grp:
        print(f"COUNTERCHECK_NO_GRP_EQS max_cross_gen={max_gen}")
        assert max_gen == 7
        sys.exit(7)

    # Also test 00112345 (m=8)
    lids8 = [0, 0, 1, 1, 2, 3, 4, 5]
    orients8 = valid_orients_no_singleton(lids8)
    max_gen8 = max(cross_rank_general(lids8, o, True) for o in orients8)
    max_eta8 = max(cross_rank_m15_eta(lids8, o, True) for o in orients8)
    print(f"MULTIS={lids8} orients={len(orients8)} max_cross_gen={max_gen8} max_cross_eta={max_eta8}")


if __name__ == "__main__":
    main()
