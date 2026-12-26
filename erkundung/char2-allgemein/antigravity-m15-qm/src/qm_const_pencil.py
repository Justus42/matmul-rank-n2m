#!/usr/bin/env python3
"""Exact register of constant binary quadric pencils (Q0, Q1) for B* >= 27
(covering u=0, h=5, c=5 branch of 15.10 (0,2,0) and 15.9 (0,1,1)).

Model (chatgpt-m15-theta.md §5.3-5.4):
  Q(v) = Q0 + z*Q1,  Q0, Q1 in Sym^2(A*) (x) H0,  dim H0 = 5.
  E_p = span{Q0(p), Q1(p)} <= H0,  R_E = dim sum_p E_p <= 5.
  L_p = ann(E_p) <= H0*,  B* = dim sum_p p^2 (x) L_p = 30 - sum_p dim E_p + R_E.

For B* = 28: sum_p dim E_p - R_E = 2  (ker(oplus E_p -> H0) = <Q0, Q1>, dim 2).
For B* = 27: sum_p dim E_p - R_E = 3  (ker = <Q0, Q1, r>, dim 3; r in free \\ 0).
  (Note: R_E >= 3 is necessary for polar rank 3, so sum_p dim E_p in {5,6,7,8}.)

Note: For B* = 28, no nonzero Qs in <Q0, Q1> can be pure-diagonal (square).
For B* = 27, a pure-diagonal Qs of rank 2 or 3 is forbidden (Hamming image dim = 4 > 3),
while rank 1 (Qs(p) = ell(p)*h0) has Hamming image dim = 3 and MUST be kept!

Usage: python3 -I qm_const_pencil.py [--min-b 27] [--false-polar2]
"""
import sys
from collections import Counter
from itertools import combinations, permutations, product
from functools import reduce as fold
from operator import xor


def rank(xs):
    b = {}
    for x in xs:
        while x:
            k = x.bit_length() - 1
            if k in b:
                x ^= b[k]
            else:
                b[k] = x
                break
    return len(b)


def reduce_vec(x, b):
    for k in sorted(b, reverse=True):
        if x >> k & 1:
            x ^= b[k]
    return x


def basis(xs):
    b = {}
    for x in xs:
        y = reduce_vec(x, b)
        if y:
            b[y.bit_length() - 1] = y
    return b


def dot(x, y):
    return (x & y).bit_count() & 1


def cross(a, b):
    return (
        (((a >> 1 & 1) * (b >> 2 & 1)) ^ ((a >> 2 & 1) * (b >> 1 & 1)))
        | ((((a >> 2 & 1) * (b & 1)) ^ ((a & 1) * (b >> 2 & 1))) << 1)
        | ((((a & 1) * (b >> 1 & 1)) ^ ((a >> 1 & 1) * (b & 1))) << 2)
    )


def apply_gl(a, x):
    return (a[0] if x & 1 else 0) ^ (a[1] if x & 2 else 0) ^ (a[2] if x & 4 else 0)


GL3 = [
    tuple(apply_gl(a, x) for x in range(1, 8))
    for a in product(range(1, 8), repeat=3)
    if rank(a) == 3
]
GL2_PERMS = list(permutations((1, 2, 3)))


def rnk_of_type(x):
    return 0 if x == 0 else (2 if x == 4 else 1)


def base_quot(t):
    """Return (cols_reduced, dim_free) modulo the 2 mandatory sum-zero relations."""
    cols = []
    c = 0
    for a in t:
        if a == 0:
            cols.append((0, 0))
        elif a == 4:
            cols.append((1 << c, 1 << (c + 1)))
            c += 2
        else:
            cols.append(((1 << c) if a & 1 else 0, (1 << c) if a & 2 else 0))
            c += 1
    S = basis([
        fold(xor, (x[0] for x in cols), 0),
        fold(xor, (x[1] for x in cols), 0),
    ])
    if len(S) != 2:
        return None, 0
    piv = set(S)
    free = [i for i in range(c) if i not in piv]

    def red(x):
        x = reduce_vec(x, S)
        return sum(((x >> i) & 1) << j for j, i in enumerate(free))

    z = [(red(a), red(b)) for a, b in cols]
    if any(rank(x) != rnk_of_type(a) for a, x in zip(t, z)):
        return None, 0
    return z, len(free)


def quot_by_line(z, dim_free, r_vec, t):
    """Quotient z (living in F2^dim_free) by the 1-dim line <r_vec>."""
    piv = r_vec.bit_length() - 1
    free2 = [i for i in range(dim_free) if i != piv]

    def red(x):
        if x >> piv & 1:
            x ^= r_vec
        return sum(((x >> i) & 1) << j for j, i in enumerate(free2))

    z2 = [(red(a), red(b)) for a, b in z]
    if any(rank(x) != rnk_of_type(a) for a, x in zip(t, z2)):
        return None
    return z2


