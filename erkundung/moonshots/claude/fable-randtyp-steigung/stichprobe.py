"""Random binary test schemes with defects: check every dimension claim used in the report.

For each scheme `raeume.analyse` asserts the Brent identities in the frame, the pair-space bounds (P1), the
error identities (P2), (P3), the identity (P4) for random T and for the quadratic kernel, and Lemma F.
Here we additionally check the bound (P6) and the consequences, and print a census.
usage: python3 stichprobe.py SEED COUNT
"""
import sys, time
from collections import Counter
import numpy as np
import lib, raeume, erzeuger

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
count = int(sys.argv[2]) if len(sys.argv) > 2 else 40
rng = np.random.default_rng(seed)
hk = {mm: lib.load('verfahren/3x2x%d-r%d-hk71.json' % (mm, 5 * mm)) for mm in (5, 6, 7, 8)}
P = 'erkundung/steigung-fuenf/pappus/'
b79 = lib.load(P + '3x2x16-r79-gf2.json')
b79c = lib.load(P + '3x2x16-r79-gf2-codex.json')
b84 = lib.load(P + '3x2x17-r84-gf2.json')
bases = [('HK5', hk[5]), ('HK6', hk[6]), ('HK5+HK6', lib.direct_sum(hk[5], hk[6])), ('HK6+HK6', lib.direct_sum(hk[6], hk[6])),
         ('HK6x3', lib.direct_sum(lib.direct_sum(hk[6], hk[6]), hk[6])), ('b79', b79), ('b84', b84),
         ('b79+HK6', lib.direct_sum(b79, hk[6])), ('b79+b79c', lib.direct_sum(b79, b79c))]
cols = ['m', 'r', 'k', 'Om', 'n', 'g', 'd', 'e', 'hstar', 'q', 'dOm', 'u', 'uS', 'rhoH', 'D1', 'D1S', 'A2', 'M0', 'rkuJ', 'rkuJ_Y',
        'eps', 'nuY', 'B', 'EE', 'E0codim', 'dimS', 'HP2', 'K2', 'K2E', 'bound', 'NBU', 'aC', 'u_in_S']
print(' | '.join(['name'] + cols))
census = Counter()
mx = Counter()
t0 = time.time()
for it in range(count):
    name, S0 = bases[int(rng.integers(len(bases)))]
    steps = int(rng.integers(0, 7))
    S = erzeuger.perturb(S0, steps, rng) if steps else S0
    extra = int(rng.integers(0, 4)) if it % 2 else 0
    if extra:
        S = erzeuger.same_line(S, extra, rng)
        name += '~%d' % extra
    assert lib.check_brent_f2(S)
    frob = bool(it % 3)
    res = raeume.analyse(S, rng, frob=frob)
    census['frob' if frob else 'generic second colour'] += 1
    kind = 'line' if extra else ('moved' if steps else 'plain')
    census[kind] += 1
    census[kind + ' q>0'] += int(res['q'] > 0)
    census[kind + ' aC>0'] += int(res['aC'] > 0)
    census['schemes'] += 1
    for key in ('q', 'B', 'EE', 'K2', 'rhoH', 'eps', 'd', 'g', 'uS', 'n'):
        if res.get(key, 0):
            census[key + '>0'] += 1
    if res['n']:
        # (P2): B <= D1 + u - a'' ;  EE <= a''
        assert res['B'] <= res['D1'] + res['u'] - res['A2'] and res['EE'] <= res['A2'], res
        # (P6): K2(E) <= 3 EE + D1 - u ;  K2 <= 6B + K2(E)
        assert res['K2E'] <= 3 * res['EE'] + res['D1'] - res['u'], res
        assert res['K2'] <= 6 * res['B'] + res['K2E'], res
        res['bound'] = 7 * res['D1'] + 5 * res['u'] - 3 * res['A2']
        assert res['K2'] <= res['bound']
        assert res['K2'] >= 3 * res['rhoH'] and res['rhoH'] <= res['uS']
        assert 6 * res['n'] - res['K2'] <= res['dimS']
    assert res['lemmaF'] == 1 and res['s'] == 0
    interesting = res.get('q', 0) or res.get('K2', 0) or res.get('rhoH', 0) or res.get('EE', 0) or res.get('B', 0) >= 2
    if '--all' in sys.argv or interesting:
        print(' | '.join(['%s/%d' % (name, steps)] + [str(res.get(c, '-')) for c in cols]), flush=True)
    for key in ('q', 'B', 'EE', 'K2', 'rhoH', 'D1', 'u', 'd', 'g'):
        if res.get(key) is not None and res.get(key) != '-':
            mx[key] = max(mx[key], res[key])
print('census', dict(census))
print('maxima', dict(mx))
print('time %.0f s' % (time.time() - t0))
print('all checks passed')
