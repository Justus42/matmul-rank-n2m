"""Extract the shorter scheme from a hyperplane hit and check it.
usage: extract.py m spanfile phi[,phi2,...] out.txt
spanfile: scheme of length r ('A B [C]'); phi in hyp's V basis (independent path vectors in list
order).  Collects all rank-one A (x) B with z(A,B) in ker phi (all given phi), picks r-s independent
ones (s = number of independent functionals), solves the
outputs C linearly (sum_t C_t[i,l] x_t = tau_{il}) and runs the full Brent check."""
import sys, io64
from brute import path, prod


def main():
    m = int(sys.argv[1]); _, terms = io64.load_txt(sys.argv[2]); phis = [int(x) for x in sys.argv[3].split(',')]; r = len(terms)
    ech = {}; nb = 0
    for A, B, *_ in terms:
        v, c = path(A, B, m), 0
        while v:
            h = v.bit_length()
            if h not in ech:
                ech[h] = (v, c ^ (1 << nb)); nb += 1; break
            v ^= ech[h][0]; c ^= ech[h][1]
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
    cand = []
    for A in range(1, 64):
        piv, kern = {}, []
        for b in range(2 * m):
            v, c = resid(path(A, 1 << b, m)), 1 << b
            while v:
                h = v.bit_length()
                if h not in piv:
                    piv[h] = (v, c); break
                v ^= piv[h][0]; c ^= piv[h][1]
            if not v:
                kern.append(c)
        # subspace of kern on which all phis vanish: eliminate on the value vectors
        vals = [(sum((bin(coords(path(A, B, m)) & ph).count('1') % 2) << j for j, ph in enumerate(phis)), B) for B in kern]
        piv2 = {}
        for v, B in vals:
            while v:
                h = v.bit_length()
                if h not in piv2:
                    piv2[h] = (v, B); break
                v ^= piv2[h][0]; B ^= piv2[h][1]
            if not v and B:
                cand.append((A, B))
    # independent subset
    e, sel = {}, []
    for A, B in cand:
        v = prod(A, B, m)
        while v:
            h = v.bit_length()
            if h not in e:
                e[h] = v; sel.append((A, B)); break
            v ^= e[h]
    nphi = len({p for p in phis if p})  # caller passes independent functionals
    print('rank-one candidates', len(cand), 'independent', len(sel), 'target', r - nphi)
    if len(sel) != r - nphi:
        return 1
    # solve outputs: tau_{il} = sum_j e_{ij} (x) e_{jl}
    vecs = [prod(A, B, m) for A, B in sel]
    ech2 = {}
    for t, v in enumerate(vecs):
        c = 1 << t
        while v:
            h = v.bit_length()
            if h not in ech2:
                ech2[h] = (v, c); break
            v ^= ech2[h][0]; c ^= ech2[h][1]
    C = [0] * len(sel)
    for i in range(3):
        for l in range(m):
            tau = 0
            for j in range(2):
                tau |= 1 << ((i * 2 + j) * 2 * m + j * m + l)
            v, c = tau, 0
            while v:
                h = v.bit_length()
                if h not in ech2:
                    print('output', i, l, 'not in span'); return 1
                v ^= ech2[h][0]; c ^= ech2[h][1]
            for t in range(len(sel)):
                if c >> t & 1:
                    C[t] |= 1 << (i * m + l)
    out = [(A, B, C[t]) for t, (A, B) in enumerate(sel)]
    bad = io64.brent_errors(m, out)
    print('scheme length', len(out), 'brent errors', bad)
    io64.write_txt(sys.argv[4], m, out, f'extracted from {sys.argv[2]} phi={sys.argv[3]}; brent errors {bad}')
    return 0 if bad == 0 else 1


sys.exit(main())
