#!/usr/bin/env python3
"""Independent recomputation of the finite Fano table behind Satz D.

Written from scratch for the report opus-satz-k-d-allgemein.md; it does not
import or copy relation.py.  Pure Python 3, no third-party packages.

Setting.  A = F_2^3, points are the integers 1..7 (bit vectors), lines are the
seven 2-dimensional subspaces.  An "occurrence" is an inactive Omega on a line
N = {p, q, p+q}; its orientation assigns the colours 0, 1, 2 to the points
(l_0, l_1, l_2) = (p, q, p+q).  Each occurrence i carries two formal right
values x_i, y_i; the colour values are rho_{i,0} = x_i, rho_{i,1} = y_i,
rho_{i,2} = x_i + y_i.  A group is a pair (point P, colour c); the group
equation says that the rho_{i,c} with l_{i,c} = P sum to zero.

Test (Satz D, step 3).  Work in A (x) Q, Q = F_2^{2n} / (group sums).  Take
the 3n endpoint tensors l_{i,c} (x) rho_{i,c} and the n cross tensors
l_{i,0} (x) rho_{i,1}.  If the cross tensors have rank < n modulo the span of
the endpoint tensors, some nonempty sum of cross tensors lies in the endpoint
span; every real right assignment is a linear image of the formal one, so the
classes of those Omegas would sum to zero modulo B^E, against (K4).

Sections
  1  lines, GL_3(F_2), line-set property, gluing, Fano squares, normals
  2  main table over ALL line multisets of size 1..8 (not only six or seven
     distinct lines), up to GL_3(F_2)
  3  counterprobes (group equations removed; single-member groups allowed)
  4  Griesmer table for d = 7 and d = 9
  5  pure point relations over K = ker E: dim K = 1, 2, 3; affine four-carrier
Exit code 0 iff every assertion holds.
"""

import itertools
import sys
from math import factorial

POINTS = list(range(1, 8))


def lines_lex():
    s = set()
    for a in POINTS:
        for b in POINTS:
            if a < b:
                s.add(tuple(sorted((a, b, a ^ b))))
    return sorted(s)


LINES = lines_lex()  # (1,2,3),(1,4,5),(1,6,7),(2,4,6),(2,5,7),(3,4,7),(3,5,6)
LINE_INDEX = {l: i for i, l in enumerate(LINES)}


def gl3():
    mats = []
    for c1 in POINTS:
        for c2 in POINTS:
            for c3 in POINTS:
                if c2 == c1 or c3 in (c1, c2, c1 ^ c2):
                    continue
                img = [0] * 8
                for v in range(8):
                    w = 0
                    if v & 1:
                        w ^= c1
                    if v & 2:
                        w ^= c2
                    if v & 4:
                        w ^= c3
                    img[v] = w
                mats.append(img)
    return mats


GL = gl3()
assert len(GL) == 168
GL_LINE = [[LINE_INDEX[tuple(sorted(g[p] for p in l))] for l in LINES] for g in GL]


