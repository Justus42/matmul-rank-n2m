"""Lifted coupling model for H2 (b), beta = (6, 9, 9), bounds (u_c) = (8, 8, 8).  Needs python-sat.

Coordinates (see the report, section 2).  A = F_2^3, points R = 1..7 (bit masks).
M = F_2^4, alpha = 1..15.  K = ker E = F_2^2 with basis k1 = 1, k2 = 2.
X = K (+) A (x) M; a pure vector at point R lies in K (+) R (x) M, written (kappa, alpha).
P = 1, Q = 2, P + Q = 3 (package point, point of Z_Q = Z_R).

Unknowns
  m[c][R][alpha]  : M_{R,c}, the alpha-values of colour c at R (subspace of M);
  h[R][alpha]     : R in {P, Q}: the pure part M'_{R,0} (a hyperplane of M_{R,0});
                    for R not in {P, Q} the pure part of colour 0 is M_{R,0};
  L[c][R][alpha]  : two bits, a linear map lambda_{R,c}: M_{R,c} -> K
                    (colour 0: the extension of the pure lift to all of M_{R,0},
                    i.e. the K-part of r_0 at P and of z_0 at Q is included);
                    W_{R,c} = {(lambda(alpha) + T_{R,c}, alpha)} with
                    T_{3,1} = <k1>, T_{3,2} = <k2>, all other T = 0.
Conditions
  (B)  sum_R dim M_{R,c} <= bound[c];
  (D)  Lemma S, j = 1: the pure sets W_{R,c} minus 0 are pairwise disjoint;
  (Z)  an Omega (p, q, alpha) is realizable iff alpha in M_{p,0} cap M_{q,1} cap M_{p+q,2},
       and with sigma = lambda_{p,0}(alpha) + lambda_{q,1}(alpha) + lambda_{p+q,2}(alpha)
       (bit 0 = k1-coordinate, bit 1 = k2-coordinate):
         colour 1 at q:   q in {P, Q}: s1 = sigma_0;  q = P+Q: s1 = 0, sigma_0 free;
                          otherwise s1 = 0 and sigma_0 = 0;
         colour 2 at p+q: the same with sigma_1 and s2;
         colour 0 at p:   a = [p = P, alpha not in M'_{P,0}], b = [p = Q, alpha not in M'_{Q,0}];
         parity          a + b + s1 + s2 = 0   (the defect class must lie in V/B);
  (N)  the normals n(p, q) (x) alpha of the realizable Omegas span A^* (x) M.
Options
  --frei-k      : M-level only: drop lambda (sigma unconstrained); keep from (Z) only what
                  does not involve K: alpha outside M'_{P,0} needs q in {Q, P+Q}, alpha
                  outside M'_{Q,0} needs q in {P, P+Q}.  (D) is kept unless --ohne-d.
  --omega=N     : (O) sum over left matrices (p, q) of dim Z_{p,q} >= N, where Z_{p,q}
                  is the space of realizable alpha (counted by leading bits).
  --ohne-n      : drop (N).
  --anzahl=N    : enumerate up to N models with pairwise different (M, H) (encoding test).
  --norm        : sound symmetry breaking lambda_{R,0} = 0 for R = 1, 2, 4 (see Model.norm).
  --norm-gl     : sound symmetry breaking under GL(M): normal form of (M_{P,0}, M_{Q,0}).
  --gl-fall=d,e,i : with --norm-gl, only the case dim M_{P,0} = d, dim M_{Q,0} = e, dim of the
                  intersection = i (a cube; the cases together cover --norm-gl).
  --ohne-d      : drop (D).
  --lemma-s     : add the Lemma-S clauses of kappa section 5.2 on E-preimages.
  --falsch=paritaet : counter-check: wrong parity (a + b + s1 + s2 = 1) in (Z).
Usage:  python3 hebung.py b0 b1 b2 [options] [--solver NAME]
A satisfiable instance prints 'MODELL {json}'.
"""
import sys
import json
from itertools import combinations

from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

P, Q, PQ = 1, 2, 3


def dot3(a, b):
    return bin(a & b).count("1") & 1


def cross(p, q):
    for n in range(1, 8):
        if not dot3(n, p) and not dot3(n, q):
            return n
    raise ValueError


def rank(vectors):
    basis = []
    for v in vectors:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return len(basis)


def indep_sets(dm, k):
    return [S for S in combinations(range(1, 1 << dm), k) if rank(list(S)) == k]


def T_of(R, c):
    if R == PQ and c == 1:
        return 1
    if R == PQ and c == 2:
        return 2
    return 0


