"""Counter-checks for the survivors of the injective case.

G1  falsified transporter condition: the survivors are tested in full width
    with a wrong transporter (lin -> quad: H = U1 + s^2 U2; full -> lin, the
    third moving block treated as a constant).  The verdict must change for
    survivors, otherwise the tests would not see the transporter.
G2  falsified relations: every single-bit change of the maps of a price-0
    survivor and of every full survivor (rank 4 kept).  Counted: how many
    neighbours still pass all tests; each passing neighbour whose moving maps
    are moved by GL_4 x GL_3 onto a scanned representative and must lie in a
    survivor orbit (completeness of scan and orbit reduction).
G3  symmetry: random elements of GL_4 x GL_3 and random shifts y_j -> y_j + h_i
    applied to survivors and to failing neighbours; the verdict of all tests in
    full width (Model of ../opus-vh-14-8) must not change.
G4  C scanner against the Python formula and Model.price on fixed random
    configurations (also those with a deliberately wrong type flag:
    the lin formula on full configurations must differ somewhere).
G5  C scanner against Model.price on all single-bit neighbours of G2 (every
    price, not only <= 1): the scan may discard a configuration only if its
    true price is > 1.

Usage: gegenproben.py SURVFILE PREIS_BINARY LINEFILE_LIN LINEFILE_FULL
"""

import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lage  # noqa: E402
import auswertung  # noqa: E402
import preisformel  # noqa: E402
from gf2 import rank, nullspace  # noqa: E402


def load(fn):
    out = []
    for L in open(fn):
        t = L.split()
        out.append((t[0], int(t[1]), int(t[2]), [int(x) for x in t[3:]]))
    return out


def all_tests(typ, maps, e=1):
    """True iff dim W = 14, input passes, price <= e, k_H = m, Ker kappa = 0."""
    dW, inp, pr, kh, kd = lage.full_check(typ, maps)
    return dW == 14 and inp and pr <= e and kh and kd == 0


def rel_rank(maps):
    return rank(lage.rel_from_maps(maps))


def g1(surv):
    print('G1 falsified transporter (full width)')
    for typ, wrong in (('lin', 'quad'), ('full', None)):
        n = changed = 0
        for t, r, p, maps in surv:
            if t != typ:
                continue
            n += 1
            if typ == 'lin':
                res = lage.full_check('lin', maps, transporter_typ=wrong)
                ok = res[1] and res[2] <= 1
            else:
                M = lage.model('lin', 4)
                m6 = list(maps) + [0] * (6 - len(maps))
                rel = lage.rel_from_maps(m6)
                W = nullspace(rel, M.d)
                Wf, _ = M.input_fixpoint(W)
                ok = len(Wf) == len(W) and M.price(W) <= 1
            if not ok:
                changed += 1
        print('  %s with transporter of %s: %d survivors, verdict changed for %d'
              % (typ, wrong or 'lin (third block constant)', n, changed))


def g2(surv, linefiles):
    print('G2 single-bit changes of the maps')
    stabs = {}
    keys = set(auswertung.canon(t, maps, stabs) for t, r, p, maps in surv)
    reps = {'lin': [], 'full': []}
    for fn in linefiles:
        for L in open(fn):
            t = L.split()
            reps[t[0]].append(tuple(int(x) for x in t[2:2 + lage.NU[t[0]]]))
    for sel, name in ((lambda t, p: t == 'lin' and p == 0, 'lin, price 0'),
                      (lambda t, p: t == 'full', 'full')):
        tried = passed = inside = outside = norep = 0
        for t, r, p, maps in surv:
            if not sel(t, p):
                continue
            nu = lage.NU[t]
            for b in range(len(maps)):
                for bit in range(12):
                    m2 = list(maps)
                    m2[b] ^= 1 << bit
                    if rel_rank(m2) < 4:
                        continue
                    tried += 1
                    if not all_tests(t, m2):
                        continue
                    passed += 1
                    key = auswertung.canon_any(t, m2, reps[t], stabs)
                    if key is None:
                        norep += 1
                    elif key in keys:
                        inside += 1
                    else:
                        outside += 1
        print('  %s: neighbours %d, pass all tests %d; of these in a survivor orbit %d, '
              'in no survivor orbit %d, moving part not scanned %d'
              % (name, tried, passed, inside, outside, norep))


