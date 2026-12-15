#!/usr/bin/env python3
"""Generator for the coefficient tables of Upper4x2x5.lean.

Usage (run with python3 -I):

  generate.py extract NOTEBOOK.ipynb OUT.json COMMIT
      Read the rank-32 decomposition of <2,4,5> from the AlphaEvolve notebook
      (google-deepmind/alphaevolve_results, mathematical_results.ipynb, cell
      "decomposition_245") without executing it (ast.literal_eval only), and
      write it as exact rationals to OUT.json.

  generate.py check SCHEME.json [LILLE.mpl.bz2]
      Exact Brent check of the scheme over Q, in the format <2,4,5> and after
      the conversion to <4,2,5>.  With a second argument: compare with the
      scheme file 2x4x5_tensor.mpl.bz2 of the FMM catalogue (Lille) term by
      term.

  generate.py lean SCHEME.json
      Print the integer tables u, v, w for <4,2,5> and the power of two K of
      the tensor identity  sum_r u r i j * v r p q * w r s t = 2^K * [i=s, j=p, q=t].

Conventions.
  Notebook: factor matrices F1 (8 x 32), F2 (20 x 32), F3 (10 x 32) with
    sum_t F1[i*4+j,t] F2[j*5+k,t] F3[k*2+i,t] = T(<2,4,5>),
  i.e. tr(X Y Z) = sum_t <U_t,X> <V_t,Y> <W_t,Z> with X: 2x4, Y: 4x5, Z: 5x2,
  U_t[i][j] = F1[i*4+j,t], V_t[j][k] = F2[j*5+k,t], W_t[k][i] = F3[k*2+i,t].
  The Lille file uses the same trilinear convention (Matrix(2,4), Matrix(4,5),
  Matrix(5,2) per triad).
  Conversion to <4,2,5>: tr(X Y Z) = tr(Z^T Y^T X^T) = tr(X^T Z^T Y^T), so
  X' = X^T (4x2), Y' = Z^T (2x5), Z' = Y^T (5x4).  For A' (4x2), B' (2x5):
    A' B' = sum_t <U_t^T, A'> <W_t^T, B'> C_t,   C_t[s][q] = V_t[s][q],
  that is  u t i j = U_t[j][i],  v t p q = W_t[q][p],  w t s q = V_t[s][q].
"""
import ast
import bz2
import hashlib
import json
import re
import sys
from fractions import Fraction

N, M, P, R = 2, 4, 5, 32


def fr(s):
    return Fraction(s)


def v2(q):
    if q == 0:
        return None
    k, a, b = 0, q.numerator, q.denominator
    while a % 2 == 0:
        a //= 2
        k += 1
    while b % 2 == 0:
        b //= 2
        k -= 1
    return k


# ------------------------------------------------------------------ input

