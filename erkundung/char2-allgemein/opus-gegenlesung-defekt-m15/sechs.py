"""Independent recomputation of the six-dimensional quotient test (Dot, section 6.2, rank test (3)).

Setting (profile C, marked seed with N = j = 9): X/U = X1 (+) X2, both of dimension 3.  X_c has a basis
e_0, e_1, e_2 whose vectors are assigned to Fano points f_c[0..2] (a multiset).  C_{c,Q} is the span of
the basis vectors assigned to Q.  Q_1 = (+)_Q (A/<Q>) (x) C_{1,Q}, Q_2 likewise, both of dimension 6.
A candidate is (u, v) in Z with u != 0 in a single C_{1,Q'}, v != 0 in a single C_{2,R'}, Q' != R';
it gives alpha = [R'] (x) u in Q_1 and beta = [Q'] (x) v in Q_2.  Test (3): the alphas of all
candidates span Q_1 and the betas span Q_2.  Z runs over all subspaces of F_2^6 of dimension 3 or 4
whose two projections to F_2^3 are onto.

This program shares no code with six.cpp: subspaces are enumerated as reduced row echelon forms, and
A/<Q> is coordinatised by two linear forms vanishing on Q instead of reducing tensors modulo F_c.
"""
import sys
from itertools import combinations_with_replacement, product

POINTS = range(1, 8)


def dot(a, b):
    return bin(a & b).count("1") & 1


# two linear forms on F_2^3 that vanish exactly on <Q>: a basis of the annihilator of Q
ANN = {}
for Q in POINTS:
    forms = [g for g in POINTS if dot(g, Q) == 0]
    ANN[Q] = (forms[0], next(g for g in forms[1:] if g != forms[0]))


def rank(vs):
    rows = []
    for v in vs:
        for r in rows:
            v = min(v, v ^ r)
        if v:
            rows.append(v)
    return len(rows)


def rref_subspaces(n, k):
    """All k-dimensional subspaces of F_2^n, as tuples of their 2^k elements (reduced row echelon)."""
    out = []
    for pivots in combinations_with_replacement(range(n), k):
        if len(set(pivots)) < k or list(pivots) != sorted(pivots):
            continue
        # row i has leading bit pivots[i] (bit positions counted from 0), free bits are lower
        # positions that are not pivots
        free = [[b for b in range(pivots[i]) if b not in pivots] for i in range(k)]
        for choice in product(*[range(1 << len(f)) for f in free]):
            rows = []
            for i in range(k):
                v = 1 << pivots[i]
                for t, b in enumerate(free[i]):
                    if (choice[i] >> t) & 1:
                        v |= 1 << b
                rows.append(v)
            elems = {0}
            for r in rows:
                elems |= {x ^ r for x in elems}
            out.append(tuple(sorted(elems)))
    return out


def surjective_both(Z):
    return rank([z & 7 for z in Z]) == 3 and rank([z >> 3 for z in Z]) == 3


def main():
    subspaces = {}
    for k in (3, 4):
        allk = rref_subspaces(6, k)
        assert len(set(allk)) == len(allk)
        subspaces[k] = [Z for Z in allk if surjective_both(Z)]
    print("subspaces of F_2^6: dim 3 total %d, dim 4 total %d"
          % (len(rref_subspaces(6, 3)), len(rref_subspaces(6, 4))))
    print("with both projections onto: dim 3: %d, dim 4: %d" % (len(subspaces[3]), len(subspaces[4])))
    allocs = list(combinations_with_replacement(POINTS, 3))
    print("allocations per colour: %d" % len(allocs))

    def point_of(alloc, x):
        pts = {alloc[i] for i in range(3) if (x >> i) & 1}
        return pts.pop() if len(pts) == 1 else 0

    def vec(alloc, Qown, Rother, x):
        # [Rother] (x) x in (+)_Q (A/<Q>) (x) C_Q, coordinates (2i, 2i+1) for basis vector i
        l1, l2 = ANN[Qown]
        out = 0
        for i in range(3):
            if (x >> i) & 1:
                out |= (dot(l1, Rother) << (2 * i)) | (dot(l2, Rother) << (2 * i + 1))
        return out

    pts = {a: [point_of(a, x) for x in range(8)] for a in allocs}
    tested = passed_alpha = passed_both = 0
    best = {3: [0, 0], 4: [0, 0]}
    for a1 in allocs:
        p1 = pts[a1]
        for a2 in allocs:
            p2 = pts[a2]
            table = {}
            for u in range(1, 8):
                for v in range(1, 8):
                    Q, R = p1[u], p2[v]
                    if Q and R and Q != R:
                        table[u | (v << 3)] = (vec(a1, Q, R, u), vec(a2, R, Q, v))
            for k in (3, 4):
                for Z in subspaces[k]:
                    tested += 1
                    cand = [table[z] for z in Z if z in table]
                    ra = rank([c[0] for c in cand])
                    rb = rank([c[1] for c in cand])
                    best[k][0] = max(best[k][0], ra)
                    best[k][1] = max(best[k][1], min(ra, rb))
                    if ra == 6:
                        passed_alpha += 1
                        if rb == 6:
                            passed_both += 1
    print("tested %d, alpha rank six %d, both ranks six %d" % (tested, passed_alpha, passed_both))
    for k in (3, 4):
        print("dim Z = %d: largest alpha rank %d, largest min(alpha rank, beta rank) %d" % (k, best[k][0], best[k][1]))
    # counter-check: without the condition (u, v) in Z the test must be passable, otherwise it
    # would reject everything for a trivial reason
    free = 0
    for a1 in allocs:
        for a2 in allocs:
            p1, p2 = pts[a1], pts[a2]
            cand = [(vec(a1, p1[u], p2[v], u), vec(a2, p2[v], p1[u], v))
                    for u in range(1, 8) for v in range(1, 8) if p1[u] and p2[v] and p1[u] != p2[v]]
            if rank([c[0] for c in cand]) == 6 and rank([c[1] for c in cand]) == 6:
                free += 1
    print("counter-check without Z: allocation pairs with both ranks six: %d of %d" % (free, len(allocs) ** 2))
    return 0 if passed_both == 0 and free > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