def transform(maps, nu, rnd):
    while True:
        M = [rnd.randrange(16) for _ in range(4)]
        if rank(M) == 4:
            break
    g = rnd.choice(auswertung.GL3)
    out = [auswertung.act(M, f, g) for f in maps]
    for j in range(nu, len(out)):
        for i in range(nu):
            if rnd.random() < 0.5:
                out[j] ^= out[i]
    return out


def g3(surv):
    print('G3 symmetry GL_4 x GL_3 x shifts')
    rnd = random.Random(3)
    same = diff = 0
    sample = rnd.sample(surv, 40)
    cases = []
    for t, r, p, maps in sample:
        cases.append((t, maps))
        m2 = list(maps)
        m2[-1] ^= 1 << rnd.randrange(12)
        if rel_rank(m2) == 4:
            cases.append((t, m2))
    for t, maps in cases:
        v0 = lage.full_check(t, maps)
        for _ in range(2):
            v1 = lage.full_check(t, transform(maps, lage.NU[t], rnd))
            if v1 == v0:
                same += 1
            else:
                diff += 1
    print('  configurations %d, transformed copies with the same verdict %d, different %d'
          % (len(cases), same, diff))


def g4(binary):
    print('G4 C scanner against the formula and Model.price')
    rnd = random.Random(4)
    cases = []
    while len(cases) < 60:
        typ = rnd.choice(('lin', 'full'))
        nu = lage.NU[typ]
        nm = rnd.randrange(nu + 1, 7)
        maps = [rnd.getrandbits(12) for _ in range(nm)]
        if rnd.random() < 0.6:
            maps = [m & rnd.getrandbits(12) & rnd.getrandbits(12) for m in maps]
        if rank(lage.rel_from_maps(maps)) < 4:
            continue
        cases.append((typ, maps))
    inp = ''.join('test %d %d %s\n' % (typ == 'full', len(m), ' '.join(map(str, m))) for typ, m in cases)
    inp += ''.join('test %d %d %s\n' % (0, len(m), ' '.join(map(str, m))) for typ, m in cases if typ == 'full')
    outp = subprocess.run([binary], input=inp, capture_output=True, text=True, check=True).stdout.split()
    c = [int(x) for x in outp]
    agree = 0
    for (typ, maps), pc in zip(cases, c):
        pf = preisformel.price_fast(typ, [preisformel.tup(m) for m in maps])
        pm = lage.model(typ, 6 - lage.NU[typ]).price(
            nullspace(lage.rel_from_maps(maps + [0] * (6 - len(maps))), 18))
        agree += (pc == pf == pm)
    wrong = c[len(cases):]
    nfull = len(wrong)
    differs = sum(1 for (typ, maps), pw, pc in zip([x for x in cases if x[0] == 'full'], wrong,
                                                   [cc for x, cc in zip(cases, c) if x[0] == 'full'])
                  if pw != pc)
    print('  configurations %d, C = formula = Model.price for %d' % (len(cases), agree))
    print('  falsified type flag (lin formula on %d full configurations): price differs for %d'
          % (nfull, differs))


def g5(surv, binary):
    print('G5 C scanner against Model.price on the neighbours of G2')
    cases = []
    for t, r, p, maps in surv:
        if not ((t == 'lin' and p == 0) or t == 'full'):
            continue
        for b in range(len(maps)):
            for bit in range(12):
                m2 = list(maps)
                m2[b] ^= 1 << bit
                if rel_rank(m2) == 4:
                    cases.append((t, m2))
    inp = ''.join('test %d %d %s\n' % (t == 'full', len(m), ' '.join(map(str, m))) for t, m in cases)
    c = [int(x) for x in subprocess.run([binary], input=inp, capture_output=True, text=True,
                                         check=True).stdout.split()]
    agree = 0
    hist = {}
    for (t, m), pc in zip(cases, c):
        pm = lage.model(t, 6 - lage.NU[t]).price(nullspace(lage.rel_from_maps(m + [0] * (6 - len(m))), 18))
        agree += (pc == pm)
        hist[pm] = hist.get(pm, 0) + 1
    print('  configurations %d, C = Model.price for %d; prices %s' % (len(cases), agree, sorted(hist.items())))


if __name__ == '__main__':
    surv = load(sys.argv[1])
    g1(surv)
    g2(surv, sys.argv[3:5])
    g3(surv)
    g4(sys.argv[2])
    g5(surv, sys.argv[2])
