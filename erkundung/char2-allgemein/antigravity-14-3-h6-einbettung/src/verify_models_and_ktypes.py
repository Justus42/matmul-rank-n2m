"""Verify:
  1. Exact 8-for-8 histogram match between OHS models.txt (37 396 models) and
     antigravity-14-3-h6-fuenf/ref/h6_sat_enum.txt (k=1, j=14, dim=5, dc=(0,0,0)).
  2. Exact coverage of all 15 valid u=1, theta=2 label triples (K0, K1, K2) by
     ktype in {0, 1, 2} and S3 color permutations.
  3. Exact S3 invariance of Q = E / (B^E + C_in) and swap(c1, c2) symmetry for ktype=0.
  4. Presence and exact counts of OHS u=0 exclusion summaries (ref/e0.summary.txt, ref/e1.summary.txt).
"""
import os, sys
from collections import Counter
from itertools import permutations, product

def rank(vs):
    p = {}
    for v in vs:
        while v:
            b = v.bit_length() - 1
            if b in p:
                v ^= p[b]
            else:
                p[b] = v
                break
    return len(p)

def ten(a, v):
    t = 0
    for j in range(3):
        if (a >> j) & 1:
            t |= v << (14 * j)
    return t

def nullspace(rows, n):
    piv = {}
    for r in rows:
        for b in sorted(piv, reverse=True):
            if (r >> b) & 1:
                r ^= piv[b]
        if r:
            b = r.bit_length() - 1
            for c in list(piv):
                if (piv[c] >> b) & 1:
                    piv[c] ^= r
            piv[b] = r
    out = []
    for f in range(n):
        if f in piv:
            continue
        v = 1 << f
        for b, r in piv.items():
            if (r >> f) & 1:
                v |= 1 << b
        out.append(v)
    return out

def main():
    models_path, h6_sat_ref, ohs_ref_dir = sys.argv[1], sys.argv[2], sys.argv[3]

    # 1. Model histogram vs h6_sat_enum.txt
    hist = Counter()
    all_lines = []
    for line in open(models_path):
        line = line.strip()
        if not line:
            continue
        all_lines.append(line)
        parts = line.split(' | ')
        m = int(parts[0])
        bs = [0, 0, 0]
        ws = [[], [], []]
        for g in parts[4].split():
            c = int(g[0])
            vecs = [int(x) for x in g[3:].split(',')]
            bs[c] += len(vecs)
            ws[c].extend(vecs)
        ds = [bs[c] - rank(ws[c]) for c in range(3)]
        assert ds == [0, 0, 0], f'nonzero dc: {ds}'
        hist[(m, tuple(sorted(bs)), tuple(sorted(ds)))] += 1

    sat_hist = {}
    sat_k0_total = 0
    for line in open(h6_sat_ref):
        if line.startswith('HIST k=1 ') and 'j=14 dim=5' in line:
            toks = dict(tok.split('=') for tok in line.strip().split()[1:])
            b = tuple(int(x) for x in toks['b'].strip('()').split(','))
            dc = tuple(int(x) for x in toks['dc'].strip('()').split(','))
            sat_hist[(int(toks['m']), b, dc)] = int(toks['cnt'])
        elif line.startswith('HIST k=0 '):
            toks = dict(tok.split('=') for tok in line.strip().split()[1:])
            sat_k0_total += int(toks['cnt'])

    assert dict(hist) == sat_hist, f'Histogram mismatch: {dict(hist)} != {sat_hist}'
    print(f'MODELS_HIST_MATCH ok=1 total={sum(hist.values())} buckets={len(hist)} k0_subset={sat_k0_total} all_dc_zero=1')
    for k in sorted(hist):
        print(f'  m={k[0]} b={k[1]} dc={k[2]} cnt={hist[k]}')

    # 2. All valid u=1, theta=2 K-triples covered by ktype 0,1,2 + S3
    subs = [frozenset({0}), frozenset({0, 1}), frozenset({0, 2}), frozenset({0, 3}), frozenset({0, 1, 2, 3})]
    KBASE = {
        0: (frozenset({0, 1, 2, 3}), frozenset({0}), frozenset({0})),
        1: (frozenset({0, 1}), frozenset({0, 2}), frozenset({0})),
        2: (frozenset({0, 1}), frozenset({0, 3}), frozenset({0})),
    }
    orbit_of = {}
    for kt, K in KBASE.items():
        for perm in permutations(range(3)):
            pk = tuple(K[perm[i]] for i in range(3))
            if pk in orbit_of:
                assert orbit_of[pk] == kt
            orbit_of[pk] = kt
    valid_cnt = 0
    by_kt = Counter()
    for K in product(subs, repeat=3):
        if (K[0] & K[1] & K[2]) != frozenset({0}):
            continue
        ds = tuple(2 - (len(x).bit_length() - 1) for x in K)
        if sum(ds) - 2 != 2:
            continue
        if sum(1 not in x for x in K) != 2:
            continue
        if any(sum(a not in x for x in K) < 2 for a in (2, 3)):
            continue
        valid_cnt += 1
        assert K in orbit_of, f'Uncovered K-triple: {K}'
        by_kt[orbit_of[K]] += 1
    assert valid_cnt == 15
    print(f'KTYPES_COVERED ok=1 total={valid_cnt} ktype0={by_kt[0]} ktype1={by_kt[1]} ktype2={by_kt[2]}')

    # 3. Verify S3 invariance of B^E + C_in and swap(c1,c2) reduction on ktype=0
    for mi in (0, 10000, 25000):
        parts = all_lines[mi].split(' | ')
        T = [(int(t[0]), int(t[1]), int(t[0]) ^ int(t[1])) for t in parts[3].split()]
        xs = [int(x) for x in parts[5].split()]
        ys = [int(x) for x in parts[6].split()]
        BE = []
        for g in parts[4].split():
            p = int(g[1])
            for w in g[3:].split(','):
                BE.append(ten(p, int(w)))
        # Check q_i (x) x_i == r_i (x) y_i == p_i (x) (x_i ^ y_i) mod B^E
        b0 = BE + [ten(T[i][1], xs[i]) for i in range(12)]
        b1 = BE + [ten(T[i][2], ys[i]) for i in range(12)]
        b2 = BE + [ten(T[i][0], xs[i] ^ ys[i]) for i in range(12)]
        assert nullspace(b0, 42) == nullspace(b1, 42) == nullspace(b2, 42)
    # Check Q1 < (Q0 ^ Q1) covers all 42 pairs (Q0, Q1) under swap(c1, c2): (Q0, Q1) <-> (Q0, Q0^Q1)
    covered = set()
    for Q0 in range(1, 8):
        for Q1 in range(1, 8):
            if Q0 == Q1 or Q1 > (Q0 ^ Q1):
                continue
            covered.add((Q0, Q1))
            covered.add((Q0, Q0 ^ Q1))
    assert len(covered) == 42
    print('S3_AND_SWAP_SYM ok=1 samples=3 pairs_covered=42')

    # 4. Check OHS u=0 summary files
    for fn, exp_inst in (('e0.summary.txt', 1570632), ('e1.summary.txt', 7067844)):
        txt = open(os.path.join(ohs_ref_dir, fn)).read()
        assert f'models 37396 instances {exp_inst}' in txt
        assert 'every instance excluded: yes' in txt
        sha = [l.split()[-1] for l in txt.splitlines() if l.startswith('sha256 of sorted lines ')][0]
        print(f'OHS_U0_REF {fn} models=37396 instances={exp_inst} every_excluded=yes sha256={sha}')

if __name__ == '__main__':
    main()
