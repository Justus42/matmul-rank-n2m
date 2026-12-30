"""Configurations of the injective case j = 1 (14.8) as maps A -> V.

A configuration of the relation space R (dim 4) is given block by block: for
block b the map f_b : A -> V = F_2^4 = R^*, a |-> (rho_k(a in block b))_k.
A map is a 12-bit int, bits 4i..4i+3 = image of e_i.
lin : blocks h1, h2 (moving U1, U2), then the constant columns y_1..y_r
full: blocks h1, h2, h3, then y_1..y_r
Free constant blocks are zero maps.  The full-width model has 6 blocks
(n = 5 plus G_+; lin: n0 = 4 constants, full: n0 = 3), dim W = 14.

This module wraps the model of ../opus-vh-14-8 (modell.py, injektiv.py,
gf2.py; unchanged) and adds the kappa test.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(os.path.dirname(HERE), 'opus-vh-14-8')
sys.path.insert(0, OLD)
sys.path.insert(0, HERE)  # own modules first (gegenproben.py exists in both)

import injektiv  # noqa: E402
from gf2 import nullspace, rank, echelon, reduce_vec  # noqa: E402

# the old modules put their own directory first; keep ours in front
# (both directories contain a gegenproben.py)
while HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)

NU = {'lin': 2, 'full': 3}
NBLOCKS = 6
_models = {}


def model(typ, nconst):
    key = (typ, nconst)
    if key not in _models:
        _models[key] = injektiv.build(typ, nconst)
    return _models[key]


def rel_from_maps(maps):
    """The four relations rho_k as covectors (bit 3b+i = rho_k(e_i in block b))."""
    rel = [0, 0, 0, 0]
    for b, m in enumerate(maps):
        for i in range(3):
            img = (m >> (4 * i)) & 15
            for k in range(4):
                if img >> k & 1:
                    rel[k] |= 1 << (3 * b + i)
    return rel


def maps_from_rel(rel, nb):
    out = []
    for b in range(nb):
        m = 0
        for i in range(3):
            v = 0
            for k, r in enumerate(rel):
                if (r >> (3 * b + i)) & 1:
                    v |= 1 << k
            m |= v << (4 * i)
        out.append(m)
    return out


def kappa_kernel_dim(rel, nb):
    """dim Ker kappa.  A kernel element is sum_a e_a (x) G_a with G_a in T,
    G_a = sum_b c_{a,b} (projection to block b); it lies in Ker kappa iff the
    matrix (G_1 x, G_2 x, G_3 x) is symmetric for every x, i.e. iff the three
    covectors phi_{aa'}(c) = sum_b c_{a,b} e*_{a'}|_b + c_{a',b} e*_a|_b lie in R."""
    d = 3 * nb
    piv = echelon(rel)
    cols = []
    for a in range(3):
        for b in range(nb):
            img = 0
            for k, (p, q) in enumerate(((0, 1), (0, 2), (1, 2))):
                v = 0
                if a == p:
                    v |= 1 << (3 * b + q)
                if a == q:
                    v |= 1 << (3 * b + p)
                img |= reduce_vec(v, piv) << (k * d)
            cols.append(img)
    rows = {}
    for i, r in enumerate(cols):
        bit = 0
        while r:
            if r & 1:
                rows[bit] = rows.get(bit, 0) | (1 << i)
            r >>= 1
            bit += 1
    return len(nullspace(list(rows.values()), 3 * nb))


def kH(typ, rel):
    nu = NU[typ]
    hs = [tuple((r >> (3 * i)) & 7 for i in range(nu)) for r in rel]
    return injektiv.kH_ok(typ, hs)


def input_passes(typ, maps, width=None):
    """Input fixpoint test on the model with len(maps) (or width) blocks."""
    nb = width or len(maps)
    maps = list(maps) + [0] * (nb - len(maps))
    M = model(typ, nb - NU[typ])
    rel = rel_from_maps(maps)
    W = nullspace(rel, M.d)
    Wf, seq = M.input_fixpoint(W)
    return len(Wf) == len(W), seq


def full_check(typ, maps, transporter_typ=None):
    """All linear tests in full width (6 blocks): returns
    (dim W, input passes, price, k_H = m, dim Ker kappa)."""
    maps = list(maps) + [0] * (NBLOCKS - len(maps))
    M = model(transporter_typ or typ, NBLOCKS - NU[typ])
    rel = rel_from_maps(maps)
    assert rank(rel) == 4
    W = nullspace(rel, M.d)
    Wf, _ = M.input_fixpoint(W)
    return (len(W), len(Wf) == len(W), M.price(W), kH(typ, rel),
            kappa_kernel_dim(rel, NBLOCKS))


def parse_s(line):
    """'S idx typ nm m_0 .. m_{nm-1} price' -> (typ, maps, price)."""
    t = line.split()
    typ, nm = t[2], int(t[3])
    return typ, [int(x) for x in t[4:4 + nm]], int(t[4 + nm])


def fmt_map(m):
    """columns f(e_1) f(e_2) f(e_3), each as bits k = 1..4 (rho_1..rho_4)."""
    return ' '.join(''.join(str((m >> (4 * i + k)) & 1) for k in range(4)) for i in range(3))


def rel_str(typ, maps):
    """The relations rho_1..rho_4 as sums of coordinates, e.g. 'u1^1 + c1^2'
    (u_i moving block i, c_j constant block j, upper index = coordinate in A)."""
    nu = NU[typ]
    names = ['u%d' % (i + 1) for i in range(nu)] + ['c%d' % (j + 1) for j in range(len(maps) - nu)]
    out = []
    for k in range(4):
        terms = ['%s^%d' % (names[b], i + 1) for b, m in enumerate(maps) for i in range(3)
                 if (m >> (4 * i + k)) & 1]
        out.append('rho%d = %s' % (k + 1, ' + '.join(terms)))
    return out
