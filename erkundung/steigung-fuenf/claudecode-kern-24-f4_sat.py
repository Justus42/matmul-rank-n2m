"""SAT encoding of the conic-frame problem over F_4 (shared module, no own call).

Problem (report section 1): find a basis c_0..c_{n-1} of V = K^n (intrinsic coordinates from
claudecode-kern-24-f4_rahmen.py) and its dual basis d_0..d_{n-1} with
    c_s in P_{x_s}   (pure column with first factor x_s),
    d_s perp Z_{y_s} (pure row with conic point y_s),
    d_s . c_t = delta_{st}.
Encoding: every F_4 entry is two Boolean variables (re, om), a = re + om*w, w^2 = w + 1.
Symmetry breaking: labels (y_s, x_s) are sorted; inside one label block the c_s form the reduced
row echelon basis of their span (leading entry 1, zeros of the block at the other leads).
Optional cardinality constraints on |{s : y_s = y}| and |{s : x_s = x}|.
The solver is CaDiCaL 1.9.5 via the package python-sat (MIT licence), used as an external
dependency; nothing of it is copied into the repository.
"""

import importlib.util
from pathlib import Path

import numpy as np
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

_spec = importlib.util.spec_from_file_location("gf4", Path(__file__).resolve().parent / "claudecode-kern-24-f4_gf4.py")
G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(G)


class Enc:
    def __init__(self):
        self.pool = IDPool()
        self.cl = []

    def var(self, name):
        return self.pool.id(name)

    def new(self):
        return self.pool.id(("aux", len(self.pool.obj2id)))

    def add(self, c):
        self.cl.append(list(c))

    def xor_eq(self, lits, rhs, guard=None):
        """XOR of lits == rhs (0/1); if guard is given, only when guard is true."""
        g = [] if guard is None else [-guard]
        lits = list(lits)
        if not lits:
            if rhs:
                self.add(g)  # guard must be false
            return
        acc = lits[0]
        for l in lits[1:]:
            t = self.new()
            # t = acc xor l
            self.add([-t, acc, l])
            self.add([-t, -acc, -l])
            self.add([t, -acc, l])
            self.add([t, acc, -l])
            acc = t
        self.add(g + ([acc] if rhs else [-acc]))

    def and2(self, a, b):
        t = self.new()
        self.add([-t, a])
        self.add([-t, b])
        self.add([t, -a, -b])
        return t


def lin_bits(coef, re, om):
    """Bits (as lists of literals) of the real and w parts of coef * (re + om w), coef in F_4."""
    if coef == 0:
        return [], []
    if coef == 1:
        return [re], [om]
    if coef == 2:  # w * (re + om w) = om + (re + om) w
        return [om], [re, om]
    return [re, om], [re]  # w^2 (re + om w) = (re + om) + re w


def lin_constraint(E, row, cr, co, guard=None):
    """sum_j row[j] * c_j = 0 over F_4."""
    R, O = [], []
    for j, a in enumerate(row):
        if a:
            r, o = lin_bits(int(a), cr[j], co[j])
            R += r
            O += o
    # cancel duplicates (x xor x = 0)
    def red(l):
        out = {}
        for v in l:
            out[v] = out.get(v, 0) ^ 1
        return [v for v, k in out.items() if k]
    E.xor_eq(red(R), 0, guard)
    E.xor_eq(red(O), 0, guard)


