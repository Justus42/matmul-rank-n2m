#!/usr/bin/env python3
"""Numeric probe of the two-kernel bound (I1)/(P7) and of (P_s) on decompositions with dim D >= 2.

Outside the stages, unverified, no status.

Companion to erkundung/n2n/chatgpt-n4-beweisfassung.md, section 3.4, and to
erkundung/n2n/chatgpt-moonshot-n4-alle-m.md, inequality (P5). The proofs of
(I1), (P7) and (P_s) do not use n = 4 or the length r. For a decomposition of
<n,2,m> with common kernel D of dimension s >= 2 they read

    (P7)   dim(E_y(X) + E_y'(X)) >= 2n - 1      for independent y, y' in D,
    (P_s)  dim sum_{y in D} E_y(X) >= s + 2n - 3,
    (P*)   dim U_* >= 2n - 3                     (this is (P5) for n = 4),
    (K*)   s <= m - (2n - 3)                     (this is (K5) for n = 4).

Decompositions with s >= 2 are built here in two ways:

  * column direct sums: the blocks given on the command line act on disjoint
    groups of columns of B and C, with the same n;
  * flips: random flip moves (a (x) b (x) c + a (x) b' (x) c' =
    a (x) (b + b') (x) c + a (x) b' (x) (c' - c), in any of the six slot
    orders) that keep the length and destroy the block shape. Every variant is
    compared exactly, over the integers, with the matrix multiplication tensor.

All ranks are computed after replacing z by a random element of F_p,
p = 2^31 - 1 (two values of z per variant; both must agree). With --symbolic
the identities (S_y), (R), (QS) are in addition evaluated exactly over K(z) by
probe_identities.probe for every variant.

Usage:
    python3 kernel_pairs.py [--flips N] [--variants V] [--seed S]
                            [--symbolic] [--char P] BLOCK [BLOCK ...]
    BLOCK is "strassen" or a JSON file in the format of verfahren/README.md.

Exit code 0 if no bound is violated, 1 otherwise. Standard library only,
unless --symbolic is given (then sympy, through probe_identities.py).
"""
import argparse
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from normal_form import P, nullspace, rank  # noqa: E402


def strassen_block():
    """Strassen's seven products as integer matrices (u: 2x2, v: 2x2, w: 2x2)."""
    def mat(entries):
        out = [[0, 0], [0, 0]]
        for i, j, c in entries:
            out[i][j] = c
        return out

    raw = [
        ([(0, 0, 1), (1, 1, 1)], [(0, 0, 1), (1, 1, 1)], [(0, 0, 1), (1, 1, 1)]),
        ([(1, 0, 1), (1, 1, 1)], [(0, 0, 1)], [(1, 0, 1), (1, 1, -1)]),
        ([(0, 0, 1)], [(0, 1, 1), (1, 1, -1)], [(0, 1, 1), (1, 1, 1)]),
        ([(1, 1, 1)], [(1, 0, 1), (0, 0, -1)], [(0, 0, 1), (1, 0, 1)]),
        ([(0, 0, 1), (0, 1, 1)], [(1, 1, 1)], [(0, 0, -1), (0, 1, 1)]),
        ([(1, 0, 1), (0, 0, -1)], [(0, 0, 1), (0, 1, 1)], [(1, 1, 1)]),
        ([(0, 1, 1), (1, 1, -1)], [(1, 0, 1), (1, 1, 1)], [(0, 0, 1)]),
    ]
    return 2, 2, [(mat(u), mat(v), mat(w)) for u, v, w in raw]


def load_block(name):
    if name == 'strassen':
        return strassen_block()
    import json
    data = json.load(open(name))
    if data['k'] != 2:
        raise SystemExit('expected a decomposition of <n,2,m>: ' + name)
    terms = [tuple([[int(x) for x in row] for row in prod[key]] for key in ('u', 'v', 'w'))
             for prod in data['products']]
    return data['n'], data['m'], terms


def column_sum(blocks):
    """Direct sum over disjoint column groups. Terms are returned as flat integer tuples."""
    n = blocks[0][0]
    if any(b[0] != n for b in blocks):
        raise SystemExit('all blocks need the same n')
    m = sum(b[1] for b in blocks)
    terms = []
    offset = 0
    for _, mb, block_terms in blocks:
        for u, v, w in block_terms:
            flat_u = tuple(u[i][k] for i in range(n) for k in range(2))
            flat_v = tuple(v[k][j - offset] if offset <= j < offset + mb else 0 for k in range(2) for j in range(m))
            flat_w = tuple(w[i][j - offset] if offset <= j < offset + mb else 0 for i in range(n) for j in range(m))
            terms.append((flat_u, flat_v, flat_w))
        offset += mb
    return n, m, terms


