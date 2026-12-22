"""Basis-free structure of a binary product span R = Pi^{-1}(V) for <3,2,m>.

Everything is computed from the path space V alone: the 63 right spaces, the
pure spaces W_{P,c}, the colour hull D_c with its point spaces, the span of the
Y products, the outputs E_Y they compute, and the quantities of the report
(classes, colour span theorem, colour quotient inequality, left substitution,
alternation condition).
"""
from itertools import permutations

from lin import (POINTS, Space, apply_right, contract_left, dot3, full, kernel,
                 on_line, path, product, rank, tau, tensor)

LEFTS = [(a, b) for a in range(8) for b in range(8) if (a, b) != (0, 0)]


def is_omega(cols):
    return bool(cols[0] and cols[1] and cols[0] != cols[1])


class Struktur:
    def __init__(self, m, vgens, packets=()):
        """packets: list of (P_i, (r_i0, r_i1, r_i2)) if V was built with packets."""
        self.m, self.w = m, 3 * m
        self.V = Space(vgens)
        self.packets = list(packets)
        m_, w = m, self.w
        mask = (1 << w) - 1
        # right spaces of all left matrices
        self.right = {}
        for cols in LEFTS:
            gens, labs = [], []
            for i in range(2):
                for k in range(m_):
                    rows = [0, 0]
                    rows[i] = 1 << k
                    gens.append(self.V.red(full(path(cols, rows, m_), m_)))
                    labs.append((i, k))
            sols = []
            for comb in kernel(gens):
                rows = [0, 0]
                for j, (i, k) in enumerate(labs):
                    if comb >> j & 1:
                        rows[i] |= 1 << k
                sols.append(tuple(rows))
            if sols:
                self.right[cols] = sols
        # pure spaces and hull
        self.D = [Space((v >> (c * w)) & mask for v in self.V.basis()) for c in range(3)]
        self.W = {P: [None] * 3 for P in POINTS}
        self.Wh = {P: [None] * 3 for P in POINTS}
        for P in POINTS:
            for c in range(3):
                g1 = [self.V.red(tensor(P, 1 << k, m_) << (c * w)) for k in range(m_)]
                self.W[P][c] = Space(sum(1 << k for k in range(m_) if cb >> k & 1)
                                     for cb in kernel(g1))
                g2 = [self.D[c].red(tensor(P, 1 << k, m_)) for k in range(m_)]
                self.Wh[P][c] = Space(sum(1 << k for k in range(m_) if cb >> k & 1)
                                      for cb in kernel(g2))
        self.B = [Space(tensor(P, r, m_) for P in POINTS for r in self.W[P][c].basis())
                  for c in range(3)]
        self.beta = [b.dim for b in self.B]
        self.BE = Space(v for c in range(3) for v in self.B[c].basis())
        self.Wc = [Space(r for P in POINTS for r in self.W[P][c].basis()) for c in range(3)]
        self.Whc = [Space((d >> (i * m_)) & ((1 << m_) - 1)
                          for d in self.D[c].basis() for i in range(3)) for c in range(3)]
        self.theta = sum(d.dim for d in self.D) - self.V.dim
        # products
        self.Yprod = Space(product(cols, rows, m_) for cols, sols in self.right.items()
                           if not is_omega(cols) for rows in sols)
        self.omegas = [(cols, rows) for cols, sols in self.right.items()
                       if is_omega(cols) for rows in sols]
        self.Rrank = rank([product(cols, rows, m_) for cols, sols in self.right.items()
                           for rows in sols])
        # outputs computed by Y products alone
        g = [self.Yprod.red(tau(1 << k, m_)) for k in range(w)]
        self.EY = Space(sum(1 << k for k in range(w) if cb >> k & 1) for cb in kernel(g))

    # ------------------------------------------------------------ labels
    def label(self, c, d):
        """Label of d in D_c relative to the packets, as a tuple of bits."""
        n = len(self.packets)
        for t in range(1 << n):
            v = d
            for i, (P, r) in enumerate(self.packets):
                if t >> i & 1:
                    v ^= tensor(P, r[c], self.m)
            if self.B[c].has(v):
                return tuple(t >> i & 1 for i in range(n))
        raise ValueError("not in the hull")

    @staticmethod
    def values(cols, rows):
        p, q = cols
        y, x = rows
        return [(p, x), (q, y), (p ^ q, x ^ y)]

    # ------------------------------------------------------------ classes
    def class_rep(self, cols, rows, c=0):
        """Representative n in A (x) What_c of the class of an Omega product."""
        m = self.m
        val = self.values(cols, rows)
        lab = [self.label(k, tensor(l, r, m)) for k, (l, r) in enumerate(val)]
        d = (c + 1) % 3                       # the other colour used for the left point
        n = tensor(val[d][0], val[c][1], m)
        for i, (P, r) in enumerate(self.packets):
            if lab[d][i]:
                n ^= tensor(P, r[c], m)
        return n, lab

    def check_classes(self):
        """Every Omega product is tau(n) modulo the Y products, for all three colours."""
        bad, active = 0, 0
        reps = []
        for cols, rows in self.omegas:
            pr = product(cols, rows, self.m)
            for c in range(3):
                n, lab = self.class_rep(cols, rows, c)
                if not self.Yprod.has(pr ^ tau(n, self.m)):
                    bad += 1
                if c == 0:
                    reps.append(n)
                    if any(any(l) for l in lab):
                        active += 1
        span = Space(self.EY.basis() + reps)
        return bad, active, span.dim == self.w

    # ------------------------------------------------------------ colour span
    def colour_span(self):
        """dim(A (x) What_c + E_Y) for the three colours and the excess e_c."""
        out = []
        nq = self.w - self.EY.dim
        for c in range(3):
            aw = [tensor(P, r, self.m) for P in (1, 2, 4) for r in self.Whc[c].basis()]
            tot = Space(self.EY.basis() + aw).dim
            out.append((tot == self.w, 3 * self.Whc[c].dim - self.beta[c] - nq))
        return out

    # ------------------------------------------------------------ inequality
    def quotient_inequality(self):
        """3 z_c - dim G_b <= ubar_a + Delta_a for all ordered colour triples."""
        m = self.m
        res = []
        for a, b, c in permutations(range(3)):
            red = self.Whc[c].red
            z = m - self.Whc[c].dim
            Gb = Space(apply_right(d, red, m) for d in self.D[b].basis())
            Ga = Space(apply_right(d, red, m) for d in self.D[a].basis())
            both = Space(Ga.basis() + Gb.basis()).dim
            ubar = Space(red(v) for v in self.Whc[a].basis()).dim
            delta = 0
            for P in POINTS:
                wh = self.Wh[P][a]
                gens = [tensor(P, v, m) for v in wh.basis()]
                for cols, rows in self.omegas:
                    val = self.values(cols, rows)
                    if val[a][0] == P:
                        gens.append(tensor(val[(a + 1) % 3][0], val[a][1], m))
                delta += 3 * wh.dim - rank(gens)
            lhs = 3 * z - Gb.dim
            res.append(((a, b, c), z, Gb.dim, both == 3 * z, ubar, delta, lhs <= ubar + delta,
                        ubar + delta - lhs))
        return res

    def quotient_inequality_omega(self):
        """Variant with K_c = span of the colour-c values of all Omega products.

        3 (m - k_c) - dim(G_b + G_c) <= ubar_a + Delta_a, all images taken in X / K_c.
        """
        m = self.m
        res = []
        for a, b, c in permutations(range(3)):
            K = Space(self.values(cols, rows)[c][1] for cols, rows in self.omegas)
            red = K.red
            z = m - K.dim
            G = {k: [apply_right(d, red, m) for d in self.D[k].basis()] for k in range(3)}
            all3 = Space(G[0] + G[1] + G[2]).dim
            gbc = Space(G[b] + G[c]).dim
            ubar = Space(red(v) for v in self.Whc[a].basis()).dim
            delta = self.point_direct()[a][1]
            res.append(((a, b, c), all3 == 3 * z, 3 * z - gbc <= ubar + delta))
        return res

    def point_direct(self):
        """For each colour: is What_c the direct sum of its point spaces, Delta_c, and e_c."""
        m, nq = self.m, self.w - self.EY.dim
        out = []
        for a in range(3):
            direct = sum(self.Wh[P][a].dim for P in POINTS) == self.Whc[a].dim
            delta = 0
            for P in POINTS:
                wh = self.Wh[P][a]
                gens = [tensor(P, v, m) for v in wh.basis()]
                for cols, rows in self.omegas:
                    val = self.values(cols, rows)
                    if val[a][0] == P:
                        gens.append(tensor(val[(a + 1) % 3][0], val[a][1], m))
                delta += 3 * wh.dim - rank(gens)
            out.append((direct, delta, 3 * self.Whc[a].dim - self.beta[a] - nq))
        return out

    # ------------------------------------------------------------ left substitution
    def left_substitution(self):
        """max dim V_P, max dim V_L and the bounds from <2,2,m> and <1,2,m>."""
        m, w = self.m, self.w
        mask = (1 << w) - 1
        r = self.w + self.V.dim
        vp, vl = [], []
        for P in POINTS:
            fs = [f for f in range(1, 8) if not dot3(f, P)][:2]
            img = []
            for v in self.V.basis():
                x = 0
                for c in range(3):
                    for k, f in enumerate(fs):
                        x |= contract_left((v >> (c * w)) & mask, f, m) << ((2 * c + k) * m)
                img.append(x)
            vp.append(self.V.dim - rank(img))
        for f in range(1, 8):
            img = []
            for v in self.V.basis():
                x = 0
                for c in range(3):
                    x |= contract_left((v >> (c * w)) & mask, f, m) << (c * m)
                img.append(x)
            vl.append(self.V.dim - rank(img))
        return vp, r - m - (7 * m + 1) // 2, vl, r - 4 * m

    # ------------------------------------------------------------ alternation
    def alternation(self):
        """Binary maps phi: X -> A with phi(What_{P,c}) in <P>; dead points of each."""
        m = self.m
        rows = []
        for P in POINTS:
            fs = [f for f in range(1, 8) if not dot3(f, P)][:2]
            for c in range(3):
                for r in self.Wh[P][c].basis():
                    for f in fs:
                        # unknown phi as 3m bits: bit (i*m + k) = i-th coordinate of phi(e_k)
                        rows.append(sum((r if f >> i & 1 else 0) << (i * m) for i in range(3)))
        # solutions: vectors orthogonal to all rows
        sols = orthogonal(rows, 3 * m)
        # S_P: right vectors s with P (x) s in E_Y
        SP = {}
        for P in POINTS:
            g = [self.EY.red(tensor(P, 1 << k, m)) for k in range(m)]
            SP[P] = [sum(1 << k for k in range(m) if cb >> k & 1) for cb in kernel(g)]
        worst, cond = 0, True
        for t in range(1, 1 << len(sols)):
            phi = 0
            for j, s in enumerate(sols):
                if t >> j & 1:
                    phi ^= s
            dead = []
            for P in POINTS:
                if all(evaluate(phi, s, m) == 0 for s in SP[P]):
                    dead.append(P)
            worst = max(worst, len(dead))
        return len(sols), worst


def evaluate(phi, x, m):
    mask = (1 << m) - 1
    return sum((bin((phi >> (i * m)) & mask & x).count("1") & 1) << i for i in range(3))


def orthogonal(rows, n):
    """Basis of {v in F2^n : <v, row> = 0 for all rows}."""
    sp = Space(rows)
    piv = sorted(sp.b)                      # pivot positions (1-based)
    free = [k for k in range(1, n + 1) if k not in sp.b]
    out = []
    for fpos in free:
        v = 1 << (fpos - 1)
        for h in piv:
            if sp.b[h] >> (fpos - 1) & 1:
                v |= 1 << (h - 1)
        out.append(v)
    return out
