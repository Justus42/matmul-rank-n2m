"""Per-block hyperplane data for the block-decomposed test.
For a valid scheme of <3,2,k> (its span R, path space V of dim d0): for every nonzero phi in V*
compute Act(phi) (63-bit mask of left matrices A with phi|G_A != 0) and Im(phi) (row space of psi on
the relations of this block, as reduced 63-bit basis).  Output JSON."""
import sys, json, io64
from brute import path, prod


def echelon_add(ech, v, c=0):
    while v:
        h = v.bit_length()
        if h not in ech:
            ech[h] = (v, c); return None
        v ^= ech[h][0]; c ^= ech[h][1]
    return c


def data(m, terms):
    ech, nb = {}, 0
    for A, B, *_ in terms:
        if echelon_add(ech, path(A, B, m), 1 << nb) is None:
            nb += 1
    def coords(v):
        c = 0
        while v:
            h = v.bit_length(); v ^= ech[h][0]; c ^= ech[h][1]
        return c
    def resid(v):
        for h in sorted(ech, reverse=True):
            if v >> (h - 1) & 1:
                v ^= ech[h][0]
        return v
    gens = []  # (A, B, gamma)
    for A in range(1, 64):
        piv = {}
        for b in range(2 * m):
            c = echelon_add(piv, resid(path(A, 1 << b, m)), 1 << b)
            if c is not None:
                gens.append((A, c, coords(path(A, c, m))))
    # relations
    piv, rels = {}, []
    for g, (A, B, gam) in enumerate(gens):
        c = echelon_add(piv, prod(A, B, m), 1 << g)
        if c is not None:
            rels.append(c)
    assert len(gens) - len(rels) == len(terms)
    out = []
    for phi in range(1, 1 << nb):
        act = 0
        for A, B, gam in gens:
            if bin(phi & gam).count('1') & 1:
                act |= 1 << A
        rows = {}
        for c in rels:
            G = {}
            for g, (A, B, gam) in enumerate(gens):
                if c >> g & 1:
                    G[A] = G.get(A, 0) ^ gam
            row = 0
            for A, x in G.items():
                if bin(phi & x).count('1') & 1:
                    row |= 1 << A
            echelon_add(rows, row)
        basis = sorted(v for v, _ in rows.values())
        a = bin(act).count('1')
        out.append({'phi': phi, 'act': act, 'im': basis, 'a': a, 'd': a - 1 - len(basis)})
    return nb, len(gens), len(rels), out


if __name__ == '__main__':
    m, t = io64.load_txt(sys.argv[1])
    nb, ng, nr, out = data(m, t)
    hist = {}
    for o in out:
        hist[(o['a'], o['d'])] = hist.get((o['a'], o['d']), 0) + 1
    print(sys.argv[1], 'dimV', nb, 'gens', ng, 'rels', nr, 'min d', min(o['d'] for o in out))
    print(' (a,d):count', sorted(hist.items())[:40])
    if len(sys.argv) > 2:
        json.dump({'m': m, 'dimV': nb, 'data': out}, open(sys.argv[2], 'w'))
