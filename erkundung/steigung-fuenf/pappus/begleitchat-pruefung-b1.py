"""Außerhalb der Stufen, ungeprüft, kein Status.

Per coloured point: degree, local rank k_c, number of lines, rank of a_t (x) eta_t, B1 (= 2 k_c); then D, e, sigma_f.
Usage: python3 -I begleitchat-pruefung-b1.py KERN.json
"""
import json, sys
d = json.load(open(sys.argv[1])); p = d['p']; L = d['ell']; A = d['weights']
cols = [[A[i][t] for i in range(len(A))] for t in range(L)]
def rank(rows):
    m = [list(r) for r in rows]; r = 0; n = len(m[0]) if m else 0
    for c in range(n):
        piv = next((i for i in range(r, len(m)) if m[i][c] % p), None)
        if piv is None: continue
        m[r], m[piv] = m[piv], m[r]; inv = pow(m[r][c], p-2, p); m[r] = [x*inv % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] % p:
                f = m[i][c]; m[i] = [(a-f*b) % p for a, b in zip(m[i], m[r])]
        r += 1
    return r
def cross(u, v): return [(u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p]
def norm(v):
    i = next(i for i, x in enumerate(v) if x % p); inv = pow(v[i], p-2, p); return tuple(x*inv % p for x in v)
D = 0; ok = True
for col in range(3):
    pts = sorted({norm(d['points'][t][col]) for t in range(L)})
    for P in pts:
        T = [t for t in range(L) if norm(d['points'][t][col]) == P]
        k = rank([cols[t] for t in T])
        eta = [cross(d['points'][t][0], d['points'][t][1]) for t in T]
        r2 = rank([[a*b % p for a in cols[t] for b in e] for t, e in zip(T, eta)])
        lines = len({norm(e) for e in eta}); D += k
        ok &= (r2 == 2*k)
        print('colour', col, 'point', P, 'deg', len(T), 'rank', k, 'lines', lines, 'tensor rank', r2, 'B1', r2 == 2*k)
print('D', D, 'e', rank(cols), 'sigma_f', 2*L-2*D+3*rank(cols), 'all B1', ok)
