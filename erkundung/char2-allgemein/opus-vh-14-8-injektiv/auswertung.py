"""Evaluation of the scanner output (preis.c) for lin and full.

1. histogram check: per line and r the scanner must have visited exactly
   [q, r]_2 subspaces (Gaussian binomial);
2. every configuration with price <= 1: input fixpoint test (reduced width,
   free constant blocks dropped) and dim Ker kappa;
3. every survivor again in full width (6 blocks) with the model of
   ../opus-vh-14-8: dim W, input test, price (Model.price), k_H, Ker kappa;
4. orbits of the survivors under GL_3 x GL_4 (stabiliser of the moving maps)
   and the shifts y_j -> y_j + h_i (the span of all maps is the invariant).

Usage: auswertung.py SURVFILE scanfile... > report
(SURVFILE receives every survivor as 'typ r price m_0 .. m_k', sorted)
"""

import itertools
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lage  # noqa: E402


def gauss_binom(n, k):
    num = den = 1
    for i in range(k):
        num *= 2 ** (n - i) - 1
        den *= 2 ** (i + 1) - 1
    return num // den


# --- symmetry ---------------------------------------------------------------
def ev(f, a):
    r = 0
    for i in range(3):
        if a >> i & 1:
            r ^= (f >> (4 * i)) & 15
    return r


def evm(g, a):
    r = 0
    for i in range(3):
        if a >> i & 1:
            r ^= g[i]
    return r


def _rank3(vs):
    piv = {}
    for x in vs:
        for b in range(2, -1, -1):
            if x >> b & 1:
                if b in piv:
                    x ^= piv[b]
                else:
                    piv[b] = x
                    break
    return len(piv)


GL3 = [g for g in itertools.product(range(1, 8), repeat=3) if _rank3(g) == 3]


def act(M, f, g):
    """x -> M(f(g x)); M: images of the 4 basis vectors of V."""
    m = 0
    for i in range(3):
        v = ev(f, evm(g, 1 << i))
        w = 0
        for k in range(4):
            if v >> k & 1:
                w ^= M[k]
        m |= w << (4 * i)
    return m


def stabilizer(hs):
    """All (M, g) in GL_4 x GL_3 with M o h o g = h for every moving map h."""
    res = []
    for g in GL3:
        pairs = [(ev(h, evm(g, 1 << b)), ev(h, 1 << b)) for h in hs for b in range(3)]
        piv = {}
        ok = True
        for u, w in pairs:
            for k in range(3, -1, -1):
                if u >> k & 1:
                    if k in piv:
                        u ^= piv[k][0]
                        w ^= piv[k][1]
                    else:
                        piv[k] = (u, w)
                        break
            else:
                if w:
                    ok = False
                    break
        if not ok or len(piv) < 4:
            continue
        M = []
        for k in range(4):
            u, w = 1 << k, 0
            for kk in range(3, -1, -1):
                if u >> kk & 1:
                    u ^= piv[kk][0]
                    w ^= piv[kk][1]
            M.append(w)
        assert all(act(M, h, g) == h for h in hs)
        res.append((M, g))
    return res


