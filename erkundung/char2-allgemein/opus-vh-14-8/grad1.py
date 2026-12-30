"""j = 1, rank-one alternative, degree-one type: H(s) = G + s G_*, G_* = w (x) xi, w = e_1.

Own enumeration of all two-dimensional relation spaces R (up to the symmetries
listed in the report, section 3) and the two tests of the local model:
input fixpoint (W_out = W) and output price (OQ).

Relation pair (r^1, r^2) on the local coordinates (G: 3 bits, C_1..C_r: 3 bits
each, xi: 1 bit).  Column of a block = (r^1|block, r^2|block) in F_2^6
(bits 0..2 relation 1, bits 3..5 relation 2).  g = column of G, z = xi bits,
U = span(columns of the constants) + <g>.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from itertools import product
from gf2 import subspaces, basis, rank, echelon, reduce_vec
from modell import Model, ann

S_POLY = 0b10  # the polynomial s


def mat_vec3(Mrows, v):
    """Mrows: list of 3 row masks (row i acts on bits of v)."""
    r = 0
    for i, row in enumerate(Mrows):
        if bin(row & v).count("1") & 1:
            r |= 1 << i
    return r


def gl3():
    out = []
    for c0, c1, c2 in product(range(1, 8), repeat=3):
        cols = [c0, c1, c2]
        # columns -> rows
        rows = [sum(((cols[j] >> i) & 1) << j for j in range(3)) for i in range(3)]
        # invertible?
        if rank(rows) == 3:
            out.append(cols)
    return out


def transpose_inv(cols):
    # matrix with given columns; return rows of its inverse transpose acting on covectors
    # covector h maps to C^{-T} h; compute by brute force
    def app(c, v):
        r = 0
        for j in range(3):
            if v >> j & 1:
                r ^= c[j]
        return r
    # find inverse columns
    inv = []
    for j in range(3):
        for x in range(8):
            if app(cols, x) == 1 << j:
                inv.append(x)
    # inverse matrix columns inv; inverse-transpose acting on h: h' = C^{-T} h,
    # i.e. h'_i = sum_k (C^{-1})_{k i} h_k = <column i of C^{-1}, h>
    def act(h):
        r = 0
        for i in range(3):
            if bin(inv[i] & h).count("1") & 1:
                r |= 1 << i
        return r
    return act


def group_elements():
    """Pairs (act_on_column6, act_on_z2): Stab(e_1) in GL_3 (dual action) x GL_2."""
    stab = [c for c in gl3() if c[0] == 1]
    gl2 = [((a, b), (c, d)) for a, b, c, d in product((0, 1), repeat=4) if (a * d + b * c) % 2 == 1]
    els = []
    for c in stab:
        act3 = transpose_inv(c)
        table3 = [act3(h) for h in range(8)]
        for (m11, m12), (m21, m22) in gl2:
            def col(v, t=table3, m=(m11, m12, m21, m22)):
                c1, c2 = t[v & 7], t[v >> 3]
                n1 = (c1 if m[0] else 0) ^ (c2 if m[1] else 0)
                n2 = (c1 if m[2] else 0) ^ (c2 if m[3] else 0)
                return n1 | (n2 << 3)
            def zz(z, m=(m11, m12, m21, m22)):
                z1, z2 = z & 1, z >> 1
                return ((m[0] & z1) ^ (m[1] & z2)) | (((m[2] & z1) ^ (m[3] & z2)) << 1)
            coltab = [col(v) for v in range(64)]
            ztab = [zz(z) for z in range(4)]
            els.append((coltab, ztab))
    return els


def span_set(vecs):
    s = {0}
    for v in vecs:
        s |= {x ^ v for x in s}
    return s


# moving families of the rank-one alternative (report section 3.1):
# each moving block i carries H_i = f_i(s) G_i + g_i(s) G_*
FAMILIES = {
    'grad1': [(1, S_POLY)],                      # H = G + s G_*
    'grad2': [(S_POLY, 0b101)],                   # H = s G + (1 + s^2) G_*
    'zwei': [(S_POLY, 1), (1, S_POLY)],           # H1 = s G1 + G_*, H2 = G2 + s G_*
}


def build_family(fam, gs, z, Sb):
    """Local model: moving blocks G_1..G_t (columns gs), constants Sb, xi."""
    mv = FAMILIES[fam]
    t = len(mv)
    r = len(Sb)
    nb = t + r
    d = 3 * nb + 1
    hull = []
    for b in range(nb):
        hull.append([(1 << (k - 3 * b)) if 3 * b <= k < 3 * b + 3 else 0 for k in range(d)])
    hull.append([1 if k == d - 1 else 0 for k in range(d)])  # G_* = e_1 (x) xi
    star = nb
    trans = [[(f, i), (gg, star)] for i, (f, gg) in enumerate(mv)]
    trans += [[(1, t + j)] for j in range(r)]
    rel = [0, 0]
    cols = list(gs) + list(Sb)
    for i in range(2):
        for b, c in enumerate(cols):
            rel[i] |= ((c >> (3 * i)) & 7) << (3 * b)
        if z >> i & 1:
            rel[i] |= 1 << (d - 1)
    return Model(d, hull, trans), rel, d


def build(g, z, Sb):
    return build_family('grad1', [g], z, Sb)


def evaluate_family(fam, gs, z, Sb):
    M, rel, d = build_family(fam, gs, z, Sb)
    if rank(rel) < 2:
        return None
    W = ann(rel, d)
    Wf, seq = M.input_fixpoint(W)
    if len(Wf) < len(W):
        return ('input', seq)
    return ('price', M.price(W))


def evaluate(g, z, Sb):
    return evaluate_family('grad1', [g], z, Sb)


def complement_basis(U, g):
    """Basis of a complement of <g> in the subspace U (given as set)."""
    piv = echelon([g]) if g else {}
    out = []
    for v in sorted(U):
        if v == 0:
            continue
        w = reduce_vec(v, piv)
        if w:
            piv = echelon(list(piv.values()) + [w])
            out.append(v)
    return out


def orbits(maxr):
    """Orbit representatives (g, z, U) under the symmetry group, dim U/<g> <= maxr."""
    G = group_elements()
    reps = []
    done_gz = set()
    for g in range(64):
        for z in range(4):
            if (g, z) in done_gz:
                continue
            orbit_gz = {(ct[g], zt[z]) for ct, zt in G}
            done_gz |= orbit_gz
            stab = [ct for ct, zt in G if ct[g] == g and zt[z] == z]
            seen = set()
            if g:
                lb = g.bit_length() - 1
                cols = [k for k in range(6) if k != lb]
                subs = []
                for Ssub in subspaces(5, maxr):
                    vecs = []
                    for v in Ssub:
                        x = 0
                        for i, k in enumerate(cols):
                            if v >> i & 1:
                                x |= 1 << k
                        vecs.append(x)
                    subs.append(vecs + [g])
            else:
                subs = [list(Ssub) for Ssub in subspaces(6, maxr)]
            for vecs in subs:
                U = span_set(vecs)
                key = min(tuple(sorted(ct[u] for u in U)) for ct in stab)
                if key in seen:
                    continue
                seen.add(key)
                reps.append((g, z, frozenset(U)))
    return reps


def orbits_two(maxr):
    """Orbit representatives (g1, g2, z, U) for two moving blocks,
    U = span(constant columns) + <g1, g2>, dim U/<g1,g2> <= maxr."""
    G = group_elements()
    reps = []
    done = set()
    for g1 in range(64):
        for g2 in range(64):
            for z in range(4):
                if (g1, g2, z) in done:
                    continue
                done |= {(ct[g1], ct[g2], zt[z]) for ct, zt in G}
                stab = [ct for ct, zt in G if ct[g1] == g1 and ct[g2] == g2 and zt[z] == z]
                base = basis([g1, g2])
                piv = echelon(base)
                lead = set(piv.keys())
                cols = [k for k in range(6) if k not in lead]
                seen = set()
                for Ssub in subspaces(len(cols), maxr):
                    vecs = []
                    for v in Ssub:
                        x = 0
                        for i, k in enumerate(cols):
                            if v >> i & 1:
                                x |= 1 << k
                        vecs.append(x)
                    U = span_set(vecs + base)
                    key = min(tuple(sorted(ct[u] for u in U)) for ct in stab)
                    if key in seen:
                        continue
                    seen.add(key)
                    reps.append((g1, g2, z, frozenset(U)))
    return reps


def complement_basis2(U, gs):
    piv = echelon([g for g in gs if g])
    out = []
    for v in sorted(U):
        if v == 0:
            continue
        w = reduce_vec(v, piv)
        if w:
            piv = echelon(list(piv.values()) + [w])
            out.append(v)
    return out
