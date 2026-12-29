# Turn sampled k = 0 inactive models (MODEL lines of kzero.py) into model lines for brent_n
# (j = 13, slackS = 0): X = X_in + <z>, X_in = F2^(2 kappa0) / K with K = K_loc + <r_alpha>,
# coordinates = the 13 non-pivot bits of the fully reduced K, z = bit 13.  One slot z in the group
# (cs, ps) (Lemma E (2), (4): exactly one slot dimension, outside X_in), for every ps and every cs
# allowed by Hilfssatz 1 (dim G'_0 = kappa0 - dim L_0 + [cs = 0] >= 10, relation colour 0).
# Line format of brent_n: m | a | b | types | groups c p : basis | x_i | y_i  (x_i, y_i = colour-0 and
# colour-1 values of inactive i).
# usage: NIN=.. R=.. tobrent.py models.txt
import os, sys, ast
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'opus-14-3-h6-r-alpha', 'src'))
from common import OTYPES, pts3
NIN = int(os.environ['NIN'])
import ralpha as ra
ra.NIN = NIN; ra.W = 2 * NIN
for line in open(sys.argv[1]):
    if not line.startswith('MODEL'): continue
    types, L, S = ast.literal_eval('(' + line[line.index('['):].strip().replace('] [', '], [') + ')')
    Tp = [pts3(t) for t in types]
    K = ra.Basis()
    for c in range(3):
        for w in L[c]: K.add(sum(ra.cval(i, c) for i in range(NIN) if w >> i & 1))
    pts = [p for p in range(1, 8) if any(Tp[i][0] == p for i in range(NIN))]
    for t in range(3):
        v = 0
        for p, s in zip(pts, S):
            if p >> t & 1: v ^= sum(ra.cval(i, 0) for i in range(NIN) if s >> i & 1)
        K.add(v)
    nonpiv = [b for b in range(2 * NIN) if b not in K.piv]
    assert len(nonpiv) == 13, len(nonpiv)
    pos = {b: k for k, b in enumerate(nonpiv)}
    def coord(v):
        v = K.red(v); return sum(1 << pos[b] for b in range(2 * NIN) if v >> b & 1)
    for cs in [c for c in range(3) if NIN - len(L[0]) + (1 if c == 0 else 0) >= 10]:
        for ps in range(1, 8):
            groups = []
            for c in range(3):
                for p in range(1, 8):
                    B = ra.Basis(); b = []
                    for i in range(NIN):
                        if Tp[i][c] == p:
                            v = coord(ra.cval(i, c))
                            if B.add(v): b.append(v)
                    if c == cs and p == ps: b.append(1 << 13)
                    if b: groups.append('%d%d:%s' % (c, p, ','.join(map(str, b))))
            print('0 | %d | %d | %s | %s | %s | %s' % (cs, ps, ' '.join('%d%d' % t for t in types), ' '.join(groups),
                  ' '.join(str(coord(ra.cval(i, 0))) for i in range(NIN)), ' '.join(str(coord(ra.cval(i, 1))) for i in range(NIN))))
