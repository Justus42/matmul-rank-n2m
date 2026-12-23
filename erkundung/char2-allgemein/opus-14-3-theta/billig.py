"""Cheap (alpha = 0) collision relations over a binary kernel plane K.

Setting (see opus-14-3-theta.md, section 4):  A = F_2^3, K = F_2^2.
A relation  sum_{R in A\\0} R (x) w_R = 0  with all w_R in K has the form
w_R = x(R) + x0 with x: A -> K linear and x0 in K (Lemma H; checked below
by brute force).  P != Q are the two collision points, w_P, w_Q != 0.
Every other R with w_R != 0 gives a pure path R (x) w_R in V.
f_1 <= 1 forbids two different pure paths over the same line <k>.
Pure paths lie in B = direct sum of the B_c, so pure paths of different
colours are different elements of V even at the same point.
"""
from itertools import product, combinations

A = [a for a in range(1, 8)]          # nonzero points of F_2^3 as bitmasks
KN = [1, 2, 3]                       # nonzero elements of K = F_2^2


def lin_maps():
    # x: A -> K given by images of e1, e2, e4
    for imgs in product(range(4), repeat=3):
        def x(r, imgs=imgs):
            v = 0
            for i in range(3):
                if r >> i & 1:
                    v ^= imgs[i]
            return v
        yield imgs, x


def lemma_h_check():
    """All solutions w: A\\0 -> K of sum R (x) w_R = 0 are affine."""
    sols = set()
    for w in product(range(4), repeat=7):
        tot = [0, 0]                 # tot[j] = sum of R over R with bit j of w_R
        for r, wr in zip(A, w):
            for j in range(2):
                if wr >> j & 1:
                    tot[j] ^= r
        if tot == [0, 0]:
            sols.add(w)
    aff = set()
    for imgs, x in lin_maps():
        for x0 in range(4):
            aff.add(tuple(x(r) ^ x0 for r in A))
    return len(sols), sols == aff


def single_relations():
    """All admissible cheap relations, keyed by (P, Q)."""
    out = {}
    for imgs, x in lin_maps():
        rank = len({x(r) for r in range(8)})          # 1, 2 or 4 values
        rank = {1: 0, 2: 1, 4: 2}[rank]
        for x0 in range(4):
            w = {r: x(r) ^ x0 for r in A}
            for P, Q in combinations(A, 2):
                if w[P] == 0 or w[Q] == 0:
                    continue
                pure = [(r, w[r]) for r in A if r not in (P, Q) and w[r]]
                ks = [k for _, k in pure]
                if len(ks) != len(set(ks)):
                    continue
                typ = ('kollinear' if rank == 1 else 'rang2') if pure else 'leer'
                out.setdefault((P, Q), set()).add(
                    (typ, w[P], w[Q], tuple(sorted(pure))))
    return out


def rank_gf2(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def tensor(r, k):
    # r (x) k in A (x) K as a 6-bit mask: bit 2*i + j for r_i * k_j
    v = 0
    for i in range(3):
        for j in range(2):
            if (r >> i & 1) and (k >> j & 1):
                v |= 1 << (2 * i + j)
    return v


def kernel_part(t, P, Q):
    """dim of the span of the colour components P(x)w_P, Q(x)w_Q, R(x)w_R."""
    vecs = [tensor(P, t[1]), tensor(Q, t[2])] + [tensor(r, k) for r, k in t[3]]
    return rank_gf2(vecs)


def consistent(pures):
    """pures: set of (colour, R, k); at most one element over each k."""
    by_k = {}
    for c, r, k in pures:
        by_k.setdefault(k, set()).add((c, r))
    return all(len(s) == 1 for s in by_k.values())


def main():
    n, ok = lemma_h_check()
    print('Lemma H: solutions', n, 'all affine', ok)
    rel = single_relations()
    types = {}
    for (P, Q), s in rel.items():
        for t in s:
            types.setdefault(t[0], 0)
            types[t[0]] += 1
            if t[0] == 'kollinear':
                assert t[1] == t[2] and len(t[3]) == 1 and t[3][0][0] == P ^ Q
            if t[0] == 'rang2':
                assert len(t[3]) == 3 and {k for _, k in t[3]} == set(KN)
            assert t[0] != 'leer'
    print('admissible single relations by type (over all P<Q):', sorted(types.items()))
    kp = {}
    for (P, Q), st in rel.items():
        for t in st:
            kp.setdefault(t[0], set()).add(kernel_part(t, P, Q))
    print('dim of the kernel part D_c cap A(x)K forced by the relation:',
          sorted((k, sorted(v)) for k, v in kp.items()))

    # pi' = 5 triangle: colour c between the two packet points other than P_c
    for coll in (False, True):
        tri = [(a, b, c) for a in A for b in A for c in A
               if len({a, b, c}) == 3 and ((a ^ b ^ c) == 0) == coll]
        summary = {}
        for Pt in tri:
            pairs = [tuple(sorted((Pt[1], Pt[2]))), tuple(sorted((Pt[0], Pt[2]))),
                     tuple(sorted((Pt[0], Pt[1])))]
            for j in (1, 2, 3):
                for cols in combinations(range(3), j):
                    for choice in product(*[sorted(rel[pairs[c]]) for c in cols]):
                        pures = set()
                        for t, c in zip(choice, cols):
                            pures |= {(c, r, k) for r, k in t[3]}
                        if not consistent(pures):
                            continue
                        hull = 11 * (3 - j) + sum(
                            6 + kernel_part(t, *pairs[c]) for t, c in zip(choice, cols))
                        key = (j, tuple(sorted(t[0] for t in choice)), len(pures), hull)
                        summary[key] = summary.get(key, 0) + 1
        print('triangle, packet points collinear =', coll)
        for key in sorted(summary):
            print('   cheap colours %d, types %s, distinct pure paths %d, '
                  'hull bound %d (%s 28): %d'
                  % (key[0], key[1], key[2], key[3],
                     '>' if key[3] > 28 else '<=', summary[key]))

    # (u,d_Omega,q) = (0,0,1): one cheap colour, the other one full (>= 10)
    one = {}
    for (P, Q), st in rel.items():
        for t in st:
            beta = 6 + 10 + max(8, 5 + kernel_part(t, P, Q))
            one[(t[0], beta)] = one.get((t[0], beta), 0) + 1
    print('same pair, exactly one colour cheap')
    for key in sorted(one):
        print('   type %s, beta bound %d (%s 24): %d'
              % (key + ('>' if key[1] > 24 else '<=', one[key])))
    # (u,d_Omega,q) = (0,0,1): two collision colours on the same pair (P,Q)
    summary = {}
    for (P, Q), s in rel.items():
        for t1, t2 in product(sorted(s), repeat=2):
            pures = ({(1, r, k) for r, k in t1[3]}
                     | {(2, r, k) for r, k in t2[3]})
            if not consistent(pures):
                continue
            beta = 6 + sum(max(8, 5 + kernel_part(t, P, Q)) for t in (t1, t2))
            key = (tuple(sorted((t1[0], t2[0]))), len(pures),
                   'same k' if t1[1] == t2[1] else 'different k', beta)
            summary[key] = summary.get(key, 0) + 1
    print('same pair, both colours cheap')
    for key in sorted(summary):
        print('   types %s, distinct pure paths %d, %s at P, beta bound %d '
              '(%s 24): %d' % (key + ('>' if key[3] > 24 else '<=', summary[key])))


if __name__ == '__main__':
    main()
