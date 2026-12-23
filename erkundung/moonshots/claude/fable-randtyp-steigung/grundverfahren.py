"""The known binary schemes (Hopcroft-Kerr 5..8, the binary 79/84/89 blocks and sums): all spaces of the report."""
import sys
import numpy as np
import lib, raeume

rng = np.random.default_rng(1)
hk = {mm: lib.load('verfahren/3x2x%d-r%d-hk71.json' % (mm, 5 * mm)) for mm in (5, 6, 7, 8)}
P = 'erkundung/steigung-fuenf/pappus/'
b79 = lib.load(P + '3x2x16-r79-gf2.json')
b79c = lib.load(P + '3x2x16-r79-gf2-codex.json')
b84 = lib.load(P + '3x2x17-r84-gf2.json')
b89 = lib.load(P + '3x2x18-r89-gf2.json')
tests = [('naive 2', lib.naive(2)), ('HK5', hk[5]), ('HK6', hk[6]), ('HK7', hk[7]), ('HK8', hk[8]), ('HK5+naive1', lib.direct_sum(hk[5], lib.naive(1))),
         ('HK5+HK6', lib.direct_sum(hk[5], hk[6])), ('b79', b79), ('b79 (codex)', b79c), ('b84', b84), ('b89', b89),
         ('b79+HK5', lib.direct_sum(b79, hk[5])), ('b79+b79c', lib.direct_sum(b79, b79c))]
cols = ['m', 'r', 'k', 'Om', 'n', 's', 'g', 'd', 'e', 'hstar', 'q', 'dOm', 'u', 'rhoH', 'D1', 'A2', 'B', 'EE', 'dimS', 'HP2', 'K2', 'aC', 'lemmaF']
print(' | '.join(['scheme'] + cols))
for name, S in tests:
    assert lib.check_brent_f2(S)
    res = raeume.analyse(S, rng)
    print(' | '.join([name] + [str(res.get(c, '-')) for c in cols]), flush=True)