def extract(nb_path, out_path, commit):
    raw = open(nb_path, 'rb').read()
    nb = json.loads(raw)
    src = None
    for c in nb['cells']:
        s = ''.join(c['source'])
        if c['cell_type'] == 'code' and 'decomposition_245 =' in s:
            src = s
            break
    assert src is not None
    tree = ast.parse(src)
    assign = [n for n in tree.body if isinstance(n, ast.Assign)
              and n.targets[0].id == 'decomposition_245']
    assert len(assign) == 1
    tup = assign[0].value
    assert isinstance(tup, ast.Tuple) and len(tup.elts) == 3
    mats = []
    for call in tup.elts:
        assert isinstance(call, ast.Call)
        lst = ast.literal_eval(call.args[0])
        mats.append([[Fraction(x) for x in row] for row in lst])
    shapes = [(len(m), len(m[0])) for m in mats]
    assert shapes == [(N * M, R), (M * P, R), (P * N, R)], shapes
    for m in mats:
        for row in m:
            for x in row:
                assert (2 * x).denominator == 1
    terms = []
    for t in range(R):
        U = [[str(mats[0][i * M + j][t] + 0) for j in range(M)] for i in range(N)]
        V = [[str(mats[1][j * P + k][t] + 0) for k in range(P)] for j in range(M)]
        W = [[str(mats[2][k * N + i][t] + 0) for i in range(N)] for k in range(P)]
        terms.append({'U': U, 'V': V, 'W': W})
    data = {
        'format': [N, M, P],
        'rank': R,
        'convention': 'tr(X Y Z) = sum_t <U_t,X> <V_t,Y> <W_t,Z>, '
                      'X: 2x4, Y: 4x5, Z: 5x2; U_t[i][j] = F1[i*4+j,t], '
                      'V_t[j][k] = F2[j*5+k,t], W_t[k][i] = F3[k*2+i,t]',
        'source': {
            'repository': 'https://github.com/google-deepmind/alphaevolve_results',
            'commit': commit,
            'file': 'mathematical_results.ipynb, cell "Rank-32 decomposition '
                    'of <2,4,5> over 0.5*Z", variable decomposition_245',
            'sha256_notebook': hashlib.sha256(raw).hexdigest(),
            'copyright': 'Copyright 2025 Google DeepMind Technologies Limited',
            'license': 'Apache-2.0 (software) / CC-BY-4.0 (other materials), '
                       'as stated in the notebook and in README.md of the repository',
            'reference': 'Novikov et al., AlphaEvolve: A coding agent for '
                         'scientific and algorithmic discovery, arXiv:2506.13131 (2025)',
            'changes': 'transcribed from float32 arrays to exact rationals and '
                       'regrouped per term; no other change',
        },
        'terms': terms,
    }
    with open(out_path, 'w') as f:
        json.dump(data, f, indent=1)
        f.write('\n')


def load_scheme(path):
    data = json.load(open(path))
    assert data['format'] == [N, M, P] and data['rank'] == R
    triads = []
    for t in data['terms']:
        triads.append(tuple([[fr(x) for x in row] for row in t[k]] for k in 'UVW'))
    return triads


def load_lille(path):
    raw = open(path, 'rb').read()
    text = bz2.decompress(raw).decode()

    def mat(s):
        rows = re.findall(r'\[([^\[\]]*)\]', s)
        return [[Fraction(v) for v in row.split(',')] for row in rows]
    body = text[text.index('TriadSet('):]
    mats = re.findall(r'Matrix\((\d+), (\d+), (\[\[.*?\]\])\)', body)
    assert len(mats) == 3 * R
    triads = []
    for i in range(0, len(mats), 3):
        assert [(int(a), int(b)) for a, b, _ in mats[i:i + 3]] == [(N, M), (M, P), (P, N)]
        triads.append(tuple(mat(mats[i + k][2]) for k in range(3)))
    return triads, hashlib.sha256(raw).hexdigest()


# ------------------------------------------------------------------ checks

def brent_defect(dims, triads):
    a, b, c = dims
    bad = 0
    for i in range(a):
        for j in range(b):
            for j2 in range(b):
                for k in range(c):
                    for k2 in range(c):
                        for i2 in range(a):
                            want = 1 if (j == j2 and k == k2 and i == i2) else 0
                            s = sum(U[i][j] * V[j2][k] * W[k2][i2] for U, V, W in triads)
                            bad += s != want
    return bad


def T(Mx):
    return [list(r) for r in zip(*Mx)]


def to_425(triads):
    """(U, V, W) for <2,4,5> -> (U^T, W^T, V^T) for <4,2,5> (trilinear form)."""
    return [(T(U), T(W), T(V)) for U, V, W in triads]


def flat(triad):
    return [x for Mx in triad for row in Mx for x in row]


def rank_one(triad):
    """The rank-one tensor U (x) V (x) W as a tuple (for comparison)."""
    U, V, W = triad
    a = [x for row in U for x in row]
    b = [x for row in V for x in row]
    c = [x for row in W for x in row]
    return tuple(x * y * z for x in a for y in b for z in c)