def polar(q, a, b):
    return q[a - 1] ^ q[b - 1] ^ q[(a ^ b) - 1]


def pmul(a, b):
    out = 0
    while b:
        i = (b & -b).bit_length() - 1
        out ^= a << i
        b &= b - 1
    return out


def generic_polar_rank(q0, q1):
    mat = [
        [((polar(q0, a, b) >> i) & 1) ^ (((polar(q1, a, b) >> i) & 1) << 1) for i in range(5)]
        for a, b in ((1, 2), (1, 4), (2, 4))
    ]
    for cs in combinations(range(5), 3):
        d = 0
        for perm in permutations(cs):
            d ^= pmul(pmul(mat[0][perm[0]], mat[1][perm[1]]), mat[2][perm[2]])
        if d:
            return 3
    for rs in combinations(range(3), 2):
        for cs in combinations(range(5), 2):
            d = pmul(mat[rs[0]][cs[0]], mat[rs[1]][cs[1]]) ^ pmul(mat[rs[0]][cs[1]], mat[rs[1]][cs[0]])
            if d:
                return 2
    return 1 if any(any(r) for r in mat) else 0


def is_square(q):
    return not any(polar(q, a, b) for a, b in ((1, 2), (1, 4), (2, 4)))


def upper(q, a, b):
    out = 0
    for i in range(3):
        if a >> i & 1 and b >> i & 1:
            out ^= q[(1 << i) - 1]
        for j in range(i + 1, 3):
            if a >> i & 1 and b >> j & 1:
                out ^= polar(q, 1 << i, 1 << j)
    return out


def normal_ranks(q0, q1):
    r15 = []
    r17 = []
    for a, b in product(range(1, 8), repeat=2):
        if a == b:
            continue
        C = (q0[a - 1], q1[b - 1], q1[a - 1] ^ polar(q0, a, b), q0[b - 1] ^ polar(q1, a, b))
        n = cross(a, b)
        for y in range(1, 32):
            if all(not dot(c, y) for c in C):
                v = sum(y << (5 * i) for i in range(3) if n >> i & 1)
                r15.append(v)
                v17 = v | (dot(upper(q0, b, a), y) << 15) | (dot(upper(q1, a, b), y) << 16)
                r17.append(v17)
    return rank(r15), rank(r17)


