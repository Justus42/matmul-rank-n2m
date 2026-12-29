"""Apply the column-free codeword test to the open k=1, r=2 rows of H6.

Input: support listing (classes up to GL3, colours fixed, colour 0 = colour of
the point relation).  For every open row (kappa, j) and every admissible
(t, e) the test asks for a class with
  (W)  9 <= w <= kappa,
  (G)  cost n0+n1+n2 <= Tot = 2 kappa - j + 1 - e,
       e >= 2 - t (MPreis), b'_in = j + kappa - 1 + e <= f_j (Lemma G, Fall II),
  (A)  a line W and M0 in W\\0 spanning a t-space, with every colour-0 point
       outside M0 occupied by an inactive; at most kappa - w inactives lie
       outside supp M,
  (SP) a lambda on supp M, even on every M-group, odd-capable on every
       colour-0 group outside M0 that no outside inactive occupies.
Survivors get the MPreis bound D_N >= Delta_M - 5 - 2^(3-t),
Delta_M = 3 cost - R_M, compared with NK (D_N <= 6, or 5 at equal Y points).
Usage: python3 -I rows.py listing [noSP] [nocover]
"""
import sys
from itertools import combinations

F = {j: 2 * j - 1 for j in range(1, 12)}
F.update({12: 22, 13: 24, 14: 27})
OPEN = [(9, j) for j in range(9, 15)] + [(10, j) for j in range(11, 15)] + [(11, j) for j in range(12, 15)]
POINTS = range(1, 8)
LINES = sorted({frozenset((p, q, p ^ q)) for p in POINTS for q in POINTS if p != q}, key=sorted)
flags = set(sys.argv[2:])

def dot(a, b):
    return bin(a & b).count('1') & 1

def rank(rows):
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    return len(piv)

def parse(path):
    out = []
    for line in open(path):
        if line.startswith('C '):
            ts = line.split('types=')[1].strip().split(',')
            out.append([(int(s[0]), int(s[1])) for s in ts])
    return out

def pts(t, c):
    p, q = t
    return (p, q, p ^ q)[c]

def analyse(types):
    w = len(types)
    groups = {}
    for i, t in enumerate(types):
        for c in range(3):
            groups.setdefault((c, pts(t, c)), []).append(i)
    cost = len(groups)
    C0 = {P for (c, P) in groups if c == 0}
    # lambda code: even on every group
    lam = []
    for m in range(1 << w):
        if all(sum(m >> i & 1 for i in g) % 2 == 0 for g in groups.values()):
            lam.append(m)
    # R_M: sum over lines of rank of projected group words
    RM = 0
    for L in LINES:
        idx = [i for i, t in enumerate(types) if frozenset((t[0], t[1], t[0] ^ t[1])) == L]
        if not idx:
            continue
        pos = {i: k for k, i in enumerate(idx)}
        vecs = []
        for (c, P), g in groups.items():
            v = 0
            for i in g:
                if i in pos:
                    k = pos[i]
                    v |= (1 << 2 * k) if c == 0 else (1 << 2 * k + 1) if c == 1 else (3 << 2 * k)
            if v:
                vecs.append(v)
        RM += rank(vecs)
    hit = {frozenset((p, q, p ^ q)) for p, q in types}
    miss = [L for L in LINES if L not in hit]
    pc = [frozenset(pts(t, c) for t in types) for c in range(3)]
    linecol = [c for c in range(3) if len(miss) == 1 and pc[c] == miss[0]]
    return dict(w=w, cost=cost, C0=C0, groups=groups, lam=lam, RM=RM, delta=3 * cost - RM,
                nvec=tuple(len(x) for x in pc), miss=miss, linecol=linecol)

def m0_choices(t):
    for L in LINES:
        for k in ((1,) if t == 1 else (2, 3)):
            for M0 in combinations(sorted(L), k):
                yield L, set(M0)

def admissible(info, kappa, t, allsol=False):
    out = kappa - info['w']
    sols = []
    for L, M0 in m0_choices(t):
        need = set(POINTS) - M0 - info['C0']
        if 'nocover' not in flags and len(need) > out:
            continue
        spare = out - len(need) if 'nocover' not in flags else 7
        if 'noSP' in flags:
            sols.append((sorted(L), sorted(M0)))
            continue
        req = sorted(info['C0'] - M0)
        for m in info['lam']:
            bad = sum(1 for P in req if not any(m >> i & 1 for i in info['groups'][(0, P)]))
            if bad <= spare:
                sols.append((sorted(L), sorted(M0)))
                break
    if allsol:
        return sols
    return sols[0] if sols else None

def main():
    classes = [analyse(t) for t in parse(sys.argv[1])]
    print('# rows.py flags=%s classes=%d' % (','.join(sorted(flags)) or '-', len(classes)))
    from collections import Counter
    st = Counter((len(c['miss']), len(c['linecol'])) for c in classes)
    print('structure (missing lines, colours whose point set is the missing line): %s' % sorted(st.items()))
    print('cost: %s  Delta_M: %s' % (sorted(Counter(c['cost'] for c in classes).items()), sorted(Counter(c['delta'] for c in classes).items())))
    total = 0
    for kappa, j in OPEN:
        for t in (1, 2):
            for e in range(2 - t, 4):
                if j + kappa - 1 + e > F[j]:
                    continue
                Tot = 2 * kappa - j + 1 - e
                cand = [c for c in classes if c['w'] <= kappa and c['cost'] <= Tot]
                surv = []
                for ci, c in enumerate(classes):
                    if c not in cand:
                        continue
                    a = admissible(c, kappa, t)
                    if a:
                        surv.append((ci, a))
                line = 'row (%d,1,2,II,%d) t=%d e=%d Tot=%d: budget %d, after cover/SP %d' % (kappa, j, t, e, Tot, len(cand), len(surv))
                if surv:
                    bounds = sorted({classes[ci]['delta'] - 5 - 2 ** (3 - t) for ci, _ in surv})
                    line += ', MPreis D_N >= %s' % bounds
                print(line)
                total += len(surv)
                for ci, a in surv:
                    c = classes[ci]
                    sols = admissible(c, kappa, t, True)
                    wl = sorted({tuple(x[0]) for x in sols})
                    miss = tuple(sorted(c['miss'][0])) if len(c['miss']) == 1 else None
                    print('  class %d w=%d n=%s cost=%d Delta_M=%d D_N>=%d missing-line=%s line-colour=%s W-choices=%s W=missing:%s M0-sizes=%s'
                          % (ci, c['w'], c['nvec'], c['cost'], c['delta'], c['delta'] - 5 - 2 ** (3 - t), miss, c['linecol'],
                             len(sols), all(x == miss for x in wl), sorted({len(x[1]) for x in sols})))
    print('survivors (row,t,e,class) %d' % total)

main()
