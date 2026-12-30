"""j = 1 without a kernel line (injective cross map A (x) T -> L).

T = M_0 (+) U, dim U = t+1, the moving part is the kernel of a primitive
polynomial normal on U.  Types (report section 4.1):
  lin   : H = U1 + s U2                      (t = 1)
  quad  : H = U1 + s^2 U2                    (t = 1)
  mixed : H = s U1 + (1+s^2) U2              (t = 1)
  full  : H1 = s U1 + U2, H2 = s U2 + U3     (t = 2)
Local coordinates: one 3-bit block per hull element (moving U_i first, then
constants C_j).  Every hull element is the projection onto its block.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modell import Model
from gf2 import rank, nullspace, basis

S = 0b10
S2 = 0b100
ONE = 1

TYPES = {
    'lin': (2, [[(ONE, 0), (S, 1)]]),
    'quad': (2, [[(ONE, 0), (S2, 1)]]),
    'mixed': (2, [[(S, 0), (ONE | S2, 1)]]),
    'full': (3, [[(S, 0), (ONE, 1)], [(S, 1), (ONE, 2)]]),
}


def build(typ, nconst):
    nu, moving = TYPES[typ]
    nb = nu + nconst
    d = 3 * nb
    hull = []
    for b in range(nb):
        hull.append([(1 << (k - 3 * b)) if 3 * b <= k < 3 * b + 3 else 0 for k in range(d)])
    trans = [list(H) for H in moving] + [[(ONE, nu + j)] for j in range(nconst)]
    return Model(d, hull, trans)


# --- exact generic rank of a binary pencil via GF(2^8) ---------------------
POLY8 = 0x11B  # x^8 + x^4 + x^3 + x + 1, irreducible


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= POLY8
    return r


def gpow(a, e):
    r = 1
    for _ in range(e):
        r = gmul(r, a)
    return r


def rank_gf256(rows):
    """rows: list of lists of GF(256) elements."""
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = next(x for x in range(1, 256) if gmul(x, rows[rk][c]) == 1)
        rows[rk] = [gmul(inv, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x ^ gmul(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


# quotient U -> K of each type: coefficient polynomials (bit masks) per U_i
QUOT = {
    'lin': [0b10, 0b01],      # U1 -> s, U2 -> 1
    'quad': [0b100, 0b01],    # U1 -> s^2, U2 -> 1
    'mixed': [0b101, 0b10],   # U1 -> 1+s^2, U2 -> s
    'full': [0b001, 0b010, 0b100],  # U1 -> 1, U2 -> s, U3 -> s^2
}


def kH_ok(typ, R_U):
    """k_H = m <=> the map R -> A*_K, rho -> sum_i quot_i(s) h_i(rho), has K-rank 3.
    R_U: list of tuples (h_1, ..., h_nu) of 3-bit covectors."""
    s = 0b10  # the class of x in GF(2^8): degree 8 over F_2, minors have degree <= 6
    q = QUOT[typ]
    vals = []
    for poly in q:
        v = 0
        e = 0
        while poly >> e:
            if poly >> e & 1:
                v ^= gpow(s, e)
            e += 1
        vals.append(v)
    # matrix 3 x len(R_U): entry (k, rho) = sum_i vals_i * bit_k(h_i(rho))
    mat = []
    for k in range(3):
        row = []
        for hs in R_U:
            x = 0
            for i, h in enumerate(hs):
                if h >> k & 1:
                    x ^= vals[i]
            row.append(x)
        mat.append(row)
    return rank_gf256(mat) == 3


# --- single-relation closures ------------------------------------------------
# For a relation rho of R, the projection of W to the U-blocks and the
# constant blocks carrying rho lies in Fix(Ann(rho)) (monotonicity of the
# input step).  Hence cl(rho) = Ann(Fix(Ann rho)) is contained in R (as far as
# supported on these blocks), dim cl(rho) <= 4, and cl(rho) meets the constant
# rows only in 0 (the 3 n_0 constant rows are independent).

from itertools import product as _product


def _gl3_cols():
    out = []
    for c in _product(range(1, 8), repeat=3):
        if rank(list(c)) == 3:
            out.append(c)
    return out


def _dual_action(cols):
    inv = []
    for j in range(3):
        for x in range(8):
            y = 0
            for i in range(3):
                if x >> i & 1:
                    y ^= cols[i]
            if y == 1 << j:
                inv.append(x)
    return [sum(((bin(inv[i] & h).count("1") & 1) << i) for i in range(3)) for h in range(8)]


DUALS = [_dual_action(c) for c in _gl3_cols()]


def single_relations(typ):
    """Orbit representatives (h, E) of single relations: h = (h_1..h_nu),
    E = basis of a complement of H = span(h) inside E + H (constant covectors)."""
    nu = TYPES[typ][0]
    reps = []
    seen = set()
    for hs in _product(range(8), repeat=nu):
        Hsp = span3(hs)
        for Esp in all_subspaces3():
            if not (Esp & Hsp) <= {0}:
                continue
            key = min((tuple(D[h] for h in hs), tuple(sorted(D[e] for e in (sumset(Esp, Hsp))))) for D in DUALS)
            if key in seen:
                continue
            seen.add(key)
            reps.append((hs, sorted(b for b in basis(list(Esp)))))
    return reps


def span3(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return frozenset(s)


def sumset(a, b):
    return frozenset(x ^ y for x in a for y in b)


def all_subspaces3():
    out = set()
    for vs in _product(range(8), repeat=3):
        out.add(span3(vs))
    return sorted(out, key=lambda s: (len(s), sorted(s)))


def closure(typ, hs, E):
    nu = TYPES[typ][0]
    r = len(E)
    M = build(typ, r)
    d = M.d
    rho = 0
    for i, h in enumerate(hs):
        rho |= h << (3 * i)
    for j, e in enumerate(E):
        rho |= e << (3 * (nu + j))
    if not rho:
        return None
    W = nullspace([rho], d)
    Wf, seq = M.input_fixpoint(W)
    cl = nullspace(Wf, d)  # annihilator of the fixpoint
    Umask = (1 << (3 * nu)) - 1
    indep = rank([c & Umask for c in cl]) == len(cl)
    return len(cl), indep, seq


# --- pair closures -----------------------------------------------------------
# A plane R' of relations, written by columns: the U_i-column g_i in F_2^{3 nu}
# ... more precisely column of a block = (rel1|block, rel2|block) in F_2^6.
# Constant columns span S; modulo the U-columns (shifts U_i -> U_i + C_j)
# only Sbar = (S + <g_i>)/<g_i> matters.  Symmetry: GL_2 (basis of R') x GL_3.

def _gl2():
    return [((a, b), (c, d)) for a, b, c, d in _product((0, 1), repeat=4) if (a * d + b * c) % 2 == 1]


def _col_tables():
    tabs = []
    for D in DUALS:
        for (m11, m12), (m21, m22) in _gl2():
            t = []
            for v in range(64):
                c1, c2 = D[v & 7], D[v >> 3]
                n1 = (c1 if m11 else 0) ^ (c2 if m12 else 0)
                n2 = (c1 if m21 else 0) ^ (c2 if m22 else 0)
                t.append(n1 | (n2 << 3))
            tabs.append(t)
    return tabs


COLTABS = _col_tables()


def _subspaces_in(cols_free, maxr):
    from gf2 import subspaces
    out = []
    for Ssub in subspaces(len(cols_free), maxr):
        vecs = []
        for v in Ssub:
            x = 0
            for i, k in enumerate(cols_free):
                if v >> i & 1:
                    x |= 1 << k
            vecs.append(x)
        out.append(vecs)
    return out


def pair_orbits(typ, maxr):
    nu = TYPES[typ][0]
    reps = []
    done = set()
    for gs in _product(range(64), repeat=nu):
        if gs in done:
            continue
        done |= {tuple(t[g] for g in gs) for t in COLTABS}
        stab = [t for t in COLTABS if tuple(t[g] for g in gs) == gs]
        base = basis([g for g in gs if g])
        from gf2 import echelon as _ech
        lead = set(_ech(base).keys())
        free = [k for k in range(6) if k not in lead]
        seen = set()
        for vecs in _subspaces_in(free, maxr):
            U = span6(vecs + base)
            key = min(tuple(sorted(t[u] for u in U)) for t in stab)
            if key in seen:
                continue
            seen.add(key)
            reps.append((gs, sorted(vecs)))
    return reps


def span6(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return frozenset(s)


def pair_closure(typ, gs, Sb):
    nu = TYPES[typ][0]
    r = len(Sb)
    M = build(typ, r)
    d = M.d
    rel = [0, 0]
    cols = list(gs) + list(Sb)
    for i in range(2):
        for b, c in enumerate(cols):
            rel[i] |= ((c >> (3 * i)) & 7) << (3 * b)
    if rank(rel) < 2:
        return None
    W = nullspace(rel, d)
    Wf, seq = M.input_fixpoint(W)
    cl = nullspace(Wf, d)
    Umask = (1 << (3 * nu)) - 1
    indep = rank([c & Umask for c in cl]) == len(cl)
    return len(cl), indep, seq


# --- full search over R for the t = 1 types quad and mixed ---------------------
# Single-relation table (single_relations/closure): for these two types a
# relation rho with h(rho) of rank one is allowed only if its constant
# covectors lie in H(rho); with h(rho) of rank two only if they do not.

def ru_orbits():
    """4-dim subspaces of A* (x) U = F_2^6 (h1 bits 0..2, h2 bits 3..5) up to GL_3."""
    from gf2 import subspaces
    seen = set()
    reps = []
    for sub in subspaces(6, 4):
        if len(sub) != 4:
            continue
        S = span6(sub)
        key = min(tuple(sorted(D[v & 7] | (D[v >> 3] << 3) for v in S)) for D in DUALS)
        if key in seen:
            continue
        seen.add(key)
        reps.append(list(sub))
    return reps


def hrank(v):
    return rank([v & 7, v >> 3])


def search_t1(typ, nconst=4, rank2_filter=True):
    """Exhaustive search; returns statistics and the survivors (with prices)."""
    from gf2 import subspaces, echelon as ech, reduce_vec as red
    stats = {}
    surv = []
    M = build(typ, nconst)
    d = M.d
    for RU in ru_orbits():
        hs = [(v & 7, v >> 3) for v in RU]
        if not kH_ok(typ, hs):
            stats['kH'] = stats.get('kH', 0) + 1
            continue
        # V = Hom(R_U, A*) as 12-bit: images of basis relation k in bits 3k..3k+2
        elems = []
        for c in range(1, 16):
            v = 0
            for k in range(4):
                if c >> k & 1:
                    v ^= RU[k]
            elems.append((c, v))
        def ev(f, c):
            r = 0
            for k in range(4):
                if c >> k & 1:
                    r ^= (f >> (3 * k)) & 7
            return r
        # V_U: f_1(rho) = h1(rho), f_2(rho) = h2(rho)
        f1 = sum((RU[k] & 7) << (3 * k) for k in range(4))
        f2 = sum((RU[k] >> 3) << (3 * k) for k in range(4))
        VU = [f1, f2]
        # linear constraints for rank-one rho: ev(f, rho) in H(rho)
        rows = []
        for c, v in elems:
            if hrank(v) == 1:
                hvec = (v & 7) or (v >> 3)
                # covectors y with <y, ev(f,c)> = 0 for y in Ann(H): 2 functionals
                for y in range(1, 8):
                    if bin(y & hvec).count("1") & 1 == 0:
                        # functional f -> <y, ev(f, c)>
                        row = 0
                        for k in range(4):
                            if c >> k & 1:
                                row |= y << (3 * k)
                        rows.append(row)
        V1 = nullspace(rows, 12)
        # quotient V1 / V_U: choose complement of VU inside V1
        pv = ech(VU)
        comp = []
        for f in V1:
            g = red(f, pv)
            if g:
                comp.append(g)
                pv = ech(list(pv.values()) + [g])
        q = len(comp)
        stats.setdefault('dimV1/VU', []).append(q)
        for sub in subspaces(q, nconst):
            Sb = []
            for v in sub:
                f = 0
                for i in range(q):
                    if v >> i & 1:
                        f ^= comp[i]
                Sb.append(f)
            # rank-two rho must see a constant covector outside H(rho)
            ok = True
            for c, v in (elems if rank2_filter else []):
                if hrank(v) == 2:
                    H = {0, v & 7, v >> 3, (v & 7) ^ (v >> 3)}
                    if all(ev(f, c) in H for f in Sb):
                        ok = False
                        break
            if not ok:
                stats['rank2'] = stats.get('rank2', 0) + 1
                continue
            # build the four relations on the full local ambient
            rel = []
            for k in range(4):
                r = RU[k] & 63
                for j, f in enumerate(Sb):
                    r |= ((f >> (3 * k)) & 7) << (6 + 3 * j)
                rel.append(r)
            W = nullspace(rel, d)
            Wf, seq = M.input_fixpoint(W)
            if len(Wf) < len(W):
                stats['input'] = stats.get('input', 0) + 1
                continue
            pr = M.price(W)
            stats[('price', pr)] = stats.get(('price', pr), 0) + 1
            surv.append((RU, Sb, pr))
    return stats, surv
