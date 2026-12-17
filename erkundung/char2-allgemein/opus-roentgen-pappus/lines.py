"""Exact computation of d_G = dim(B ∩ (A⊗G)^3) for ALL lines G = F g in U.

Method (exact, complete): x⊗g ∈ B with x ∈ F^9 = A^3.  For every projective
x compute the subspace U_x = {u in U : x⊗u ∈ B} (linear in u).  A line G has
d_G >= 1 iff g lies in some U_x.  So the set of lines with d_G >= 1 is the
union of the projective spaces P(U_x); for each such line we compute d_G
directly as dim{x : x⊗g ∈ B}.  All other lines have d_G = 0.

Usage: python3 lines.py <scheme.json> [more ...]
"""
import sys, time, json
import numpy as np
from scheme import load, objects


def kron_index(m):
    return None


def dG_line(F, C3, g):
    """C3: c x 9 x m annihilator of B. returns basis of {x : x⊗g ∈ B}."""
    Cg = np.zeros(C3.shape[:2], dtype=np.int32)
    for k in range(len(g)):
        if g[k]:
            Cg = F.ADD[Cg, F.MUL[g[k], C3[:, :, k]]]
    return F.nullspace(Cg)


def dG_direct(F, B, Gbasis, m):
    """Sol's alternative: d_G = dim B - rank Pi^3(B) for the projection U -> U/G."""
    # complement coordinates: functionals vanishing on G
    Ann = F.nullspace(np.asarray(Gbasis))      # (m-j) x m, rows = functionals
    nb = len(B)
    B3 = B.reshape(nb, 9, m)
    proj = np.zeros((nb, 9, len(Ann)), dtype=np.int32)
    for k in range(m):
        proj = F.ADD[proj, F.MUL[B3[:, :, k][:, :, None], Ann[:, k][None, None, :]]]
    return nb - F.rank(proj.reshape(nb, -1))


def normalize(F, v):
    nz = np.nonzero(v)[0][0]
    return tuple(int(x) for x in F.MUL[F.INV[v[nz]], v])


def scan_lines(S, verbose=True):
    F, m = S['F'], S['m']
    O = objects(S, 0)
    B = O['B']
    C = F.annihilator(B)                   # c x 9m
    C3 = C.reshape(len(C), 9, m)
    X = F.proj_points(9)
    lines = set()
    t0 = time.time()
    for x in X:
        Cx = np.zeros((len(C), m), dtype=np.int32)
        for al in range(9):
            if x[al]:
                Cx = F.ADD[Cx, F.MUL[x[al], C3[:, al, :]]]
        N = F.nullspace(Cx)
        if len(N):
            # all projective points of span(N)
            if len(N) > 6:
                raise RuntimeError('U_x too large: %d' % len(N))
            P = F.proj_points(len(N))
            for c in P:
                lines.add(normalize(F, F.lincomb(c, N) if len(N) > 1 else F.MUL[c[0], N[0]]))
    res = {}
    for g in lines:
        Xg = dG_line(F, C3, np.array(g, dtype=np.int32))
        res[g] = len(Xg)
    if verbose:
        print('  scanned %d projective x in %.1fs; lines with d_G>=1: %d' % (len(X), time.time() - t0, len(res)))
    return res, B, C3


if __name__ == '__main__':
    for path in sys.argv[1:]:
        S = load(path)
        F, m = S['F'], S['m']
        res, B, C3 = scan_lines(S)
        hist = {}
        for g, d in res.items():
            hist[d] = hist.get(d, 0) + 1
        q = F.q
        nlines = (q ** m - 1) // (q - 1)
        hist[0] = nlines - len(res)
        print(path.split('/')[-1], F.name, 'm', m, 'r', S['r'], 'dimB', len(B), 'lines', nlines,
              'histogram d_G:', dict(sorted(hist.items())))
        # cross-check with the direct formula on all lines with d>=1 and 200 random lines
        rng = np.random.default_rng(1)
        bad = 0
        for g, d in res.items():
            if dG_direct(F, B, [list(g)], m) != d: bad += 1
        for _ in range(200):
            g = rng.integers(0, q, m).astype(np.int32)
            if not g.any(): continue
            gn = normalize(F, g)
            d = res.get(gn, 0)
            if dG_direct(F, B, [list(gn)], m) != d: bad += 1
        print('  cross-check (Sol: d_G = dim B - rank Pi^3 B): mismatches', bad)
        big = sorted([(d, g) for g, d in res.items() if d >= 2], reverse=True)
        for d, g in big[:40]:
            print('  d_G=%d  g=%s' % (d, ''.join(str(x) for x in g)))
