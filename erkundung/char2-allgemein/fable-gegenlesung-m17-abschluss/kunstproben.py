# Außerhalb der Stufen, ungeprüft, kein Status.
"""Non-vacuous test of 3s - w <= u_S <= d + q <= g + 2d.

The real catalogue schemes all have s = 0, so the chain reads 0 <= 0 there.
Here we build redundant binary decompositions of <3,2,m> (standard algorithm
or a real scheme, modified by random splits of a term and by cancelling pairs
of terms), write them to a temp file in the flipgraph text format and run
gegenprobe.analyse on them.  Redundant schemes are still decompositions, and
the chain is claimed for every binary decomposition in a scaled frame.

Usage: python3 kunstproben.py SEED COUNT
"""
import sys, random, json, os, tempfile, collections
import numpy as np
import gegenprobe as gp

def standard(m):
    T = []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                u = np.zeros((3, 2), int); u[i, j] = 1
                v = np.zeros((2, m), int); v[j, l] = 1
                w = np.zeros((3, m), int); w[i, l] = 1
                T.append((u, v, w))
    return T

def rnd(shape, rng, nonzero=True):
    while True:
        x = np.array([rng.randrange(2) for _ in range(shape[0] * shape[1])]).reshape(shape)
        if x.any() or not nonzero: return x

def mutate(T, m, rng, steps):
    T = [tuple(x.copy() for x in t) for t in T]
    for _ in range(steps):
        kind = rng.randrange(4)
        i = rng.randrange(len(T)); u, v, w = T[i]
        if kind == 0:                       # split u
            u1 = rnd((3, 2), rng); u2 = (u + u1) % 2
            if u2.any(): T[i] = (u1, v, w); T.append((u2, v.copy(), w.copy()))
        elif kind == 1:                     # split v
            v1 = rnd((2, m), rng); v2 = (v + v1) % 2
            if v2.any(): T[i] = (u, v1, w); T.append((u.copy(), v2, w.copy()))
        elif kind == 2:                     # split w
            w1 = rnd((3, m), rng); w2 = (w + w1) % 2
            if w2.any(): T[i] = (u, v, w1); T.append((u.copy(), v.copy(), w2))
        else:                               # cancelling pair
            t = (rnd((3, 2), rng), rnd((2, m), rng), rnd((3, m), rng))
            T.append(t); T.append(tuple(x.copy() for x in t))
    return T

def write(T, m, path):
    with open(path, 'w') as f:
        f.write('%d 2 %d\n' % (m, len(T)))
        for u, v, w in T:
            f.write(' '.join(''.join(map(str, x.reshape(-1))) for x in (u, v, w)) + '\n')

if __name__ == '__main__':
    seed, count = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    tmp = tempfile.mkdtemp()
    stat = collections.Counter(); worst = []; fails = []
    for n in range(count):
        m = rng.choice([1, 2, 2, 3, 3, 4])
        T = mutate(standard(m), m, rng, rng.randrange(1, 14))
        p = os.path.join(tmp, 'k%d.txt' % n); write(T, m, p)
        res = gp.analyse(p, seed * 100003 + n)
        ok = (res['kette_gilt'] and res['DIM1'] and res['DIM2'] and res['kubiken_null_auf_Y']
              and res['identitaet_1'] and res['ebenen_ok'] and res['dimA_gleich_d'] and res['kubikbild_in_S'] and res['W_P3_in_S']
              and res['rk_kubiken'] == res['rk_normalen'] == res['soll_3s_minus_w'])
        key = (res['s'], res['w'], res['u_S'], res['d'] + res['q'], res['g'] + 2 * res['d'])
        stat[key] += 1
        if not ok:
            fails.append(res); write(T, m, 'gegenbeispiel-%d-%d.txt' % (seed, n))
    print('seed', seed, 'Proben', count, 'Fehlschläge', len(fails))
    print('geprüft je Probe: Brent, DIM1, DIM2, Identität (1), Kubiken null auf Y, W P3 in S, Ränge auf W, H, J, dim A = d, Kette')
    print('Verteilung (s, w, u_S, d+q, g+2d) : Anzahl')
    for k in sorted(stat): print(' ', k, ':', stat[k])
    nonvac = sum(c for k, c in stat.items() if k[0] > 0)
    print('Proben mit s > 0:', nonvac, '; davon mit Gleichheit 3s-w = u_S:',
          sum(c for k, c in stat.items() if k[0] > 0 and 3 * k[0] - k[1] == k[2]))
    for f in fails: print('FEHLSCHLAG', json.dumps(f))
