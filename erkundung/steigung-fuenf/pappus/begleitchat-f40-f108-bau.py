"""Außerhalb der Stufen, ungeprüft, kein Status.

Build Fable's F40 (claude/fable-umleitung.md section 4, table) and F108 (section 5, flip rule) over GF(11).
Usage: python3 -I begleitchat-f40-f108-bau.py f40|f108 > KERN.json
"""
import json, sys, itertools
p = 11
def cross(u, v): return [(u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p]
def norm(v):
    i = next(i for i, x in enumerate(v) if x % p); inv = pow(v[i], p-2, p); return [x*inv % p for x in v]
def det(a, b, c): return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % p
A = {1: [1,0,0], 2: [0,0,1], 3: [1,5,9]}; B = {1: [0,1,0], 2: [1,10,1], 3: [1,1,2]}; C = {1: [1,1,0], 2: [0,1,10], 3: [1,10,9]}
# lines l_ik = A_i C_k, B-point j = k - i + 1 mod 3 (1..3)
L = {(i, k): (i, (k - i) % 3 + 1, k) for i in (1, 2, 3) for k in (1, 2, 3)}
for (i, k), (a, b, c) in L.items(): assert det(A[a], B[b], C[c]) == 0, (i, k)
line = lambda ik: cross(A[L[ik][0]], C[L[ik][2]])
meet = lambda s, t: norm(cross(line(s), line(t)))
mode = sys.argv[1]
terms = []
if mode == 'f40':
    e = 6
    ap, bp, cp = meet((1,2), (2,1)), meet((1,1), (3,2)), meet((1,3), (3,1))
    bpp, cpp = meet((2,2), (3,1)), meet((2,3), (3,2))
    print('a\'', ap, 'b\'', bp, 'c\'', cp, 'b\'\'', bpp, 'c\'\'', cpp, file=sys.stderr)
    E = lambda *ix: [1 if v in ix else 0 for v in range(e)]
    def pure(ik, *atoms):
        a, b, c = L[ik]
        for v in atoms: terms.append(((A[a], B[b], C[c]), E(v)))
    def red(ik, pts, w): terms.append((pts, w))
    pure((1,1), 2, 3, 5); red((1,1), (A[1], bp, C[1]), E(0, 2))
    pure((1,2), 0, 2, 4); red((1,2), (ap, B[2], C[2]), E(0, 1))
    pure((1,3), 3, 4, 5); red((1,3), (A[1], B[3], cp), E(0, 4))
    pure((2,1), 1, 3, 5); red((2,1), (ap, B[3], C[1]), E(0, 1))
    pure((2,2), 2, 3, 4); red((2,2), (A[2], bpp, C[2]), E(1, 3))
    pure((2,3), 2, 4, 5); red((2,3), (A[2], B[2], cpp), E(1, 5))
    pure((3,1), 0, 1, 2, 5); red((3,1), (A[3], bpp, C[1]), E(1, 3)); red((3,1), (A[3], B[2], cp), E(0, 4))
    pure((3,2), 0, 1, 3, 4); red((3,2), (A[3], bp, C[2]), E(0, 2)); red((3,2), (A[3], B[3], cpp), E(1, 5))
    pure((3,3), 2, 3, 4, 5)
else:  # F108: all 18 triangle atoms, every redirect paired with its flip partner
    tri = [(a, b, c) for a in (1,2,3) for b in (1,2,3) for c in (1,2,3) if (a, b, c) not in L.values()]
    assert len(tri) == 18; e = 18; idx = {t: n for n, t in enumerate(tri)}
    # parallel classes: lines sharing no net point
    disjoint = lambda s, t: all(L[s][r] != L[t][r] for r in range(3))
    for ik in L:
        cls = [t for t in L if t == ik or disjoint(ik, t)]
        assert len(cls) == 3
        P3 = [line(t) for t in cls]; assert det(*P3) != 0, ('concurrent class', cls)
    def redline(Z, col):  # line containing Z's point of colour col and no other Z point
        out = [ik for ik in L if L[ik][col] == Z[col] and all(L[ik][r] != Z[r] for r in range(3) if r != col)]
        assert len(out) == 1; return out[0]
    def flip(Z, col):
        cand = [W for W in tri if W != Z and all(W[r] == Z[r] for r in range(3) if r != col)]
        assert len(cand) == 1; return cand[0]
    pts = lambda ik: (A[L[ik][0]], B[L[ik][1]], C[L[ik][2]])
    for Z in tri:
        for ik in L:
            hits = [r for r in range(3) if L[ik][r] == Z[r]]
            if not hits: terms.append((pts(ik), [1 if v == idx[Z] else 0 for v in range(e)]))
        for col in range(3):
            s = redline(Z, col); W = flip(Z, col); s2 = redline(W, col)
            assert s != s2 and disjoint(s, s2)
            z = meet(s, s2); tp = list(pts(s)); tp[col] = z
            terms.append((tuple(tp), [1 if v in (idx[Z], idx[W]) else 0 for v in range(e)]))
bad = [n for n, (t, w) in enumerate(terms) if det(*t)]
print(mode, 'terms', len(terms), 'e', e, 'non-collinear', bad, file=sys.stderr)
json.dump({'p': p, 'ell': len(terms), 'points': [list(map(list, t)) for t, _ in terms],
           'weights': [[w[i] for _, w in terms] for i in range(e)]}, sys.stdout)
