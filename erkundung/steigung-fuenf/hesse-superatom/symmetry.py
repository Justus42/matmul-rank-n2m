"""Ausserhalb der Stufen, ungeprueft, kein Status.

Projective symmetries of the Hesse configuration (Hessian group, order 216) as permutations of the
21 points and 12 lines of hesse_lib.hesse, symmetries of kernels, and export of one symmetry for hsearch.

Generators (matrices acting on point coordinates):
    a = diag(1, w, w^2)      translation
    b = (x, y, z) -> (y, z, x)   translation
    d = diag(1, 1, w)        fixes the three flex points on z = 0
    p = (x, y, z) -> (x, z, y)   involution
    v = (w^(ij))             Fourier matrix, order 4 on the configuration
Usage:
    python3 symmetry.py q group                      order and element statistics of the generated group
    python3 symmetry.py q kernel NAME                symmetries of the skeleton of SS / F27 / F40 (with colour action)
    python3 symmetry.py q kernel-export NAME OUT     a symmetry of the weighted kernel (weights permuted), written for hsearch
    python3 symmetry.py q export WORD COLOURS WEIGHT OUT
        WORD    word in the generators, e.g. a, d, ab, p
        COLOURS image of the colours 0,1,2, e.g. 012 or 120
        WEIGHT  diag:k1,k2,...  (matrix diag(w^k1, ...))  or  perm:i1,i2,...  (e_j -> e_(i_j))
"""
import sys
from hesse_lib import Field, hesse, net_kernel


def mat_apply(F, M, p):
    return tuple(F.add(F.add(F.mul(M[r][0], p[0]), F.mul(M[r][1], p[1])), F.mul(M[r][2], p[2])) for r in range(3))


def generators(F):
    w = F.omega; w2 = F.mul(w, w); o = F.el(1)
    return {'a': [[o, 0, 0], [0, w, 0], [0, 0, w2]],
            'b': [[0, o, 0], [0, 0, o], [o, 0, 0]],
            'd': [[o, 0, 0], [0, o, 0], [0, 0, w]],
            'p': [[o, 0, 0], [0, 0, o], [0, o, 0]],
            'v': [[o, o, o], [o, w, w2], [o, w2, w]]}


def action(F, G, M):
    """Permutation of the 21 points and of the 12 lines induced by the matrix M; None if M is no symmetry."""
    idx = {p: i for i, p in enumerate(G['pts'])}
    gP = []
    for p in G['pts']:
        img = F.norm(mat_apply(F, M, p))
        if img not in idx: return None
        gP.append(idx[img])
    if sorted(gP) != list(range(len(gP))): return None
    key = {frozenset(L['flex']): i for i, L in enumerate(G['lines'])}
    gL = []
    for L in G['lines']:
        img = frozenset(gP[i] for i in L['flex'])
        if img not in key: return None
        gL.append(key[img])
    return tuple(gP), tuple(gL)


def word_action(F, G, word):
    gens = generators(F); n = len(G['pts'])
    gP, gL = tuple(range(n)), tuple(range(12))
    for ch in word:
        act = action(F, G, gens[ch]); assert act is not None, 'generator %s is no symmetry' % ch
        gP = tuple(act[0][i] for i in gP); gL = tuple(act[1][i] for i in gL)
    return gP, gL


def group(F, G):
    gens = [action(F, G, M) for M in generators(F).values()]
    assert all(g is not None for g in gens)
    n = len(G['pts']); e = (tuple(range(n)), tuple(range(12)))
    seen = {e}; todo = [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = (tuple(g[0][i] for i in x[0]), tuple(g[1][i] for i in x[1]))
            if y not in seen: seen.add(y); todo.append(y)
    return sorted(seen)


def order(g):
    n = len(g[0]); x = g[0]; k = 1
    while x != tuple(range(n)): x = tuple(g[0][i] for i in x); k += 1
    return k


def skeleton(kernel):
    return sorted((t[0], tuple(t[1])) for t in kernel)


def image_skeleton(kernel, g, col):
    out = []
    for t in kernel:
        tri = [None] * 3
        for c in range(3): tri[col[c]] = g[0][t[1][c]]
        out.append((g[1][t[0]], tuple(tri)))
    return sorted(out)


def write_sym(out, n, E, gP, gL, col, M):
    with open(out, 'w') as f:
        f.write('%d %d\n' % (n, E))
        f.write(' '.join(map(str, gP)) + '\n' + ' '.join(map(str, gL)) + '\n' + ' '.join(map(str, col)) + '\n')
        for row in M: f.write(' '.join(map(str, row)) + '\n')


def main():
    q = int(sys.argv[1]); F = Field(q); G = hesse(F); cmd = sys.argv[2]
    if cmd == 'group':
        H = group(F, G); hist = {}
        for g in H:
            fixed = sum(g[0][i] == i for i in range(9)); k = (order(g), fixed); hist[k] = hist.get(k, 0) + 1
        print('q=%d group order %d; (element order, fixed flex points): count %s' % (q, len(H), sorted(hist.items())))
    elif cmd == 'kernel':
        import itertools
        K = net_kernel(F, G, sys.argv[3]); sk = skeleton(K); H = group(F, G); hits = {}
        for g in H:
            for col in itertools.permutations(range(3)):
                if image_skeleton(K, g, col) == sk:
                    k = (order(g), ''.join(map(str, col)), sum(g[0][i] == i for i in range(9))); hits[k] = hits.get(k, 0) + 1
        print('q=%d %s: skeleton symmetries (order of g, colour image, fixed flex points): count' % (q, sys.argv[3]))
        for k, v in sorted(hits.items()): print('  ', k, v)
    elif cmd == 'kernel-export':
        import itertools
        K = net_kernel(F, G, sys.argv[3]); H = group(F, G); E = len(K[0][2])
        full = sorted((t[0], tuple(t[1]), tuple(t[2])) for t in K); done = False
        for g in H:
            if order(g) == 1 or done: continue
            for col in itertools.permutations(range(3)):
                if image_skeleton(K, g, col) != skeleton(K) or done: continue
                for perm in itertools.permutations(range(E)):
                    img = []
                    for t in K:
                        tri = [None] * 3
                        for c in range(3): tri[col[c]] = g[0][t[1][c]]
                        a = [0] * E
                        for j in range(E): a[perm[j]] = t[2][j]
                        img.append((g[1][t[0]], tuple(tri), tuple(a)))
                    if sorted(img) == full:
                        M = [[0] * E for _ in range(E)]
                        for j in range(E): M[perm[j]][j] = F.el(1)
                        write_sym(sys.argv[4], order(g), E, g[0], g[1], col, M)
                        print('wrote %s: order %d, colours %s, weight permutation %s' % (sys.argv[4], order(g), col, perm)); done = True; break
        if not done: print('no symmetry with permuted weights found')
    elif cmd == 'export':
        word, colours, weight, out = sys.argv[3:7]
        gP, gL = word_action(F, G, word); n = order((gP, gL))
        col = [int(c) for c in colours]
        kind, vals = weight.split(':'); vals = [int(x) for x in vals.split(',')]; E = len(vals)
        M = [[0] * E for _ in range(E)]
        if kind == 'diag':
            w = F.omega
            for i, k in enumerate(vals):
                x = F.el(1)
                for _ in range(k % 3): x = F.mul(x, w)
                M[i][i] = x
        else:
            for j, i in enumerate(vals): M[i][j] = F.el(1)
        write_sym(out, n, E, gP, gL, col, M)
        print('wrote %s: word %s, order %d on the configuration, colours %s, weight %s' % (out, word, n, colours, weight))


if __name__ == '__main__': main()
