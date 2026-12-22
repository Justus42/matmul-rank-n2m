# Außerhalb der Stufen, ungeprüft, kein Status.
"""Exact SAT model for the equality cases of pi' = 4, theta = 2 (order a=0, b=1, c=2).

Conventions (own, checked by checker.py against a direct rank computation):
a product has left columns p, q in A = F2^3 and right rows r0, r1 in X = F2^m.
Colour values: l = (p, q, p+q), rho = (r1, r0, r0+r1).  Output tensors
tau(n) = n in blocks p(x)r0 and q(x)r1.

Data of the model (all of it is the normal form at pi' = 4, theta = 2):
  colour 0 (rigid, beta_0 = n0): hull vectors e_0..e_{n0+1} of X; e_k sits at
      point P_k; e_{n0}, e_{n0+1} are the package vectors r_{10}, r_{20} at the
      package points PP_1, PP_2 (labels e1, e2), the others are pure.
  colour 1: D_1 = B_1 + <PP_i (x) r_{i1}>, B_1 with a basis of b1 simple tensors.
  colour 2: D_2 likewise with b2; all right vectors of D_2 lie in
      What_2 = I + U, U = <e_{n0+2}, ..., e_{m-1}>, I a subspace of What_0.
  nO products Omega with values (l_c, rho_c), l_c (x) rho_c in D_c, labels
      t_c summing to zero, rho_0 in What_{l_0, 0}.
Condition: E_Y + <n(Omega)> = E with n = l_1 (x) rho_0 + sum_i t_{1,i} PP_i (x) r_{i0},
split into the blocks A (x) What_0 and A (x) U (block triangular).
"""
import itertools
from pycryptosat import Solver


class Circ:
    def __init__(self, threads=1):
        self.s = Solver(threads=threads)
        self.n = 0
        self.nclauses = 0
        self.nxor = 0

    def var(self):
        self.n += 1
        return self.n

    def vec(self, k):
        return [self.var() for _ in range(k)]

    def clause(self, lits):
        out = []
        for l in lits:
            if l is True:
                return
            if l is False:
                continue
            out.append(l)
        self.s.add_clause(out)
        self.nclauses += 1

    def neg(self, a):
        if a is True:
            return False
        if a is False:
            return True
        return -a

    def AND(self, a, b):
        if a is False or b is False:
            return False
        if a is True:
            return b
        if b is True:
            return a
        c = self.var()
        self.clause([-c, a])
        self.clause([-c, b])
        self.clause([c, -a, -b])
        return c

    def xor_eq(self, terms, rhs):
        """XOR of terms (vars or bools) == rhs (bool)."""
        vs = []
        for t in terms:
            if t is True:
                rhs = not rhs
            elif t is False:
                continue
            else:
                vs.append(t)
        if not vs:
            if rhs:
                self.s.add_clause([])  # contradiction
            return
        self.s.add_xor_clause(vs, rhs)
        self.nxor += 1

    def XOR(self, terms):
        consts = False
        vs = []
        for t in terms:
            if t is True:
                consts = not consts
            elif t is False:
                continue
            else:
                vs.append(t)
        if not vs:
            return consts
        if len(vs) == 1 and not consts:
            return vs[0]
        e = self.var()
        self.xor_eq(vs + [e], consts)
        return e

    def eq(self, a, b):
        self.xor_eq([a, b], False)

    def implies_eq(self, c, a, b):
        # c -> (a == b)
        if c is False:
            return
        na, nb = self.neg(a), self.neg(b)
        nc = self.neg(c)
        self.clause([nc, na, b])
        self.clause([nc, a, nb])

    def nonzero(self, v):
        self.clause(list(v))

    def lex_le(self, x, y):
        """x <= y as bit strings, most significant first."""
        # eq_k: prefixes equal up to k
        prev = True
        for a, b in zip(x, y):
            # if prefix equal then not (a=1, b=0)
            self.clause([self.neg(prev), self.neg(a), b])
            e = self.var()
            # e <-> prev & (a == b)
            ab = self.XOR([a, b])
            if prev is not True:
                self.clause([-e, prev])
            self.clause([-e, self.neg(ab)])
            self.clause([e, self.neg(prev), ab])
            prev = e

    def full_column_rank(self, M, ncols):
        """rows of M (lists of bits) span F2^ncols: exists N (ncols x nrows), N M = I."""
        nrows = len(M)
        N = [self.vec(nrows) for _ in range(ncols)]
        for i in range(ncols):
            for j in range(ncols):
                terms = [self.AND(N[i][r], M[r][j]) for r in range(nrows)]
                self.xor_eq(terms, i == j)
        return N