def is_matmul(n, m, terms):
    """Exact comparison with the tensor of <n,2,m> over the integers."""
    for i in range(n):
        for k in range(2):
            for k2 in range(2):
                for j in range(m):
                    acc = [0] * (n * m)
                    for u, v, w in terms:
                        c = u[i * 2 + k] * v[k2 * m + j]
                        if c:
                            for e in range(n * m):
                                if w[e]:
                                    acc[e] += c * w[e]
                    want = [0] * (n * m)
                    if k == k2:
                        want[i * m + j] = 1
                    if acc != want:
                        return False
    return True


def random_flips(terms, count, rnd):
    """Apply `count` random flips. Flips that would create a zero factor are skipped."""
    terms = [list(t) for t in terms]
    done = 0
    attempts = 0
    neg = lambda vec: tuple(-x for x in vec)
    while done < count and attempts < 200 * count + 1000:
        attempts += 1
        slot = rnd.randrange(3)
        i, j = rnd.sample(range(len(terms)), 2)
        if terms[j][slot] == neg(terms[i][slot]):
            other = (slot + 1) % 3
            terms[j][slot] = terms[i][slot]
            terms[j][other] = neg(terms[j][other])
        if terms[j][slot] != terms[i][slot]:
            continue
        p, q = [s for s in range(3) if s != slot]
        if rnd.randrange(2):
            p, q = q, p
        new_ip = tuple(x + y for x, y in zip(terms[i][p], terms[j][p]))
        new_jq = tuple(y - x for x, y in zip(terms[i][q], terms[j][q]))
        if not any(new_ip) or not any(new_jq):
            continue
        terms[i][p] = new_ip
        terms[j][q] = new_jq
        done += 1
    return [tuple(t) for t in terms], done


def analyse(n, m, terms, rnd):
    """Return s, rank of each E_y, dim sum_D E_y(X), dim U_* and the smallest dim(E_y(X) + E_y'(X)) seen."""
    r = len(terms)
    z = rnd.randrange(2, P)
    a = [[(u[i * 2] + u[i * 2 + 1] * z) % P for i in range(n)] for (u, _, _) in terms]
    b = [[(-v[j] * z + v[m + j]) % P for j in range(m)] for (_, v, _) in terms]
    while True:
        x0 = [1] + [rnd.randrange(P) for _ in range(n - 1)]
        u0 = [sum(a[t][i] * x0[i] for i in range(n)) % P for t in range(r)]
        if all(u0):
            break
    rows = []
    for i in range(1, n):
        for t in range(r):
            row = [a[t][i] * b[t][j] % P for j in range(m)]
            for i2 in range(1, n):
                row += [(-u0[t] * b[t][j]) % P if i2 == i else 0 for j in range(m)]
            rows.append(row)
    kernel = nullspace(rows, m * n)
    s = len(kernel)
    images = []                                   # for each basis vector y of D: the n columns of E_y
    for vec in kernel:
        y = vec[:m]
        cols = [None] + [vec[m * i: m * (i + 1)] for i in range(1, n)]
        cols[0] = [(y[c] - sum(x0[k] * cols[k][c] for k in range(1, n))) % P for c in range(m)]
        images.append(cols)
    ranks_e = [rank(cols) for cols in images]
    d_basis = [vec[:m] for vec in kernel]
    span_all = [col for cols in images for col in cols]
    dim_all = rank(span_all) if span_all else 0
    if s:
        assert rank(span_all + d_basis) == dim_all, 'D is not contained in the span of the images'
    min_pair = None
    if s >= 2:
        # Planes D' in D: all pairs of basis vectors and six random planes. The sum
        # E_y(X) + E_y'(X) depends only on the plane spanned by y and y'.
        unit = lambda i: [1 if t == i else 0 for t in range(s)]
        planes = [(unit(i), unit(j)) for i, j in itertools.combinations(range(s), 2)]
        for _ in range(6):
            planes.append(([rnd.randrange(P) for _ in range(s)], [rnd.randrange(P) for _ in range(s)]))
        for c1, c2 in planes:
            if rank([c1, c2]) < 2:
                continue
            vectors = []
            for coeff in (c1, c2):
                for k in range(n):
                    vectors.append([sum(coeff[i] * images[i][k][c] for i in range(s)) % P for c in range(m)])
            dim_pair = rank(vectors)
            min_pair = dim_pair if min_pair is None else min(min_pair, dim_pair)
    return dict(s=s, ranks_e=ranks_e, dim_all=dim_all, dim_ustar=dim_all - s, min_pair=min_pair)