def rank_of(vectors):
    basis = {}
    r = 0
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def section1():
    print("== 1. geometry ==")
    # (a) line sets with no point on exactly one line
    good = []
    for mask in range(1, 128):
        S = [LINES[i] for i in range(7) if mask >> i & 1]
        ok = True
        for P in POINTS:
            if sum(1 for l in S if P in l) == 1:
                ok = False
                break
        if ok:
            good.append(mask)
    sizes = sorted(set(bin(m).count("1") for m in good))
    print("line sets without a point on exactly one line: sizes", sizes,
          "count", len(good))
    assert sizes == [4, 6, 7]
    fours = [m for m in good if bin(m).count("1") == 4]
    pencil_complements = set()
    for v in POINTS:
        pencil_complements.add(sum(1 << i for i in range(7) if v not in LINES[i]))
    assert set(fours) == pencil_complements and len(fours) == 7
    print("the 4-line sets are exactly the 7 complements of pencils: ok")

    # (b) gluing: scalar maps on the four lines of a pencil complement,
    # linear on each line, agreeing at the six points, are restrictions of
    # global linear maps A -> F_2.  (Scalar suffices: X-valued maps glue
    # coordinatewise.)
    for v in POINTS:
        four = [l for l in LINES if v not in l]
        six = sorted(set(itertools.chain.from_iterable(four)))
        assert len(six) == 6 and v not in six
        count = 0
        for vals in itertools.product((0, 1), repeat=6):
            R = dict(zip(six, vals))
            if all(R[l[0]] ^ R[l[1]] == R[l[2]] for l in four):
                count += 1
                # extend to v and test linearity on all of A
                found = False
                for rv in (0, 1):
                    RR = dict(R)
                    RR[v] = rv
                    RR[0] = 0
                    if all(RR[a] ^ RR[b] == RR[a ^ b] for a in range(8) for b in range(8)):
                        found = True
                assert found
        assert count == 8, count
    print("gluing: at every pencil exactly 8 consistent scalar maps, all linear: ok")

    # (c) sum_{P != 0} P (x) R(P) = 0 for every linear R: F_2^3 -> F_2^3
    for cols in itertools.product(range(8), repeat=3):
        def R(p):
            w = 0
            for k in range(3):
                if p >> k & 1:
                    w ^= cols[k]
            return w
        tot = [0, 0, 0]
        for P in POINTS:
            for k in range(3):
                if P >> k & 1:
                    tot[k] ^= R(P)
        assert tot == [0, 0, 0]
    print("Fano squares: sum_P P (x) R(P) = 0 for all 512 linear R: ok")

    # (d) the normals of the four lines not through v sum to zero.
    # normal of line l: the functional n in A* (as bit vector, n.x = parity(n&x))
    def normal(l):
        for n in POINTS:
            if all(bin(n & p).count("1") % 2 == 0 for p in l):
                return n
        raise AssertionError
    for v in POINTS:
        s = 0
        for l in LINES:
            if v not in l:
                s ^= normal(l)
        assert s == 0
    print("normals of a pencil complement sum to zero: ok")


# ---------------------------------------------------------------- section 2

ORIENT = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]


def orientation_points(line, o):
    """colour c -> point; o is a permutation telling which line entry gets colour c"""
    return tuple(line[o[c]] for c in range(3))


for l in LINES:
    for o in ORIENT:
        p0, p1, p2 = orientation_points(l, o)
        assert p0 ^ p1 == p2


def canonical(ms):
    best = None
    for gl in GL_LINE:
        t = tuple(sorted(gl[i] for i in ms))
        if best is None or t < best:
            best = t
    return best


def classes_up_to(nmax):
    out = {}
    for n in range(1, nmax + 1):
        reps = set()
        for ms in itertools.combinations_with_replacement(range(7), n):
            reps.add(canonical(ms))
        out[n] = sorted(reps)
    return out


def tensor(a, v, width):
    m = 0
    for k in range(3):
        if a >> k & 1:
            m |= v << (width * k)
    return m


def cross_rank(ms, ors, with_groups=True):
    n = len(ms)
    w = 2 * n
    pts = [orientation_points(LINES[ms[i]], ORIENT[ors[i]]) for i in range(n)]
    rho = []
    for i in range(n):
        x = 1 << i
        y = 1 << (n + i)
        rho.append((x, y, x | y))
    gen = []
    if with_groups:
        groups = {}
        for i in range(n):
            for c in range(3):
                key = (pts[i][c], c)
                groups[key] = groups.get(key, 0) ^ rho[i][c]
        for g in groups.values():
            for k in range(3):
                gen.append(g << (w * k))
    for i in range(n):
        for c in range(3):
            gen.append(tensor(pts[i][c], rho[i][c], w))
    r_end = rank_of(gen)
    cross = [tensor(pts[i][0], rho[i][1], w) for i in range(n)]
    r_all = rank_of(gen + cross)
    return r_all - r_end