def build(F, xs=None, ys=None, card=True, fixed=None, fmin=None):
    """Encode the frame problem of the Frame object F. Returns (Enc, info)."""
    n = F.n
    xs = [tuple(x) for x in (F.xpts if xs is None else xs) if F.P[tuple(x)].shape[0] > 0]
    ys = [tuple(y) for y in (F.ypts if ys is None else ys)]
    labels = [(y, x) for y in ys for x in xs]
    E = Enc()
    cr = [[E.var(("cr", s, j)) for j in range(n)] for s in range(n)]
    co = [[E.var(("co", s, j)) for j in range(n)] for s in range(n)]
    dr = [[E.var(("dr", s, j)) for j in range(n)] for s in range(n)]
    do = [[E.var(("do", s, j)) for j in range(n)] for s in range(n)]
    X = [{x: E.var(("X", s, x)) for x in xs} for s in range(n)]
    Y = [{y: E.var(("Y", s, y)) for y in ys} for s in range(n)]
    Lab = [{(y, x): E.var(("L", s, y, x)) for (y, x) in labels} for s in range(n)]
    for s in range(n):
        for lits in (list(X[s].values()), list(Y[s].values()), list(Lab[s].values())):
            for c in CardEnc.equals(lits=lits, bound=1, vpool=E.pool, encoding=EncType.seqcounter).clauses:
                E.add(c)
        for (y, x), l in Lab[s].items():
            E.add([-l, X[s][x]])
            E.add([-l, Y[s][y]])
            E.add([l, -X[s][x], -Y[s][y]])
    # memberships, sparse form: with a reduced row echelon basis Rb of P_x (pivots piv),
    # c in P_x  <=>  c_j = sum_i c_{piv_i} Rb[i, j] for every non-pivot j
    def rref_membership(Sp, bits_r, bits_o, guard):
        Rb, piv = G.rref(Sp)
        pset = set(piv)
        for j in range(n):
            if j in pset:
                continue
            row = np.zeros(n, dtype=np.uint8)
            row[j] = 1
            for i, pc in enumerate(piv):
                row[pc] = Rb[i, j]  # char 2: c_j + sum c_pc Rb = 0
            lin_constraint(E, row, bits_r, bits_o, guard=guard)
    for s in range(n):
        for x in xs:
            rref_membership(F.P[x], cr[s], co[s], X[s][x])
        for y in ys:
            rref_membership(F.R[y], dr[s], do[s], Y[s][y])
    # pairing capacity of a label: at most rank(R_y x P_x) frame pairs carry it
    cap = {}
    for (y, x) in labels:
        cap[(y, x)] = G.rank(G.matmul(F.R[y], F.P[x].T))
        lits = [Lab[s][(y, x)] for s in range(n)]
        if cap[(y, x)] == 0:
            for l in lits:
                E.add([-l])
        elif cap[(y, x)] < n:
            for c in CardEnc.atmost(lits=lits, bound=cap[(y, x)], vpool=E.pool, encoding=EncType.seqcounter).clauses:
                E.add(c)
    # biorthogonality d_s . c_t = delta
    for s in range(n):
        for t in range(n):
            R, O = [], []
            for j in range(n):
                a0, a1, b0, b1 = dr[s][j], do[s][j], cr[t][j], co[t][j]
                p00 = E.and2(a0, b0)
                p11 = E.and2(a1, b1)
                p01 = E.and2(a0, b1)
                p10 = E.and2(a1, b0)
                R += [p00, p11]
                O += [p01, p10, p11]
            E.xor_eq(R, int(s == t))
            E.xor_eq(O, 0)
    # symmetry breaking: sorted labels
    order = {lab: i for i, lab in enumerate(labels)}
    pre = [[E.var(("pre", s, i)) for i in range(len(labels))] for s in range(n)]
    for s in range(n):
        for i, lab in enumerate(labels):
            # pre[s][i] <-> OR_{u <= i} Lab[s][u]
            prev = pre[s][i - 1] if i else None
            l = Lab[s][lab]
            E.add([-l, pre[s][i]])
            if prev:
                E.add([-prev, pre[s][i]])
                E.add([-pre[s][i], prev, l])
            else:
                E.add([-pre[s][i], l])
    for s in range(n - 1):
        for i, lab in enumerate(labels):
            E.add([-Lab[s + 1][lab], pre[s][i]])
    # same[s][t] for s < t: equal labels
    same = {}
    for s in range(n):
        for t in range(s + 1, n):
            v = E.var(("same", s, t))
            same[(s, t)] = v
            for lab in labels:
                E.add([-Lab[s][lab], -Lab[t][lab], v])
                E.add([-v, -Lab[s][lab], Lab[t][lab]])
    # leads
    lead = [[E.var(("lead", s, j)) for j in range(n)] for s in range(n)]
    for s in range(n):
        for c in CardEnc.equals(lits=lead[s], bound=1, vpool=E.pool, encoding=EncType.seqcounter).clauses:
            E.add(c)
        for j in range(n):
            E.add([-lead[s][j], cr[s][j]])
            E.add([-lead[s][j], -co[s][j]])
            for j2 in range(j):
                E.add([-lead[s][j], -cr[s][j2]])
                E.add([-lead[s][j], -co[s][j2]])
    for (s, t), v in same.items():
        for j in range(n):
            # zeros at the other leads inside a block
            E.add([-v, -lead[s][j], -cr[t][j]])
            E.add([-v, -lead[s][j], -co[t][j]])
            E.add([-v, -lead[t][j], -cr[s][j]])
            E.add([-v, -lead[t][j], -co[s][j]])
        if t == s + 1:
            for j in range(n):
                E.add([-v, -lead[t][j]] + [lead[s][j2] for j2 in range(j)])
    if card:
        for y in ys:
            q = F.R[y].shape[0]
            lits = [Y[s][y] for s in range(n)]
            for c in CardEnc.atmost(lits=lits, bound=q, vpool=E.pool, encoding=EncType.seqcounter).clauses:
                E.add(c)
            if fmin and fmin.get(y, 0) > 0:
                for c in CardEnc.atleast(lits=lits, bound=fmin[y], vpool=E.pool, encoding=EncType.seqcounter).clauses:
                    E.add(c)
        for x in xs:
            p = F.P[x].shape[0]
            if p < n:
                lits = [X[s][x] for s in range(n)]
                for c in CardEnc.atmost(lits=lits, bound=p, vpool=E.pool, encoding=EncType.seqcounter).clauses:
                    E.add(c)
    if fixed:
        for c in fixed(E, X, Y):
            E.add(c)
    info = {"vars": E.pool.top, "clauses": len(E.cl), "labels": len(labels)}
    return E, (cr, co, dr, do, X, Y), info


def solve(E, time_limit=None, name="cadical195"):
    import threading
    s = Solver(name=name, bootstrap_with=E.cl)
    timer = None
    if time_limit:
        timer = threading.Timer(time_limit, lambda: s.interrupt())
        timer.start()
    res = s.solve_limited(expect_interrupt=True) if time_limit else s.solve()
    if timer:
        timer.cancel()
    model = s.get_model() if res else None
    try:
        stats = s.accum_stats()
    except NotImplementedError:  # Kissat does not expose statistics
        stats = {}
    s.delete()
    return res, model, stats


def decode(model, vars_, n):
    cr, co, dr, do, X, Y = vars_
    pos = set(v for v in model if v > 0)
    val = lambda r, o: (1 if r in pos else 0) | (2 if o in pos else 0)
    cols = np.array([[val(cr[s][j], co[s][j]) for j in range(n)] for s in range(n)], dtype=np.uint8)
    rows = np.array([[val(dr[s][j], do[s][j]) for j in range(n)] for s in range(n)], dtype=np.uint8)
    xs = [next(x for x, v in X[s].items() if v in pos) for s in range(n)]
    ys = [next(y for y, v in Y[s].items() if v in pos) for s in range(n)]
    return cols, rows, xs, ys
