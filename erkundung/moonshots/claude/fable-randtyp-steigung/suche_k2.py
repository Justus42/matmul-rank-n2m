"""Search among perturbed binary schemes for one with a linear H-relation (rho_H > 0) or a quadratic H-relation
(dim K2(H) > 0).  Such a scheme would test the kernel step of Satz 1 on real kernel vectors.
usage: python3 suche_k2.py SEED SECONDS
"""
import sys, time
from collections import Counter
import numpy as np
import lib, raeume, erzeuger
from lib import mul, rref, rank, colon, dim

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
hk = {mm: lib.load('verfahren/3x2x%d-r%d-hk71.json' % (mm, 5 * mm)) for mm in (5, 6, 7, 8)}
P = 'erkundung/steigung-fuenf/pappus/'
b79 = lib.load(P + '3x2x16-r79-gf2.json')
b79c = lib.load(P + '3x2x16-r79-gf2-codex.json')
b84 = lib.load(P + '3x2x17-r84-gf2.json')
hk66 = lib.direct_sum(hk[6], hk[6])
bases = [('HK6+HK6', hk66), ('HK6x3', lib.direct_sum(hk66, hk[6])), ('b79', b79), ('b84', b84), ('b79+HK6', lib.direct_sum(b79, hk[6])),
         ('b79+b79c', lib.direct_sum(b79, b79c)), ('HK6x4', lib.direct_sum(hk66, hk66))]
t0 = time.time()
cnt = Counter()
while time.time() - t0 < budget:
    name, S0 = bases[int(rng.integers(len(bases)))]
    steps = int(rng.integers(0, 4))
    S = erzeuger.perturb(S0, steps, rng) if steps else S0
    extra = int(rng.integers(0, 3))
    if extra:
        S = erzeuger.same_line(S, extra, rng)
    if not steps and not extra:
        continue
    fr = raeume.Frame(S, rng, True)
    a = fr.a
    X = lambda sp, f: mul(sp, f[None, :])
    J = rref(fr.Qm)[0]
    H = colon(J, J, [a[1], a[2]])
    n = dim(H)
    cnt['schemes'] += 1
    cnt['n=%d' % min(n, 9)] += 1
    if n < 2:
        continue
    k1 = rank(np.concatenate([H, X(H, a[1]), X(H, a[2])]))
    mons = [np.ones(fr.r, dtype=np.int64), a[1], a[2], mul(a[1], a[1]), mul(a[1], a[2]), mul(a[2], a[2])]
    L = rank(np.concatenate([X(H, f) for f in mons]))
    if k1 < 3 * n or L < 6 * n:
        cnt['hit'] += 1
        res = raeume.analyse(S, rng)
        print('HIT', name, steps, extra, {kk: res.get(kk) for kk in ['m', 'r', 'k', 'n', 'g', 'd', 'e', 'q', 'dOm', 'u', 'uS', 'rhoH', 'D1', 'A2', 'B', 'EE', 'K2', 'K2E', 'identity']}, flush=True)
print(dict(sorted(cnt.items())), '%.0f s' % (time.time() - t0))