def span(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return s


def canon(typ, maps, stabs):
    """Orbit key of a configuration whose moving maps are those of a scan line."""
    nu = lage.NU[typ]
    hs = tuple(maps[:nu])
    if (typ, hs) not in stabs:
        stabs[(typ, hs)] = stabilizer(list(hs))
    Sp = span(maps)
    return (typ, hs, min(tuple(sorted(act(M, f, g) for f in Sp)) for M, g in stabs[(typ, hs)]))


def solve_M(pairs):
    """The linear map M on V with M(u) = w for all pairs, or None."""
    piv = {}
    for u, w in pairs:
        for k in range(3, -1, -1):
            if u >> k & 1:
                if k in piv:
                    u ^= piv[k][0]
                    w ^= piv[k][1]
                else:
                    piv[k] = (u, w)
                    break
        else:
            if w:
                return None
    if len(piv) < 4:
        return None
    M = []
    for k in range(4):
        u, w = 1 << k, 0
        for kk in range(3, -1, -1):
            if u >> kk & 1:
                u ^= piv[kk][0]
                w ^= piv[kk][1]
        M.append(w)
    return M


def canon_any(typ, maps, reps, stabs):
    """Move the moving maps onto one of the scanned representatives (list of
    tuples hs) by GL_4 x GL_3, then canon.  None if no representative fits."""
    nu = lage.NU[typ]
    for hs in reps:
        for g in GL3:
            pairs = [(ev(maps[i], evm(g, 1 << b)), ev(hs[i], 1 << b)) for i in range(nu) for b in range(3)]
            M = solve_M(pairs)
            if M is None:
                continue
            m2 = [act(M, f, g) for f in maps]
            assert tuple(m2[:nu]) == tuple(hs)
            return canon(typ, m2, stabs)
    return None


def main(survfile, files):
    bad_hist = 0
    visited = Counter()
    S = []
    for fn in files:
        for L in open(fn):
            if L.startswith('C'):
                t = L.split()
                k = int(t[2][2:])
                n = sum(int(x) for x in t[3:])
                typ = 'full' if 'full' in fn else 'lin'
                q = 12 - lage.NU[typ]
                if n != gauss_binom(q, k):
                    bad_hist += 1
                visited[(typ, k)] += n
            elif L.startswith('S'):
                S.append(lage.parse_s(L))
    print('histogram lines differing from [q,r]_2:', bad_hist)
    for k in sorted(visited):
        print('visited', k, visited[k])
    C = Counter()
    surv = []
    for typ, maps, p in S:
        r = len(maps) - lage.NU[typ]
        ok, _ = lage.input_passes(typ, maps)
        if not ok:
            C[(typ, r, p, 'input fails')] += 1
            continue
        kd = lage.kappa_kernel_dim(lage.rel_from_maps(maps), len(maps))
        if kd:
            C[(typ, r, p, 'Ker kappa = %d' % kd)] += 1
            continue
        C[(typ, r, p, 'survives')] += 1
        surv.append((typ, maps, p))
    print('price <= 1: (type, r, price, verdict) count')
    for k in sorted(C):
        print(' ', k, C[k])
    with open(survfile, 'w') as fh:
        for typ, maps, p in sorted(surv):
            fh.write('%s %d %d %s\n' % (typ, len(maps) - lage.NU[typ], p, ' '.join(map(str, maps))))
    # full width
    F = Counter()
    for typ, maps, p in surv:
        res = lage.full_check(typ, maps)
        F[(typ, p) + res] += 1
    print('survivors in full width: (type, price scan, dim W, input passes, Model.price, k_H, dim Ker kappa) count')
    for k in sorted(F):
        print(' ', k, F[k])
    # orbits
    stabs = {}
    orb = defaultdict(list)
    for typ, maps, p in surv:
        nu = lage.NU[typ]
        orb[canon(typ, maps, stabs)].append((len(maps) - nu, p, maps))
    for v in orb.values():
        v.sort()
    O = Counter()
    for k, v in orb.items():
        O[(k[0], v[0][0], v[0][1])] += 1
    print('orbits of survivors: (type, r, price) count')
    for k in sorted(O):
        print(' ', k, O[k])
    print('total orbits', len(orb))
    print('stabiliser orders', sorted(Counter(len(s) for s in stabs.values()).items()))
    print('representatives (maps h.. y..; each map: images of e_1 e_2 e_3 as bits rho_1..rho_4):')
    reps = sorted((v[0][0], k[0] != 'lin', v[0][1], v[0][2], k[0]) for k, v in orb.items())
    for r, _, p, maps, typ in reps:
        if typ == 'full' or r == 2:
            print('  %-4s r=%d price=%d | %s' % (typ, r, p, ' | '.join(lage.fmt_map(m) for m in maps)))
    counter_models([maps for r, _, p, maps, typ in reps if typ == 'full'])


# counter-model E6 of the report, written as relations (blocks u1, u2, c1, c2)
E6 = [1 | 1 << 6 | 1 << 7, 1 << 1, 1 << 3 | 1 << 9 | 1 << 11, 1 << 5]


def counter_models(full_reps):
    print('counter-models (full width, 6 blocks): (dim W, input passes, price, k_H, dim Ker kappa)')
    maps = lage.maps_from_rel(E6, 4)
    print('  E6, type lin:', '; '.join(lage.rel_str('lin', maps)))
    print('    ', lage.full_check('lin', maps))
    typ, maps = 'full', full_reps[0]
    print('  first full representative:', '; '.join(lage.rel_str(typ, maps)))
    print('    ', lage.full_check(typ, maps))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
