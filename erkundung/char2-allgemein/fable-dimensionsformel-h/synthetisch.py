# Außerhalb der Stufen, ungeprüft, kein Status.
"""Synthetic subspaces J of F_p^r (no Brent equations): checks ID, MAC, DIR of
kette.py and shows that the Macaulay bound s - w <= v + floor(v/3) is attained.

Models (points a(t) random in F_p^2):
  frei(c, T)  : J = random subspace of codimension c in F^T (zero outside T);
                expected hf = (r-m, 2c, 3c, 4c, 5c, ...) while room is left,
                so s - w = 4c = v + v/3.
  poly(D, k)  : J = sum of k spaces u_i P_D on disjoint supports;
                expected v = kD, s - w = k(D-1).
  zufall      : J random of random dimension.
  gemischt    : direct sum of frei, poly and a random part on disjoint supports.

Usage: python3 synthetisch.py [SEED]
"""
import sys, json, random
import numpy as np
from kette import GF, Chain, report

P = 32003
F = GF(P, 1)


def rand_rows(rng, k, n):
    return np.array([[rng.randrange(P) for _ in range(n)] for _ in range(k)], dtype=np.int64).reshape(k, n)


def embed(B, supp, r):
    out = np.zeros((len(B), r), dtype=np.int64)
    out[:, supp] = B
    return out


def frei(rng, c, supp, r):
    T = len(supp)
    A = rand_rows(rng, c, T)
    return embed(F.nullspace(A, T), supp, r)


def poly(rng, D, supp, r, a1, a2):
    u = np.array([rng.randrange(1, P) for _ in supp], dtype=np.int64)
    rows = []
    for i in range(D + 1):
        for j in range(D + 1 - i):
            rows.append(F.mul(u, F.mul(F.pw(a1[supp], i), F.pw(a2[supp], j))))
    return embed(np.array(rows), supp, r)


def run(name, rng, r, build):
    a1 = np.array([rng.randrange(P) for _ in range(r)], dtype=np.int64)
    a2 = np.array([rng.randrange(P) for _ in range(r)], dtype=np.int64)
    J = build(a1, a2)
    res = report(Chain(F, a1, a2, J, depth=6), rng)
    res = dict(modell=name, **res)
    print(json.dumps(res)); sys.stdout.flush()
    return res


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rng = random.Random(seed)
    allok = True; sharp = []
    for c in (1, 2, 3, 4):
        T = 40 + 10 * c
        res = run('frei(c=%d,T=%d)' % (c, T), rng, T + 7, lambda a1, a2: frei(rng, c, list(range(T)), T + 7))
        allok &= res['ID'] and res['MAC'] and res['DIR']
        hf = res['hf']
        sharp.append((c, hf[2], hf[3], hf[3] == hf[2] + hf[2] // 3))
    for D, k in ((2, 1), (3, 1), (4, 1), (3, 2), (2, 3)):
        npts = 60
        r = k * npts + 5
        res = run('poly(D=%d,k=%d)' % (D, k), rng, r,
                  lambda a1, a2: np.vstack([poly(rng, D, list(range(i * npts, (i + 1) * npts)), r, a1, a2) for i in range(k)]))
        allok &= res['ID'] and res['MAC'] and res['DIR']
    for _ in range(12):
        r = rng.randrange(20, 70); mdim = rng.randrange(r // 2, r)
        res = run('zufall(r=%d,m=%d)' % (r, mdim), rng, r, lambda a1, a2: rand_rows(rng, mdim, r))
        allok &= res['ID'] and res['MAC'] and res['DIR']
    for _ in range(6):
        r = 150
        c = rng.randrange(1, 4); D = rng.randrange(1, 5); extra = rng.randrange(0, 8)
        def build(a1, a2):
            parts = [frei(rng, c, list(range(0, 50)), r), poly(rng, D, list(range(50, 110)), r, a1, a2)]
            if extra: parts.append(embed(rand_rows(rng, extra, 40), list(range(110, 150)), r))
            return np.vstack(parts)
        res = run('gemischt(c=%d,D=%d,extra=%d)' % (c, D, extra), rng, r, build)
        allok &= res['ID'] and res['MAC'] and res['DIR']
    # points on few lines (special position) and repeated points
    for _ in range(6):
        r = 60
        def run_special():
            a1 = np.array([rng.randrange(4) for _ in range(r)], dtype=np.int64)
            a2 = np.array([rng.randrange(5) for _ in range(r)], dtype=np.int64)
            J = rand_rows(rng, rng.randrange(35, 58), r)
            res = report(Chain(F, a1, a2, J, depth=6), rng)
            print(json.dumps(dict(modell='gitterpunkte(4x5, mehrfach)', **res)))
            return res
        res = run_special()
        allok &= res['ID'] and res['MAC'] and res['DIR']
    print(json.dumps(dict(zusammenfassung=True, alle_pruefungen_wahr=bool(allok),
                          frei_c_v_sminusw_scharf=sharp)))