def main():
    parser = argparse.ArgumentParser(description='Probe (P7), (P_s), (P5) on decompositions with dim D >= 2.')
    parser.add_argument('blocks', nargs='+', help='"strassen" or JSON files; blocks act on disjoint column groups')
    parser.add_argument('--flips', type=int, default=0, help='number of random flips per variant (default 0)')
    parser.add_argument('--variants', type=int, default=1, help='number of flipped variants (default 1)')
    parser.add_argument('--seed', type=int, default=1, help='seed for flips and for the specialisation of z')
    parser.add_argument('--symbolic', action='store_true', help='also run probe_identities.probe over K(z)')
    parser.add_argument('--char', type=int, default=0, help='characteristic for --symbolic (default 0)')
    args = parser.parse_args()

    n, m, base = column_sum([load_block(name) for name in args.blocks])
    names = ' + '.join(os.path.basename(name) for name in args.blocks)
    print('%s: n=%d m=%d r=%d; bounds for s >= 2: (P7) >= %d, (P_s) >= s + %d, (P*) dim U_* >= %d, (K*) s <= %d'
          % (names, n, m, len(base), 2 * n - 1, 2 * n - 3, 2 * n - 3, m - (2 * n - 3)))
    variants = [('direct sum' if len(args.blocks) > 1 else 'as given', base)]
    if args.flips:
        for index in range(args.variants):
            flipped, done = random_flips(base, args.flips, random.Random(1000 * args.seed + index))
            variants.append(('%d flips, variant %d' % (done, index + 1), flipped))

    all_ok = True
    for label, terms in variants:
        if not is_matmul(n, m, terms):
            print('    %-22s NOT a decomposition of <%d,2,%d>' % (label, n, m))
            all_ok = False
            continue
        runs = [analyse(n, m, terms, random.Random(77 * args.seed + shift)) for shift in (0, 1)]
        res = runs[0]
        stable = all(run == res for run in runs)
        s = res['s']
        ok = stable and all(rk == n for rk in res['ranks_e'])
        verdicts = []
        if s >= 2:
            checks = [('(P7)', res['min_pair'] >= 2 * n - 1), ('(P_s)', res['dim_all'] >= s + 2 * n - 3),
                      ('(P*)', res['dim_ustar'] >= 2 * n - 3), ('(K*)', s <= m - (2 * n - 3))]
            ok = ok and all(c for _, c in checks)
            verdicts = ['%s %s' % (name, 'ok' if c else 'FAIL') for name, c in checks]
        coeff = max(abs(x) for t in terms for part in t for x in part)
        print('    %-22s max|coeff|=%d  s=%d  dim sum E_y(X)=%s  dim U_*=%s  min dim(E_y(X)+E_y\'(X))=%s  %s%s'
              % (label, coeff, s, res['dim_all'], res['dim_ustar'],
                 '-' if res['min_pair'] is None else res['min_pair'],
                 ', '.join(verdicts) if verdicts else 'no pair to probe',
                 '' if stable else '  UNSTABLE under z'))
        all_ok = all_ok and ok
        if args.symbolic:
            from sympy import GF, QQ
            import probe_identities
            K = QQ.frac_field(probe_identities.z) if args.char == 0 else GF(args.char).frac_field(probe_identities.z)
            nested = [([[u[i * 2 + k] for k in range(2)] for i in range(n)],
                       [[v[k * m + j] for j in range(m)] for k in range(2)],
                       [[w[i * m + j] for j in range(m)] for i in range(n)]) for u, v, w in terms]
            field = 'Q(z)' if args.char == 0 else 'GF(%d)(z)' % args.char
            all_ok = probe_identities.probe(n, m, nested, K, '    symbolic, %s, %s' % (label, field)) and all_ok
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
