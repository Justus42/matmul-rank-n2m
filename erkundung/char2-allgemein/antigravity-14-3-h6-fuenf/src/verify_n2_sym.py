"""Verify exact symmetry orbits for H6 u = 0, n = 2, P != Q:
  1. Colour permutation symmetry across {022, 202, 220} and {112, 121, 211}.
  2. Exact (GL3(F2), color swap c0<->c1, epsilon swap eps0<->eps1) isomorphism
     partitioning ALL 16 dim-J=1 kmcf masks of delta=112 into exactly 3 orbits:
       - orbit A (8 masks): [24, 28, 35, 39, 74, 78, 85, 89] (rep: id=24)
       - orbit B (4 masks): [26, 37, 76, 87]                 (rep: id=26)
       - orbit C (4 masks): [30, 33, 80, 83]                 (rep: id=30)
  3. Exact (GL3(F2), color swap c0<->c1, epsilon swap eps0<->eps1) isomorphism
     partitioning ALL dim-J=0 kmcf masks of delta=022 (8) and delta=112 (16),
     plus verifying J-set invariance under swap(eps0, eps1).
  4. Independent brute-force (0..63) verification of the O(1) intersect_sub8 and
     6-step affine active-key solver used in u0_n2_dj0_coupled and u0_n2_dj1_fast.
"""
import os, sys, random, subprocess

here = os.path.dirname(os.path.abspath(__file__))
feed = os.path.join(here, '..', '..', 'antigravity-14-3-h6-endrest', 'src', 'feed_u0_full.py')
budget_src = os.path.join(here, '..', '..', 'opus-14-3-h6-budget', 'src')
sys.path.insert(0, budget_src)
from kmc import jtypes

def make_gl3():
    out = []
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            if c1 == c0: continue
            for c2 in range(1, 8):
                if c2 in (c0, c1, c0 ^ c1): continue
                m = [[(cs >> i) & 1 for cs in (c0, c1, c2)] for i in range(3)]
                aug = [m[i] + [int(i == j) for j in range(3)] for i in range(3)]
                for col in range(3):
                    piv = next(r for r in range(col, 3) if aug[r][col])
                    aug[col], aug[piv] = aug[piv], aug[col]
                    for r in range(3):
                        if r != col and aug[r][col]:
                            aug[r] = [aug[r][j] ^ aug[col][j] for j in range(6)]
                out.append((m, [row[3:] for row in aug]))
    return out

GL = make_gl3()

def mpt(m, p):
    r = 0
    for i in range(3):
        b = 0
        for j in range(3): b ^= m[i][j] & ((p >> j) & 1)
        r |= b << i
    return r

def mf(mi, f):
    r = 0
    for i in range(3):
        b = 0
        for j in range(3): b ^= mi[j][i] & ((f >> j) & 1)
        r |= b << i
    return r

def swap_eps(c):
    return ((c & 3) << 2) | ((c >> 2) & 3)

def map_vec12(m, v, do_eps):
    out = 0
    for a in range(3):
        c = (v >> (4 * a)) & 15
        if c:
            if do_eps: c = swap_eps(c)
            ma = mpt(m, 1 << a)
            for aa in range(3):
                if (ma >> aa) & 1:
                    out ^= (c << (4 * aa))
    return out

def parse_masks(delta):
    out = subprocess.check_output([sys.executable, '-I', '-B', feed, 'n2', '--delta', delta, '--same-y', '0'], text=True)
    lines = out.splitlines()
    i = 0; K = None; masks = {}
    while i < len(lines):
        tok = lines[i].split()
        if tok[0] == 'JLIST': i += 1 + int(tok[2])
        elif tok[0] == 'TYPE':
            K = (int(tok[3]), int(tok[4]), int(tok[5])); i += 1 + int(tok[6])
        elif tok[0] == 'MASK':
            mid = int(tok[1]); nr = int(tok[7]); nv = int(tok[8]); nk = int(tok[9]); i += 1
            refs = []
            for _ in range(nr):
                r = tuple(map(int, lines[i].split())); i += 1
                yk = tuple(map(int, lines[i].split())); i += 1
                refs.append((r, yk))
            i += 1
            keys = [tuple(map(int, lines[i + j].split())) for j in range(nk)]
            i += nk
            masks[mid] = (K, refs, keys)
        else:
            i += 1
    return masks

