"""Helpers for fg.c: JSON <-> text conversion, standard algorithm, direct sums along the columns of B.
Text format: first line 'm r', then r lines 'u v w' as bit strings (u: 6 bits i*2+j, v: 2m bits j*m+l, w: 3m bits i*m+l)."""
import json, sys, hashlib

def read_txt(fn):
    L = open(fn).read().split('\n')
    m, r = map(int, L[0].split())
    T = [tuple(L[1 + k].split()) for k in range(r)]
    return m, T

def write_txt(fn, m, T):
    with open(fn, 'w') as f:
        f.write(f'{m} {len(T)}\n')
        for t in T: f.write(' '.join(t) + '\n')

def json2terms(fn):
    d = json.load(open(fn)); m = d['m']; T = []
    for p in d['products']:
        u = ''.join(str(int(p['u'][i][j]) % 2) for i in range(3) for j in range(2))
        v = ''.join(str(int(p['v'][j][l]) % 2) for j in range(2) for l in range(m))
        w = ''.join(str(int(p['w'][i][l]) % 2) for i in range(3) for l in range(m))
        T.append((u, v, w))
    return m, T

def standard(m):
    T = []
    for i in range(3):
        for j in range(2):
            for l in range(m):
                u = ['0'] * 6; u[i * 2 + j] = '1'
                v = ['0'] * (2 * m); v[j * m + l] = '1'
                w = ['0'] * (3 * m); w[i * m + l] = '1'
                T.append((''.join(u), ''.join(v), ''.join(w)))
    return m, T

def embed(m_small, T, m, off):
    out = []
    for u, v, w in T:
        V = ['0'] * (2 * m); W = ['0'] * (3 * m)
        for j in range(2):
            for l in range(m_small): V[j * m + off + l] = v[j * m_small + l]
        for i in range(3):
            for l in range(m_small): W[i * m + off + l] = w[i * m_small + l]
        out.append((u, ''.join(V), ''.join(W)))
    return out

def dsum(parts):
    m = sum(p[0] for p in parts); off = 0; T = []
    for ms, Ts in parts:
        T += embed(ms, Ts, m, off); off += ms
    return m, T

def load(fn):
    return json2terms(fn) if fn.endswith('.json') else read_txt(fn)

def to_json(m, T, ident, origin):
    prods = []
    for u, v, w in T:
        prods.append({'u': [[u[i * 2 + j] for j in range(2)] for i in range(3)],
                      'v': [[v[j * m + l] for l in range(m)] for j in range(2)],
                      'w': [[w[i * m + l] for l in range(m)] for i in range(3)]})
    return {'format_version': 1, 'id': ident, 'n': 3, 'k': 2, 'm': m, 'rank': len(T), 'ring': 'GF(2)',
            'origin': origin, 'products': prods}

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'std':  # std m out
        m, T = standard(int(sys.argv[2])); write_txt(sys.argv[3], m, T)
    elif cmd == 'sum':  # sum out f1 f2 ...
        m, T = dsum([load(f) for f in sys.argv[3:]]); write_txt(sys.argv[2], m, T); print(m, len(T))
    elif cmd == 'json':  # json in.txt out.json id source method
        m, T = read_txt(sys.argv[2])
        d = to_json(m, T, sys.argv[4], {'source': sys.argv[5], 'method': sys.argv[6], 'created': '2026-12-13', 'created_by': 'Claude Code'})
        json.dump(d, open(sys.argv[3], 'w'), indent=2); print('written', sys.argv[3])

def permute_cols(m, T, perm):
    """new column l = old column perm[l]"""
    out = []
    for u, v, w in T:
        V = ''.join(v[j * m + perm[l]] for j in range(2) for l in range(m))
        W = ''.join(w[i * m + perm[l]] for i in range(3) for l in range(m))
        out.append((u, V, W))
    return out

def glue(S1, a, S2, b):
    """<3,2,m1+m2-1>: column a of S1 and column b of S2 become the shared column m1-1; 6 standard terms fix the double count."""
    (m1, T1), (m2, T2) = S1, S2
    p1 = [l for l in range(m1) if l != a] + [a]
    p2 = [b] + [l for l in range(m2) if l != b]
    T1 = permute_cols(m1, T1, p1); T2 = permute_cols(m2, T2, p2)
    m = m1 + m2 - 1
    T = embed(m1, T1, m, 0) + embed(m2, T2, m, m1 - 1)
    m0, T0 = standard(1)
    return m, T + embed(1, T0, m, m1 - 1)

if __name__ == '__main__' and sys.argv[1] == 'glue':  # glue out f1 a f2 b
    m, T = glue(load(sys.argv[3]), int(sys.argv[4]), load(sys.argv[5]), int(sys.argv[6])); write_txt(sys.argv[2], m, T); print(m, len(T))