def check(scheme_path, lille_path=None):
    tri = load_scheme(scheme_path)
    print('scheme', scheme_path, 'sha256', hashlib.sha256(open(scheme_path, 'rb').read()).hexdigest())
    print('defect <2,4,5> over Q:', brent_defect((N, M, P), tri))
    t425 = to_425(tri)
    print('defect <4,2,5> over Q:', brent_defect((4, 2, 5), t425))
    vals = sorted({x for tr in tri for x in flat(tr)})
    print('coefficient set:', [str(x) for x in vals])
    if lille_path:
        lil, sha = load_lille(lille_path)
        print('Lille file sha256(bz2):', sha)
        print('Lille defect <2,4,5> over Q:', brent_defect((N, M, P), lil))
        same_order = all(a == b for a, b in zip(tri, lil))
        print('identical triads in the same order:', same_order)
        ra = sorted(rank_one(t) for t in tri)
        rb = sorted(rank_one(t) for t in lil)
        print('same multiset of rank-one terms:', ra == rb)
        if not same_order:
            for t, (a, b) in enumerate(zip(tri, lil)):
                if a != b:
                    print('  term', t + 1, 'differs as triad; same rank-one tensor:',
                          rank_one(a) == rank_one(b))


# ------------------------------------------------------------------ Lean

def integer_tables(scheme_path):
    tri = to_425(load_scheme(scheme_path))
    # lean indexing: u r i j = U'[i][j], v r p q = V'[p][q], w r s q = W'[q][s]
    us, vs, ws, ks = [], [], [], []
    for U, V, W in tri:
        Cm = T(W)  # 4 x 5: coefficient of C[s][q]
        parts = []
        for Mx in (U, V, Cm):
            e = [v2(x) for row in Mx for x in row if x != 0]
            parts.append(-min(e))  # scale by 2^a makes the factor integral
        us.append(U); vs.append(V); ws.append(Cm); ks.append(parts)
    K = max(sum(p) for p in ks)
    out = []
    for (U, V, Cm), (a, b, c) in zip(zip(us, vs, ws), ks):
        c += K - (a + b + c)  # put any surplus on w
        sU = [[x * 2 ** a for x in row] for row in U]
        sV = [[x * 2 ** b for x in row] for row in V]
        sC = [[x * 2 ** c for x in row] for row in Cm]
        for Mx in (sU, sV, sC):
            assert all(x.denominator == 1 for row in Mx for x in row)
        out.append(([[int(x) for x in r] for r in sU], [[int(x) for x in r] for r in sV],
                    [[int(x) for x in r] for r in sC]))
    # integer tensor identity
    for i in range(4):
        for j in range(2):
            for p in range(2):
                for q in range(5):
                    for s in range(4):
                        for t in range(5):
                            sm = sum(u[i][j] * v[p][q] * w[s][t] for u, v, w in out)
                            want = 2 ** K if (i == s and j == p and q == t) else 0
                            assert sm == want, (i, j, p, q, s, t, sm)
    return out, K


def lean_tables(scheme_path):
    out, K = integer_tables(scheme_path)

    def row(r):
        return '![' + ', '.join(str(x) for x in r) + ']'

    def mat(Mx):
        return '![' + ', '.join(row(r) for r in Mx) + ']'

    lines = ['-- K = %d (the tensor identity has the factor 2^%d = %d)' % (K, K, 2 ** K)]
    for name, idx, typ in (('u', 0, 'Fin 32 → Fin 4 → Fin 2 → ℤ'),
                           ('v', 1, 'Fin 32 → Fin 2 → Fin 5 → ℤ'),
                           ('w', 2, 'Fin 32 → Fin 4 → Fin 5 → ℤ')):
        lines.append('def %s : %s :=' % (name, typ))
        lines.append('  ![')
        for r, tr in enumerate(out):
            sep = ']' if r == len(out) - 1 else ','
            lines.append('    %s%s  -- product %d' % (mat(tr[idx]), sep, r + 1))
        lines.append('')
    print('\n'.join(lines))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'extract':
        extract(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == 'check':
        check(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == 'lean':
        lean_tables(sys.argv[2])
    else:
        raise SystemExit(__doc__)