PT = [1, 2, 4]  # bit order of points (as ints) for constants


def const_point(P):
    return [bool(P >> a & 1) for a in range(3)]


def build(m=13, n0=5, b1=8, b2=8, nO=16, dimI=2, fixI=True, pp=(1, 2), lex=True,
          extra=None, threads=1, Pfix=None, l0fix=None, implied=False):
    """Return (circ, handles).  pp: package points as ints 1..7 (constants)."""
    C = Circ(threads)
    h = {"m": m, "n0": n0, "b1": b1, "b2": b2, "nO": nO, "dimI": dimI, "fixI": fixI, "pp": pp}
    w0 = n0 + 2                      # dim What_0
    U = list(range(w0, m))           # coordinates of U
    assert 3 * len(U) == b1 + b2 + 2, "dimension count A(x)U"
    PP = [const_point(pp[0]), const_point(pp[1])]
    # colour 0
    if Pfix is not None:
        P = [const_point(x) for x in Pfix]
    else:
        P = [C.vec(3) for _ in range(n0)]
        for v in P:
            C.nonzero(v)
    if lex and Pfix is None:
        for k in range(n0 - 1):
            C.lex_le(P[k][::-1], P[k + 1][::-1])
    Pall = P + PP
    h["P"] = P
    # subspace I of What_0
    if fixI:
        assert dimI == 2
        Ibasis = None
    else:
        Ibasis = [C.vec(w0) for _ in range(dimI)]
    h["I"] = Ibasis

    def in_W2(v):
        """constrain the first w0 coordinates of v to lie in I."""
        if fixI:
            for k in range(n0):
                C.eq(v[k], False)
        else:
            a = C.vec(dimI)
            for k in range(w0):
                C.eq(v[k], C.XOR([C.AND(a[j], Ibasis[j][k]) for j in range(dimI)]))

    # colours 1, 2
    D = {}
    for c, bc in ((1, b1), (2, b2)):
        R = [C.vec(3) for _ in range(bc)] + PP
        for v in R[:bc]:
            C.nonzero(v)
        V = [C.vec(m) for _ in range(bc + 2)]
        if c == 2:
            for v in V:
                in_W2(v)
        if lex:
            for j in range(bc - 1):
                C.lex_le(R[j][::-1] + V[j][::-1], R[j + 1][::-1] + V[j + 1][::-1])
        D[c] = (R, V)
    h["D"] = D

    def member(c, l, rho):
        R, V = D[c]
        g = C.vec(len(R))
        GR = [[C.AND(g[j], R[j][a]) for a in range(3)] for j in range(len(R))]
        for a in range(3):
            for x in range(m):
                terms = [C.AND(l[a], rho[x])] + [C.AND(GR[j][a], V[j][x]) for j in range(len(R))]
                C.xor_eq(terms, False)
        return g

    Om = []
    for o in range(nO):
        l0 = const_point(l0fix[o]) if l0fix is not None else C.vec(3)
        l1 = C.vec(3)
        l2 = [C.XOR([l0[a], l1[a]]) for a in range(3)]
        for v in (l0, l1, l2):
            C.nonzero(v)
        if l0fix is not None:
            cc = [C.var() if (Pfix + list(pp))[k] == l0fix[o] else False for k in range(w0)]
        else:
            cc = C.vec(w0)
        for k in range(w0):
            for a in range(3):
                C.implies_eq(cc[k], Pall[k][a], l0[a])
        rho0 = cc + [False] * (m - w0)
        rho1 = C.vec(m)
        rho2 = [C.XOR([rho0[x], rho1[x]]) for x in range(m)]
        g1 = member(1, l1, rho1)
        g2 = member(2, l2, rho2)
        t0 = [cc[n0], cc[n0 + 1]]
        t1 = [g1[b1], g1[b1 + 1]]
        t2 = [g2[b2], g2[b2 + 1]]
        for i in range(2):
            C.xor_eq([t0[i], t1[i], t2[i]], False)
        Om.append({"l0": l0, "l1": l1, "c": cc, "rho1": rho1, "rho2": rho2, "t0": t0, "t1": t1, "t2": t2})
    if lex and nO > 1:
        for o in range(nO - 1):
            a, b = Om[o], Om[o + 1]
            if l0fix is not None and l0fix[o] != l0fix[o + 1]:
                continue
            C.lex_le(a["l0"][::-1] + a["l1"][::-1] + a["c"][::-1],
                     b["l0"][::-1] + b["l1"][::-1] + b["c"][::-1])
    h["Om"] = Om

    # block A (x) What_0 : coordinates (a, k), k < w0
    Ma = []
    for k in range(n0):
        row = [False] * (3 * w0)
        for a in range(3):
            row[a * w0 + k] = P[k][a]
        Ma.append(row)
    for om in Om:
        row = []
        for a in range(3):
            for k in range(w0):
                terms = [C.AND(om["l1"][a], om["c"][k])]
                for i in range(2):
                    if k == n0 + i:
                        terms.append(C.AND(om["t1"][i], PP[i][a]))
                row.append(C.XOR(terms))
        Ma.append(row)
    C.full_column_rank(Ma, 3 * w0)
    # block A (x) U
    Mb = []
    for c, bc in ((1, b1), (2, b2)):
        R, V = D[c]
        for j in range(bc):
            Mb.append([C.AND(R[j][a], V[j][x]) for a in range(3) for x in U])
    for i in range(2):
        s = [C.XOR([D[1][1][b1 + i][x], D[2][1][b2 + i][x]]) for x in U]
        Mb.append([C.AND(PP[i][a], s[xi]) for a in range(3) for xi in range(len(U))])
    C.full_column_rank(Mb, 3 * len(U))
    if implied:
        # (C1) Satz U equality: A (x) Z = G_1 (+) G_0, Z = coordinates 0..n0-1
        R, V = D[1]
        M1 = [[C.AND(R[j][a], V[j][x]) for a in range(3) for x in range(n0)] for j in range(b1 + 2)]
        for k in range(n0):
            row = [False] * (3 * n0)
            for a in range(3):
                row[a * n0 + k] = P[k][a]
            M1.append(row)
        C.full_column_rank(M1, 3 * n0)
        # (C3) colour 2 straff: B_2 and l0 (x) (rho2 + sum t0_i r_i2) span A (x) What_2
        R2, V2 = D[2]
        W2 = list(range(n0, m))
        M3 = [[C.AND(R2[j][a], V2[j][x]) for a in range(3) for x in W2] for j in range(b2)]
        for om in Om:
            y = [C.XOR([om["rho2"][x]] + [C.AND(om["t0"][i], V2[b2 + i][x]) for i in range(2)]) for x in W2]
            M3.append([C.AND(om["l0"][a], y[xi]) for a in range(3) for xi in range(len(W2))])
        C.full_column_rank(M3, 3 * len(W2))
    if extra:
        extra(C, h)
    return C, h


def bits(sol, v):
    out = []
    for b in v:
        if b is True or b is False:
            out.append(int(b))
        else:
            out.append(int(bool(sol[b])))
    return out


def toint(bs):
    return sum(b << i for i, b in enumerate(bs))


def extract(sol, h):
    m, n0, b1, b2 = h["m"], h["n0"], h["b1"], h["b2"]
    w0 = n0 + 2
    pp = h["pp"]
    out = {"m": m, "n0": n0, "b1": b1, "b2": b2, "pp": list(pp)}
    out["P"] = [toint(bits(sol, v)) for v in h["P"]] + list(pp)
    for c in (1, 2):
        R, V = h["D"][c]
        out["D%d" % c] = [[toint(bits(sol, R[j])), toint(bits(sol, V[j]))] for j in range(len(R))]
    oms = []
    for om in h["Om"]:
        l0 = toint(bits(sol, om["l0"]))
        l1 = toint(bits(sol, om["l1"]))
        rho0 = toint(bits(sol, om["c"]))
        rho1 = toint(bits(sol, om["rho1"]))
        oms.append([l0, l1, rho0, rho1])
    out["Omega"] = oms
    return out