class Model:
    def __init__(self, bounds, frei_k=False, ohne_d=False, falsch=None, omega=None, ohne_n=False):
        self.omega = omega
        self.ohne_n = ohne_n
        self.pool = IDPool()
        self.cnf = CNF()
        self.bounds = bounds
        self.frei_k = frei_k
        self.ohne_d = ohne_d
        self.falsch = falsch
        self.build()

    def m(self, c, R, a):
        return self.pool.id(("m", c, R, a))

    def h(self, R, a):
        return self.pool.id(("h", R, a))

    def L(self, c, R, a, j):
        return self.pool.id(("L", c, R, a, j))

    def pure(self, c, R, a):
        """literal: alpha in the pure part of colour c at R"""
        if c == 0 and R in (P, Q):
            return self.h(R, a)
        return self.m(c, R, a)

    def xor_clauses(self, lits, rhs, guard):
        """clauses for: (AND guard) -> XOR(lits) = rhs; lits are positive ints or negated."""
        out = []
        n = len(lits)
        for mask in range(1 << n):
            # forbid assignment where lit_i = bit_i and XOR != rhs
            par = bin(mask).count("1") & 1
            if par == rhs:
                continue
            cl = [-g for g in guard]
            for i, l in enumerate(lits):
                cl.append(-l if mask >> i & 1 else l)
            out.append(cl)
        return out

    def build(self):
        cnf, pool = self.cnf, self.pool
        sets = {k: indep_sets(4, k) for k in range(1, 5)}
        for c in range(3):
            gl = []
            for R in range(1, 8):
                for a in range(1, 16):
                    for b in range(a + 1, 16):
                        cnf.append([-self.m(c, R, a), -self.m(c, R, b), self.m(c, R, a ^ b)])
                for k in range(1, 5):
                    g = pool.id(("g", c, R, k))
                    gl.append(g)
                    for S in sets[k]:
                        cnf.append([-self.m(c, R, a) for a in S] + [g])
            enc = CardEnc.atmost(lits=gl, bound=self.bounds[c], vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
        # hyperplanes M'_{P,0}, M'_{Q,0}
        for R in (P, Q):
            ds = []
            for a in range(1, 16):
                cnf.append([-self.h(R, a), self.m(0, R, a)])
                for b in range(a + 1, 16):
                    cnf.append([-self.h(R, a), -self.h(R, b), self.h(R, a ^ b)])
                    cnf.append([-self.m(0, R, a), -self.m(0, R, b), self.h(R, a), self.h(R, b), self.h(R, a ^ b)])
                d = pool.id(("d", R, a))
                ds.append(d)
                cnf.append([-d, self.m(0, R, a)])
                cnf.append([-d, -self.h(R, a)])
            cnf.append(ds)
        # linearity of lambda on M_{R,c}
        for c in range(3):
            for R in range(1, 8):
                for a in range(1, 16):
                    for b in range(a + 1, 16):
                        for j in range(2):
                            cnf.extend(self.xor_clauses(
                                [self.L(c, R, a, j), self.L(c, R, b, j), self.L(c, R, a ^ b, j)], 0,
                                [self.m(c, R, a), self.m(c, R, b)]))
        # (D) disjointness of pure sets at the same point (other points differ in A (x) M)
        if not self.ohne_d:
            for R in range(1, 8):
                for a in range(1, 16):
                    for c1 in range(3):
                        for c2 in range(c1 + 1, 3):
                            g = [self.pure(c1, R, a), self.pure(c2, R, a)]
                            T = T_of(R, c1) | T_of(R, c2)
                            if T == 3:
                                cnf.append([-x for x in g])
                                continue
                            # (lambda_c1 + lambda_c2)(a) must avoid T (a subgroup of K of order 1 or 2)
                            x0 = [self.L(c1, R, a, 0), self.L(c2, R, a, 0)]
                            x1 = [self.L(c1, R, a, 1), self.L(c2, R, a, 1)]
                            if T == 0:
                                # not (x0 xor = 0 and x1 xor = 0)
                                for v0 in (0, 1):
                                    for v1 in (0, 1):
                                        cnf.append([-x for x in g]
                                                   + [-x0[0] if v0 else x0[0], -x0[1] if v0 else x0[1],
                                                      -x1[0] if v1 else x1[0], -x1[1] if v1 else x1[1]])
                            elif T == 1:
                                cnf.extend(self.xor_clauses(x1, 1, g))
                            elif T == 2:
                                cnf.extend(self.xor_clauses(x0, 1, g))
        # (Z) realizable Omegas
        self.adm = []
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                r = p ^ q
                n = cross(p, q)
                for a in range(1, 16):
                    v = pool.id(("z", p, q, a))
                    self.adm.append((v, p, q, a, n))
                    cnf.append([-v, self.m(0, p, a)])
                    cnf.append([-v, self.m(1, q, a)])
                    cnf.append([-v, self.m(2, r, a)])
                    if self.frei_k:
                        # M-level only: alpha outside the pure hyperplane at P (resp. Q) has
                        # colour-0 class a = 1 (resp. b = 1); the parity then needs s1 + s2 = 1,
                        # i.e. q in {Q, P+Q} (resp. q in {P, P+Q}).
                        if p == P and q not in (Q, PQ):
                            cnf.append([-v, self.h(P, a)])
                        if p == Q and q not in (P, PQ):
                            cnf.append([-v, self.h(Q, a)])
                        continue
                    sig = []
                    for j in range(2):
                        s = pool.id(("sig", p, q, a, j))
                        sig.append(s)
                        cnf.extend(self.xor_clauses([s, self.L(0, p, a, j), self.L(1, q, a, j), self.L(2, r, a, j)], 0, []))
                    par = []
                    if q in (P, Q):
                        par.append(sig[0])
                    elif q != PQ:
                        cnf.append([-v, -sig[0]])
                    if r in (P, Q):
                        par.append(sig[1])
                    elif r != PQ:
                        cnf.append([-v, -sig[1]])
                    rhs = 0
                    if p in (P, Q):
                        # a (or b) = not h(p, a): parity a + s1 + s2 = 0  <=>  h + s1 + s2 = 1
                        par.append(self.h(p, a))
                        rhs = 1
                    if self.falsch == "paritaet":
                        rhs ^= 1
                    if par:
                        cnf.extend(self.xor_clauses(par, rhs, [v]))
                    elif rhs == 1:
                        cnf.append([-v])
        # (O) at least `omega` independent Omega directions, counted per left matrix:
        #     sum_{(p,q)} dim Z_{p,q} >= omega, via leading bits (a set of elements with
        #     k distinct leading bits spans at least k dimensions).
        if self.omega is not None:
            pivs = []
            byleft = {}
            for v, p, q, a, n in self.adm:
                byleft.setdefault((p, q), []).append((v, a))
            for (p, q), lst in byleft.items():
                for j in range(4):
                    pv = pool.id(("piv", p, q, j))
                    pivs.append(pv)
                    cnf.append([-pv] + [v for v, a in lst if a.bit_length() - 1 == j])
            enc = CardEnc.atleast(lits=pivs, bound=self.omega, vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
        if self.ohne_n:
            return
        # (N) normal span
        for T in range(1, 1 << 12):
            img = [(T >> (3 * j)) & 7 for j in range(4)]
            cl = []
            for v, p, q, a, n in self.adm:
                Ta = 0
                for j in range(4):
                    if a >> j & 1:
                        Ta ^= img[j]
                if dot3(n, Ta):
                    cl.append(v)
            cnf.append(cl)

    def lemma_s(self):
        caps = {1: 6, 2: 12, 3: 18}
        cls = []
        for d in (1, 2, 3):
            seen = set()
            for S in combinations(range(1, 16), d):
                if rank(list(S)) != d:
                    continue
                N = set([0])
                for e in S:
                    N |= {x ^ e for x in N}
                N = tuple(sorted(N - {0}))
                if N in seen:
                    continue
                seen.add(N)
                lits = []
                for c in range(3):
                    for R in range(1, 8):
                        for k in range(1, d + 1):
                            x = self.pool.id(("cap", c, R, N, k))
                            lits.append(x)
                            for SS in combinations(N, k):
                                if rank(list(SS)) == k:
                                    cls.append([-self.m(c, R, a) for a in SS] + [x])
                enc = CardEnc.atmost(lits=lits, bound=caps[d], vpool=self.pool, encoding=EncType.seqcounter)
                cls.extend(enc.clauses)
        return cls

    def norm(self):
        """Symmetry breaking (sound): the automorphisms g = id + phi of X with phi: A (x) M -> K
        fix K and commute with E; they shift lambda_{R,c}(alpha) by phi(R (x) alpha).  Choosing
        phi on e_i (x) M as an extension of lambda_{e_i,0} makes lambda_{R,0} = 0 for R = 1, 2, 4."""
        cls = []
        for R in (1, 2, 4):
            for a in range(1, 16):
                for j in range(2):
                    cls.append([-self.m(0, R, a), -self.L(0, R, a, j)])
        return cls

    def norm_gl(self):
        """Symmetry breaking (sound): GL(M) acts on X = K (+) A (x) M (fixing K, commuting with E
        up to id (x) g) and preserves every condition of the model.  A pair of subspaces
        (U, W) of M is determined up to GL(M) by (dim U, dim W, dim U cap W); we put
        M_{P,0} = <f_0, ..., f_{d-1}> and M_{Q,0} = <f_0, ..., f_{i-1}, f_d, ..., f_{d+e-i-1}>."""
        cls = []
        sels = []
        for d in range(0, 5):
            for e in range(0, 5):
                for i in range(0, min(d, e) + 1):
                    if d + e - i > 4:
                        continue
                    sel = self.pool.id(("glsel", d, e, i))
                    sels.append(sel)
                    U = set()
                    W = set()
                    gU = [1 << t for t in range(d)]
                    gW = [1 << t for t in range(i)] + [1 << t for t in range(d, d + e - i)]
                    for gens, S in ((gU, U), (gW, W)):
                        span = {0}
                        for g in gens:
                            span |= {x ^ g for x in span}
                        S |= span - {0}
                    for a in range(1, 16):
                        cls.append([-sel, self.m(0, P, a) if a in U else -self.m(0, P, a)])
                        cls.append([-sel, self.m(0, Q, a) if a in W else -self.m(0, Q, a)])
        cls.append(sels)
        return cls

    def solve(self, solver="cadical153", extra=()):
        out = self.solve_many(solver, extra, 1)
        return out[0] if out else None

    def solve_many(self, solver="cadical153", extra=(), count=1):
        """up to `count` models with pairwise different (M, H); each new model is
        forced to differ from the previous ones in at least one membership bit."""
        out = []
        with Solver(name=solver, bootstrap_with=self.cnf.clauses) as s:
            for cl in extra:
                s.add_clause(cl)
            while len(out) < count and s.solve():
                mod = set(x for x in s.get_model() if x > 0)
                out.append(self.decode(mod))
                bits = [self.m(c, R, a) for c in range(3) for R in range(1, 8) for a in range(1, 16)] \
                    + [self.h(R, a) for R in (P, Q) for a in range(1, 16)]
                s.add_clause([-b if b in mod else b for b in bits])
        return out

    def decode(self, mod):
        res = {"bounds": self.bounds, "M": [], "H": {}, "L": []}
        for c in range(3):
            res["M"].append([[a for a in range(1, 16) if self.m(c, R, a) in mod] for R in range(1, 8)])
            res["L"].append([[[a, (self.L(c, R, a, 0) in mod) + 2 * (self.L(c, R, a, 1) in mod)]
                              for a in range(1, 16) if self.m(c, R, a) in mod] for R in range(1, 8)])
        for R in (P, Q):
            res["H"][str(R)] = [a for a in range(1, 16) if self.h(R, a) in mod]
        res["realisierbar"] = [[p, q, a] for v, p, q, a, n in self.adm if v in mod]
        return res


def main(argv):
    args = [x for x in argv if not x.startswith("--")]
    bounds = [int(x) for x in args[0:3]]
    solver = "cadical153"
    falsch = None
    for i, x in enumerate(argv):
        if x == "--solver":
            solver = argv[i + 1]
        if x.startswith("--falsch="):
            falsch = x.split("=")[1]
    if "--solver" in argv:
        args = [x for x in args if x != solver]
    omega = None
    for x in argv:
        if x.startswith("--omega="):
            omega = int(x.split("=")[1])
    mdl = Model(bounds, frei_k="--frei-k" in argv, ohne_d="--ohne-d" in argv, falsch=falsch, omega=omega,
                ohne_n="--ohne-n" in argv)
    extra = mdl.lemma_s() if "--lemma-s" in argv else []
    if "--norm" in argv:
        extra = list(extra) + mdl.norm()
    if "--norm-gl" in argv:
        extra = list(extra) + mdl.norm_gl()
    for x in argv:
        if x.startswith("--gl-fall="):
            d, e, i = (int(t) for t in x.split("=")[1].split(","))
            extra = list(extra) + [[mdl.pool.id(("glsel", d, e, i))]]
    count = 1
    for x in argv:
        if x.startswith("--anzahl="):
            count = int(x.split("=")[1])
    if count > 1:
        models = mdl.solve_many(solver, extra, count)
        print("hebung schranken", bounds, "modelle", len(models), solver, flush=True)
        for res in models:
            print("MODELL", json.dumps(res, separators=(",", ":")))
        return
    res = mdl.solve(solver, extra)
    tags = [t for t in ("--frei-k", "--ohne-d", "--lemma-s", "--ohne-n", "--norm", "--norm-gl") if t in argv] + (["falsch=" + falsch] if falsch else []) \
        + (["omega>=%d" % omega] if omega is not None else []) \
        + [x[2:] for x in argv if x.startswith("--gl-fall=")]
    print("hebung schranken", bounds, " ".join(tags) or "voll", solver, "SAT" if res else "UNSAT", flush=True)
    if res:
        print("MODELL", json.dumps(res, separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