def multiplicity(ms, ors):
    """number of ordered orientation tuples represented by a sorted one"""
    mult = 1
    i = 0
    n = len(ms)
    while i < n:
        j = i
        while j < n and ms[j] == ms[i]:
            j += 1
        block = ors[i:j]
        cnt = {}
        for o in block:
            cnt[o] = cnt.get(o, 0) + 1
        m = factorial(j - i)
        for c in cnt.values():
            m //= factorial(c)
        mult *= m
        i = j
    return mult


def orientations(ms, prune_single=True):
    """sorted orientation tuples (non-decreasing within equal lines) without a
    single-member group (if prune_single)"""
    n = len(ms)
    lines = [LINES[k] for k in ms]
    # remaining[i][P] = number of occurrences j >= i whose line contains P
    remaining = [[0] * 8 for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for P in POINTS:
            remaining[i][P] = remaining[i + 1][P] + (1 if P in lines[i] else 0)
    count = {}
    cur = []

    def rec(i):
        if prune_single:
            for P in POINTS:
                singles = sum(1 for c in range(3) if count.get((P, c), 0) == 1)
                if singles > remaining[i][P]:
                    return
        if i == n:
            yield tuple(cur)
            return
        start = cur[i - 1] if i > 0 and ms[i] == ms[i - 1] else 0
        for o in range(start, 6):
            pts = orientation_points(lines[i], ORIENT[o])
            for c in range(3):
                count[(pts[c], c)] = count.get((pts[c], c), 0) + 1
            cur.append(o)
            yield from rec(i + 1)
            cur.pop()
            for c in range(3):
                count[(pts[c], c)] -= 1

    yield from rec(0)


def label(ms):
    return "".join(str(k) for k in ms)


def section2(classes):
    print("== 2. main table: all line multisets of size 1..8 up to GL_3(F_2) ==")
    print("n | multiset | distinct lines | sorted orientations w/o single group"
          " | ordered | max cross rank | verdict")
    results = {}
    for n in range(1, 9):
        for ms in classes[n]:
            nsorted = 0
            nordered = 0
            maxr = -1
            for ors in orientations(ms):
                nsorted += 1
                nordered += multiplicity(ms, ors)
                r = cross_rank(ms, ors)
                if r > maxr:
                    maxr = r
                assert r < n, ("weight <= 8 relation NOT excluded", ms, ors, r)
            results[ms] = (nsorted, nordered, maxr)
            if nsorted:
                print(f"{n} | {label(ms)} | {len(set(ms))} | {nsorted} | {nordered}"
                      f" | {maxr} | rank < n")
        nclass = len(classes[n])
        nzero = sum(1 for ms in classes[n] if results[ms][0] == 0)
        print(f"   n={n}: {nclass} classes, {nzero} without any admissible orientation")
    return results


# ---------------------------------------------------------------- section 3

def section3(classes, results):
    print("== 3. counterprobes ==")
    # (a) without group equations the exclusion must fail already at n = 7
    failures = []
    for n in range(1, 9):
        for ms in classes[n]:
            if results[ms][0] == 0:
                continue
            for ors in orientations(ms):
                r = cross_rank(ms, ors, with_groups=False)
                if r == n:
                    failures.append((ms, ors))
                    break
    admissible = [ms for n in range(1, 9) for ms in classes[n] if results[ms][0]]
    failed = set(ms for ms, _ in failures)
    print("(a) group equations removed: classes with an orientation of cross"
          " rank n:", len(failed), "of", len(admissible), "admissible classes")
    assert failures, "counterprobe (a) did not detect the falsified exclusion"
    # the source's counterprobe: 0012345 reaches rank seven
    assert canonical((0, 0, 1, 2, 3, 4, 5)) in failed
    # the exclusion collapses in every admissible class
    assert failed == set(admissible)
    for ms, ors in failures:
        if ms == canonical((0, 0, 1, 2, 3, 4, 5)):
            print("    witness 0012345, orientations", ors,
                  "cross rank", cross_rank(ms, ors, with_groups=False))
    print("    -> the falsified exclusion is detected in every class (expected)")
    # (b) group equations kept, single-member groups allowed (i.e. (D1) not
    # used), all classes up to weight NB_MAX, every orientation
    NB_MAX = 6
    viol = []
    checked = 0
    for n in range(1, NB_MAX + 1):
        for ms in classes[n]:
            for ors in orientations(ms, prune_single=False):
                checked += 1
                r = cross_rank(ms, ors)
                if r == n:
                    viol.append((n, ms, ors))
                    break
    print(f"(b) single-member groups allowed, weight <= {NB_MAX}, {checked}"
          " sorted orientations: classes with cross rank n:",
          sorted(set((n, label(ms)) for n, ms, _ in viol)))
    return failures, viol


# ---------------------------------------------------------------- section 4

def griesmer(b, d):
    return sum(-(-d // (1 << j)) for j in range(b))


def kappa_max(delta, d):
    """largest kappa with: dim C >= kappa - delta and min weight >= d allowed
    by Griesmer; None if unbounded (checked up to delta + 60)."""
    best = None
    for kappa in range(0, delta + 61):
        b = kappa - delta
        if b <= 0 or kappa >= griesmer(b, d):
            best = kappa
    if best == delta + 60:
        return None
    return best


def section4():
    print("== 4. Griesmer ==")
    print("g(b,9):", [griesmer(b, 9) for b in range(1, 9)])
    print("g(b,7):", [griesmer(b, 7) for b in range(1, 9)])
    assert [griesmer(b, 9) for b in range(1, 6)] == [9, 14, 17, 19, 20]
    tab9 = {delta: kappa_max(delta, 9) for delta in range(0, 17)}
    tab7 = {delta: kappa_max(delta, 7) for delta in range(0, 17)}
    print("Delta | kappa0 max (d=9) | kappa0 max (d=7)")
    for delta in range(0, 17):
        print(f"{delta} | {tab9[delta]} | {tab7[delta]}")
    # closed form for d = 9
    for delta in range(0, 17):
        if delta <= 7:
            exp = delta
        elif delta <= 11:
            exp = delta + 1
        elif delta <= 13:
            exp = delta + 2
        elif delta == 14:
            exp = delta + 3
        else:
            exp = None
        assert tab9[delta] == exp, (delta, tab9[delta], exp)
    # source values: m = 14, beta = 24: Delta = 10 + H -> 11, 12, 14
    assert (tab9[10], tab9[11], tab9[12]) == (11, 12, 14)
    # H4 at beta = w: Delta = 9: d=7 gives 11 (source), d=9 gives 10
    assert tab7[9] == 11 and tab9[9] == 10
    print("closed form for d=9 and source values (11,12,14; 11 -> 10): ok")


# ---------------------------------------------------------------- section 5

def section5():
    print("== 5. pure point relations over K and the affine four-carrier ==")
    # A (x) K as 3*dk bits: a (x) k -> bits k << (dk*i) for a_i = 1
    def tens(a, k, dk):
        m = 0
        for i in range(3):
            if a >> i & 1:
                m |= k << (dk * i)
        return m

    for dk in (1, 2, 3):
        nk = 1 << dk
        # (a) relations sum_R R (x) w_R = 0, w_R in K, nonzero values pairwise
        # distinct (f_1 <= 1: one pure path over each line <k>), not all zero
        rel = []
        for ws in itertools.product(range(nk), repeat=7):
            nz = [w for w in ws if w]
            if not nz or len(set(nz)) != len(nz):
                continue
            s = 0
            for P, w in zip(POINTS, ws):
                s ^= tens(P, w, dk)
            if s == 0:
                rel.append(ws)
        # (b) filter by Lemma S inside one colour: for every subspace W of K,
        # dim span{R (x) w_R : w_R in W \ 0} <= 2 dim W - 1
        subspaces = set()
        for gens in itertools.product(range(nk), repeat=dk):
            span = {0}
            for g in gens:
                span |= {s ^ g for s in span}
            subspaces.add(frozenset(span))
        def lemma_s_ok(ws):
            for W in subspaces:
                j = len(W).bit_length() - 1
                if j == 0:
                    continue
                vecs = [tens(P, w, dk) for P, w in zip(POINTS, ws) if w and w in W]
                if rank_of(vecs) > 2 * j - 1:
                    return False
            return True
        rel_s = [ws for ws in rel if lemma_s_ok(ws)]
        print(f"dim K = {dk}: K-relations with distinct values: {len(rel)};"
              f" also within Lemma S (f_j <= 2j-1): {len(rel_s)}")
        if dk <= 2:
            assert len(rel) == 0
        else:
            assert len(rel_s) > 0
            ex = min(rel_s, key=lambda ws: (sum(1 for w in ws if w), ws))
            print("   example (point: k):", {P: w for P, w in zip(POINTS, ex) if w},
                  "support", sum(1 for w in ex if w))
        # (c) solution space of sum_R R (x) k_R = 0 (no distinctness) is the
        # space of restrictions of affine maps A -> K
        sols = set()
        for ks in itertools.product(range(nk), repeat=7):
            s = 0
            for P, k in zip(POINTS, ks):
                s ^= tens(P, k, dk)
            if s == 0:
                sols.add(ks)
        aff = set()
        for kstar in range(nk):
            for cols in itertools.product(range(nk), repeat=3):
                vals = []
                for P in POINTS:
                    v = kstar
                    for i in range(3):
                        if P >> i & 1:
                            v ^= cols[i]
                    vals.append(v)
                aff.add(tuple(vals))
        assert sols == aff and len(sols) == 1 << (4 * dk)
        print(f"   solutions of sum R (x) k_R = 0: {len(sols)} = 2^(4 dim K),"
              " all affine: ok")


def main():
    section1()
    classes = classes_up_to(8)
    counts = {n: len(classes[n]) for n in classes}
    print("GL_3(F_2)-classes of line multisets by size:", counts)
    results = section2(classes)
    # comparison with the table of chatgpt-14-3-h5.md section 3 (source)
    src = {"012345": (0, None), "0012345": (6, 6), "0123456": (0, None),
           "00012345": (12, 7), "00112345": (12, 7), "00113456": (474, 7),
           "00123456": (0, None)}
    print("== comparison with the source table (orientations without single"
          " group, max cross rank) ==")
    for lab, (cnt, mr) in src.items():
        ms = tuple(int(ch) for ch in lab)
        canon = canonical(ms)
        ns, no, maxr = results[canon]
        print(f"{lab}: canonical {label(canon)}, sorted {ns}, ordered {no},"
              f" max rank {maxr if ns else '-'}; source {cnt}, {mr if mr else '-'}")
        assert ns == cnt, (lab, ns, cnt)
        if cnt:
            assert maxr == mr
    # configurations with fewer than six distinct lines: they pass the
    # single-group filter in many classes, but the formal test alone excludes
    # them (asserted in section 2).  So the finite test does not need the
    # line argument (steps 1 and 2 of Satz D) for weight <= 8.
    small = sum(1 for n in range(1, 9) for ms in classes[n]
                if results[ms][0] and len(set(ms)) < 6)
    print("classes with < 6 distinct lines and an admissible orientation:", small,
          "- all excluded by the formal test alone")
    assert small > 0
    section3(classes, results)
    section4()
    section5()
    print("ALL CHECKS PASSED (fano_tafel.py)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