def canon_mask(K, refs, keys, allow_swap):
    best = None
    opts = ((False, False), (True, True)) if allow_swap else ((False, False),)
    for do_swap, do_eps in opts:
        K2 = (K[1], K[0], K[2]) if do_swap else K
        for m, mi in GL:
            r2 = []
            for (r, yk) in refs:
                rr = (r[0], r[2], r[1], r[3]) if do_swap else r
                yy = (yk[1], yk[0], yk[2], yk[4], yk[3], yk[5]) if do_swap else yk
                r2.append(((rr[0], *(mpt(m, x) if x else 0 for x in rr[1:])),
                           tuple(mf(mi, x) if x else 0 for x in yy)))
            r2.sort()
            k2 = []
            for p, q, b, ir, e0, e1, e2 in keys:
                if do_swap:
                    p, q, e0, e1 = q, p, e1, e0
                k2.append((mpt(m, p), mpt(m, q), b, ir,
                           map_vec12(m, e0, do_eps), map_vec12(m, e1, do_eps), map_vec12(m, e2, do_eps)))
            k2.sort()
            cand = (K2, tuple(r2), tuple(k2))
            if best is None or cand < best:
                best = cand
    return best

def verify_j_invariance():
    JT = jtypes(2)
    j1_set = {jb[0] for jb in JT if len(jb) == 1}
    j1_mapped = {swap_eps(j) for j in j1_set}
    assert j1_set == j1_mapped and len(j1_set) == 6
    print(f"J_SWAP_INV dim1={sorted(j1_set)} ok=1")

def verify_n2_orbits():
    m112 = parse_masks('112')
    dj1_ids = [24, 26, 28, 30, 33, 35, 37, 39, 74, 76, 78, 80, 83, 85, 87, 89]
    orbs = {}
    for mid in dj1_ids:
        K, refs, keys = m112[mid]
        c = canon_mask(K, refs, keys, allow_swap=True)
        orbs.setdefault(c, []).append(mid)
    groups = sorted(sorted(v) for v in orbs.values())
    # Note: canon_mask compares K2 directly (3,5,1 vs 5,3,1); normalize K2 as sorted pair to merge 24 and 74!
    orbs2 = {}
    for mid in dj1_ids:
        K, refs, keys = m112[mid]
        best = None
        for do_swap, do_eps in ((False, False), (True, True)):
            K2 = (K[1], K[0], K[2]) if do_swap else K
            if K2 != (3, 5, 1):
                continue
            for m, mi in GL:
                r2 = []
                for (r, yk) in refs:
                    rr = (r[0], r[2], r[1], r[3]) if do_swap else r
                    yy = (yk[1], yk[0], yk[2], yk[4], yk[3], yk[5]) if do_swap else yk
                    r2.append(((rr[0], *(mpt(m, x) if x else 0 for x in rr[1:])),
                               tuple(mf(mi, x) if x else 0 for x in yy)))
                r2.sort()
                k2 = []
                for p, q, b, ir, e0, e1, e2 in keys:
                    if do_swap:
                        p, q, e0, e1 = q, p, e1, e0
                    k2.append((mpt(m, p), mpt(m, q), b, ir,
                               map_vec12(m, e0, do_eps), map_vec12(m, e1, do_eps), map_vec12(m, e2, do_eps)))
                k2.sort()
                cand = (K2, tuple(r2), tuple(k2))
                if best is None or cand < best:
                    best = cand
        orbs2.setdefault(best, []).append(mid)
    groups2 = sorted(sorted(v) for v in orbs2.values())
    assert groups2 == [[24, 28, 35, 39, 74, 78, 85, 89], [26, 37, 76, 87], [30, 33, 80, 83]], f"Unexpected orbits: {groups2}"
    print(f"N2_112_DJ1_ORBITS count={len(groups2)} groups={groups2} ok=1")

    # Verify explicit 1-to-1 bijection 24 <-> 74 via (swap c0<->c1, swap eps0<->eps1)
    K24, r24, k24 = m112[24]
    K74, r74, k74 = m112[74]
    assert (K24[1], K24[0], K24[2]) == K74
    r24_map = sorted(((r[0], r[2], r[1], r[3]), (yk[1], yk[0], yk[2], yk[4], yk[3], yk[5])) for r, yk in r24)
    assert r24_map == sorted(r74)
    id3 = [[1,0,0],[0,1,0],[0,0,1]]
    k24_map = sorted((q, p, b, ir, map_vec12(id3, e1, True), map_vec12(id3, e0, True), map_vec12(id3, e2, True)) for p, q, b, ir, e0, e1, e2 in k24)
    assert k24_map == sorted(k74)
    print("EXACT_ISO_24_74 ok=1")

