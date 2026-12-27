# Colour data of the inactive models: beta_c (sum of the group dimensions) and
# w_c (dimension of the colour span) for every model; counts of the excess
# (beta_c - w_c) and of the sorted beta triples.
import sys
from collections import Counter
def rank(vs):
    piv = {}
    for v in vs:
        for b in sorted(piv, reverse=True):
            if v >> b & 1: v ^= piv[b]
        if v: piv[v.bit_length() - 1] = v
    return len(piv)
gap = Counter(); bet = Counter()
for l in open(sys.argv[1]):
    f = l.rstrip('\n').split(' | ')
    gs = {0: [], 1: [], 2: []}
    for g in f[4].split():
        gs[int(g[0])].append([int(v) for v in g[3:].split(',')])
    b = [sum(len(x) for x in gs[c]) for c in range(3)]
    w = [rank([v for x in gs[c] for v in x]) for c in range(3)]
    gap[tuple(bb - ww for bb, ww in zip(b, w))] += 1
    bet[tuple(sorted(b))] += 1
for k in sorted(gap): print('excess beta_c - w_c = %s: %d models' % (k, gap[k]))
for k in sorted(bet): print('sorted beta = %s: %d models' % (k, bet[k]))