def main():
    min_b = 27
    false_polar2 = "--false-polar2" in sys.argv
    if "--min-b" in sys.argv:
        min_b = int(sys.argv[sys.argv.index("--min-b") + 1])
    max_sum = 5 + (30 - min_b)

    tuples = []
    def gen(idx, cur_sum, cur):
        if idx == 7:
            tuples.append(tuple(cur))
            return
        rem = max_sum - cur_sum
        for val in (0, 1, 2, 3, 4):
            rv = rnk_of_type(val)
            if rv <= rem:
                cur.append(val)
                gen(idx + 1, cur_sum + rv, cur)
                cur.pop()

    gen(0, 0, [])
    unseen = set(tuples)
    print(f"MIN_B={min_b} MAX_SUM={max_sum} raw_tuples={len(unseen)}")

    stats = Counter()
    by_b_models = Counter()
    by_b_polar = Counter()
    by_b_norm15 = Counter()
    sq_ranks_b27 = Counter()
    orb_count = 0

    def check_model(t, z, b_star, r_e):
        by_b_models[b_star] += 1
        q0, q1 = zip(*z)
        # Check independence of Q0, Q1
        if rank([fold(xor, (a << (5 * i) for i, a in enumerate(q0)), 0),
                 fold(xor, (a << (5 * i) for i, a in enumerate(q1)), 0)]) < 2:
            stats["dep_q"] += 1
            return
        pr = generic_polar_rank(q0, q1)
        need_pr = 2 if false_polar2 else 3
        if pr < need_pr:
            stats[f"b{b_star}_polar_{pr}"] += 1
            return
        by_b_polar[b_star] += 1
        sq_info = [rank(q) for q in (q0, q1, tuple(a ^ b for a, b in zip(q0, q1))) if is_square(q)]
        if sq_info:
            stats[f"b{b_star}_has_sq"] += 1
            if b_star == 27:
                for sr in sq_info:
                    sq_ranks_b27[sr] += 1
            # Pure-diagonal rank >= 2 is impossible even at B*=27 (Hamming dim 4 > 3)
            if any(sr >= 2 for sr in sq_info) or b_star == 28:
                stats[f"b{b_star}_sq_kill"] += 1
                return
        rn15, rn17 = normal_ranks(q0, q1)
        if rn15 == 15:
            by_b_norm15[b_star] += 1
            stats[f"b{b_star}_norm17_{rn17}"] += 1
        else:
            stats[f"b{b_star}_norm15_{rn15}"] += 1

    while unseen:
        t = min(unseen)
        orbit = {
            tuple(perm[t[p - 1] - 1] if 1 <= t[p - 1] <= 3 else t[p - 1] for p in a)
            for a in GL3
            for perm in GL2_PERMS
        }
        unseen.difference_update(orbit)
        orb_count += 1

        z0, dim_free = base_quot(t)
        if z0 is None:
            stats["invalid_quot"] += 1
            continue
        sum_dim = sum(rnk_of_type(x) for x in t)
        # B* = 30 - sum_dim + R_E
        # Case 1: dim ker = 2 => R_E = dim_free = sum_dim - 2 => B* = 28
        if dim_free <= 5 and 30 - sum_dim + dim_free >= min_b:
            b_star = 30 - sum_dim + dim_free
            check_model(t, z0, b_star, dim_free)
        # Case 2: dim ker = 3 => R_E = dim_free - 1 = sum_dim - 3 => B* = 27
        if min_b <= 27 and 3 <= dim_free - 1 <= 5 and 30 - sum_dim + (dim_free - 1) == 27:
            seen_z2 = set()
            for r_vec in range(1, 1 << dim_free):
                z2 = quot_by_line(z0, dim_free, r_vec, t)
                if z2 is None:
                    continue
                # Deduplicate isomorphic quotients by row-echelon of the (2*7) bit-matrix?
                # Keep exact count up to row-space GL(5) is tricky, so canonicalize by basis order of first appearance!
                q0, q1 = zip(*z2)
                # Canonicalize by mapping the first 5 independent vectors among (q0[0], q1[0], ...) to e0..e4
                pivs = {}
                remap = []
                for vec in (v for pair in z2 for v in pair):
                    x = vec
                    while x:
                        k = x.bit_length() - 1
                        if k in pivs:
                            x ^= pivs[k]
                        else:
                            pivs[k] = x
                            remap.append(vec)
                            break
                # Build linear map sending remap -> e_i (pad if rank < 5)
                if len(remap) < 3:
                    continue
                # Solve A * remap[j] = e_j
                r_e = len(remap)
                # Just use tuple of dot products? No, build inverse of matrix with columns remap
                inv_rows = [0] * dim_free
                M = [(remap[j] if j < r_e else 0) | (1 << (dim_free + j)) for j in range(dim_free - 1)]
                # Better: Gaussian elimination directly on columns
                cols_m = []
                for j in range(r_e):
                    cols_m.append((remap[j], 1 << j))
                # Complete basis if r_e < dim_free - 1
                for i in range(dim_free - 1):
                    if len(cols_m) == dim_free - 1:
                        break
                    x = 1 << i
                    if rank([c[0] for c in cols_m] + [x]) > len(cols_m):
                        cols_m.append((x, 1 << len(cols_m)))
                # Express every vector in remap-basis
                n_b = dim_free - 1
                aug = []
                for i in range(n_b):
                    row = 0
                    for j in range(n_b):
                        if cols_m[j][0] >> i & 1:
                            row |= 1 << j
                    aug.append(row | (1 << (n_b + i)))
                # RREF
                for col in range(n_b):
                    p = next(r for r in range(col, n_b) if aug[r] >> col & 1)
                    aug[col], aug[p] = aug[p], aug[col]
                    for r in range(n_b):
                        if r != col and (aug[r] >> col & 1):
                            aug[r] ^= aug[col]
                def to_canon(v):
                    out = 0
                    for i in range(n_b):
                        row_inv = aug[i] >> n_b
                        if dot(row_inv, v):
                            out |= 1 << i
                    return out
                key = tuple((to_canon(a), to_canon(b)) for a, b in z2)
                if key in seen_z2:
                    continue
                seen_z2.add(key)
                check_model(t, key, 27, r_e)

    print(f"ORBITS={orb_count}")
    print(f"BY_B_MODELS={dict(sorted(by_b_models.items()))}")
    print(f"BY_B_POLAR_OK={dict(sorted(by_b_polar.items()))}")
    print(f"BY_B_NORM15_OK={dict(sorted(by_b_norm15.items()))}")
    print(f"SQ_RANKS_B27={dict(sorted(sq_ranks_b27.items()))}")
    print(f"STATS={dict(sorted(stats.items()))}")

    if false_polar2:
        print(f"COUNTERCHECK_FALSE_POLAR2 b28_polar={by_b_polar[28]} b27_polar={by_b_polar[27]}")
        sys.exit(7)


if __name__ == "__main__":
    main()