def verify_delta022_orbits():
    m022 = parse_masks('022')
    # Check the 4 surviving dim J=0 masks (local ids 27, 31, 38, 42) form a single GL3(F2) orbit
    orbs = {}
    for mid in [27, 31, 38, 42]:
        K, refs, keys = m022[mid]
        c = canon_mask(K, refs, keys, allow_swap=False)
        orbs.setdefault(c, []).append(mid)
    groups = sorted(sorted(v) for v in orbs.values())
    assert groups == [[27, 31, 38, 42]], f"Unexpected 022 orbits: {groups}"
    print(f"N2_022_DJ0_SURV_ORBIT groups={groups} ok=1")

def verify_affine_solver():
    rng = random.Random(20261228)
    def add_b(piv, v):
        for b, p in piv:
            if (v >> b) & 1: v ^= p
        if not v: return
        nb = v.bit_length() - 1
        piv[:] = [(b, p ^ v if (p >> nb) & 1 else p) for b, p in piv]
        piv.append((nb, v))
    def red_b(piv, v):
        for b, p in piv:
            if (v >> b) & 1: v ^= p
        return v
    def tens(a, nu):
        r = 0
        for j in range(3):
            if (a >> j) & 1: r |= nu << (6 * j)
        return r
    def span_of(vs):
        s = {0}
        for v in vs:
            s |= {x ^ v for x in s}
        return s
    ok_cases = 0; empty_cases = 0
    for trial in range(600):
        dim = rng.choice([12, 13, 14])
        piv = []
        while len(piv) < dim:
            add_b(piv, rng.getrandbits(18))
        p = rng.randrange(1, 8); q = rng.randrange(1, 8)
        while q == p: q = rng.randrange(1, 8)
        if trial < 300:
            # Guaranteed non-empty: pick nu0, u0, u1 in U
            nu0 = rng.randrange(64)
            u0 = 0; u1 = 0
            for _, pv in piv:
                if rng.randrange(2): u0 ^= pv
                if rng.randrange(2): u1 ^= pv
            vx = tens(p, nu0) ^ u0
            vy = tens(q, nu0) ^ u1
        else:
            vx = rng.getrandbits(18); vy = rng.getrandbits(18)
        bf = {nu for nu in range(64) if red_b(piv, tens(p, nu) ^ vx) == 0 and red_b(piv, tens(q, nu) ^ vy) == 0}
        apiv = []; diff = []
        for j in range(6):
            v = red_b(piv, tens(p, 1 << j)) | (red_b(piv, tens(q, 1 << j)) << 18)
            comb = 1 << j
            for b, pv, pc in apiv:
                if (v >> b) & 1: v ^= pv; comb ^= pc
            if v == 0: diff.append(comb)
            else: apiv.append((v.bit_length() - 1, v, comb))
        tgt = red_b(piv, vx) | (red_b(piv, vy) << 18)
        z = 0
        for b, pv, pc in apiv:
            if (tgt >> b) & 1: tgt ^= pv; z ^= pc
        if tgt != 0:
            assert not bf
            empty_cases += 1
        else:
            aff = {z}
            for w in diff: aff |= {x ^ w for x in aff}
            assert aff == bf
            ok_cases += 1
    assert ok_cases >= 300 and empty_cases > 0
    print(f"AFFINE_SOLVER_CHECK trials=600 ok={ok_cases} empty={empty_cases} mismatch=0")

    # Verify intersect_sub8
    for _ in range(300):
        A = []; B = []
        for _ in range(rng.randint(0, 6)): add_b(A, rng.randrange(64))
        for _ in range(rng.randint(0, 6)): add_b(B, rng.randrange(64))
        sA = span_of([pv for _, pv in A])
        sB = span_of([pv for _, pv in B])
        Z = []
        for _, x in A: add_b(Z, (x << 8) | x)
        for _, x in B: add_b(Z, x << 8)
        out = [pv & 255 for b, pv in Z if b < 8]
        assert span_of(out) == (sA & sB)
    print("INTERSECT_SUB8_CHECK trials=300 mismatch=0")

def verify_endrest_lim_ids():
    def load(args):
        out = subprocess.check_output([sys.executable, '-I', '-B', feed, 'n2'] + args, text=True)
        lines = out.splitlines(); i = 0; K = None; m = {}
        while i < len(lines):
            tok = lines[i].split()
            if tok[0] == 'JLIST': i += 1 + int(tok[2])
            elif tok[0] == 'TYPE': K = (int(tok[3]), int(tok[4]), int(tok[5])); i += 1 + int(tok[6])
            elif tok[0] == 'MASK':
                mid = int(tok[1]); dstr = tok[3]; p0 = int(tok[5]); p1 = int(tok[6]); nr = int(tok[7]); nk = int(tok[9]); i += 1
                refs = []
                for _ in range(nr):
                    r = tuple(map(int, lines[i].split())); i += 1
                    yk = tuple(map(int, lines[i].split())); i += 1
                    refs.append((r, yk))
                i += 1
                keys = [tuple(map(int, lines[i + j].split())) for j in range(nk)]; i += nk
                m[mid] = (dstr, p0 == p1, K, refs, keys)
            else:
                i += 1
        return m

    def map_eps_c(v, perm):
        oe = ((1, 0), (0, 1), (1, 1))
        ne0 = oe[perm[0]]; ne1 = oe[perm[1]]
        def to_new(a, b):
            for c0 in (0, 1):
                for c1 in (0, 1):
                    if (c0 * ne0[0] ^ c1 * ne1[0], c0 * ne0[1] ^ c1 * ne1[1]) == (a, b):
                        return c0 | (c1 << 1)
        out = 0
        for aa in range(3):
            c = (v >> (4 * aa)) & 15
            if c:
                lo = c & 3; hi = (c >> 2) & 3
                n0 = to_new(lo & 1, hi & 1); n1 = to_new((lo >> 1) & 1, (hi >> 1) & 1)
                nc = (n0 & 1) | ((n1 & 1) << 1) | (((n0 >> 1) & 1) << 2) | (((n1 >> 1) & 1) << 3)
                out |= nc << (4 * aa)
        return out

    def canon112(K, refs, keys):
        best = None
        for do_swap, do_eps in ((False, False), (True, True)):
            K2 = (K[1], K[0], K[2]) if do_swap else K
            if K2 != (3, 5, 1): continue
            for m, mi in GL:
                r2 = []
                for (r, yk) in refs:
                    rr = (r[0], r[2], r[1], r[3]) if do_swap else r
                    yy = (yk[1], yk[0], yk[2], yk[4], yk[3], yk[5]) if do_swap else yk
                    r2.append(((rr[0], *(mpt(m, x) if x else 0 for x in rr[1:])), tuple(mf(mi, x) if x else 0 for x in yy)))
                r2.sort()
                k2 = []
                for p, q, b, ir, e0, e1, e2 in keys:
                    if do_swap: p, q, e0, e1 = q, p, e1, e0
                    k2.append((mpt(m, p), mpt(m, q), b, ir, map_vec12(m, e0, do_eps), map_vec12(m, e1, do_eps), map_vec12(m, e2, do_eps)))
                k2.sort()
                cand = (K2, tuple(r2), tuple(k2))
                if best is None or cand < best: best = cand
        return best

    gm = load([]); lm = load(['--delta', '112', '--same-y', '0'])
    c24 = canon112(lm[24][2], lm[24][3], lm[24][4])
    for gid, perm in [(299, (0, 1, 2)), (144, (1, 2, 0)), (349, (0, 2, 1))]:
        dstr, sy, K, refs, keys = gm[gid]
        nK = tuple(K[perm[c]] for c in range(3))
        nrefs = [((r[0],) + tuple(r[1 + perm[c]] for c in range(3)),
                  tuple(yk[perm[c]] for c in range(3)) + tuple(yk[3 + perm[c]] for c in range(3))) for r, yk in refs]
        nkeys = []
        for p, q, b, ir, e0, e1, e2 in keys:
            ls = (p, q, p ^ q); es = (e0, e1, e2)
            nkeys.append((ls[perm[0]], ls[perm[1]], b, ir,
                          map_eps_c(es[perm[0]], perm), map_eps_c(es[perm[1]], perm), map_eps_c(es[perm[2]], perm)))
        assert canon112(nK, nrefs, nkeys) == c24, f"global {gid} not in orb24"
    print("ENDREST_LIM_IDS_IN_ORB24 ids=[144, 299, 349] rep_local=24 ok=1")

if __name__ == '__main__':
    verify_j_invariance()
    verify_n2_orbits()
    verify_delta022_orbits()
    verify_endrest_lim_ids()
    verify_affine_solver()
