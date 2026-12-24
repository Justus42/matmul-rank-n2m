"""Coupling of the Omega normals (H2), as a SAT problem.  Needs python-sat (pysat).

Model (see the report, section 4).  A = F_2^3 (points P = 1..7), M = F_2^4 (alpha = 1..15).
Unknowns:
  * for every colour c in {0,1,2} and point P a subspace M[c][P] of M
    (in mode 'voll' colour 2 lives in Mbar = M/<alpha*>, alpha* = 8, i.e. alpha & 7);
  * for every ordered pair (p, q) of distinct points and alpha != 0 a switch
    a(p,q,alpha) = "this (p, q, alpha) is admissible for an Omega":
    alpha in M[0][p], alpha in M[1][q], alpha in M[2][p+q]
    (mode 'voll': alpha & 7 in Mbar[2][p+q], nothing if alpha & 7 == 0).
Conditions:
  * sum_P dim M[c][P] <= bound[c]  (mode 'voll': colour 2 bound on Mbar);
  * the normals n(p,q) (x) alpha of the admissible triples span A^* (x) M (rank 12):
    for every nonzero T in Hom(M, A) some admissible triple has n(p,q)(T alpha) = 1.
    n(p,q) is the nonzero functional vanishing at p and q.

Usage:
  python3 kopplung.py voll KLASSENDATEI IDX b0 b1 b2 [SOLVER]
      colour-2 subspaces Mbar_R fixed to class IDX of KLASSENDATEI (masks over 8)
  python3 kopplung.py ohne b0 b1 b2 [SOLVER] [--fix]
      --fix: the triple (p,q,alpha) = (e1,e2,e1) is admissible (symmetry break)
  python3 kopplung.py fest SEED [SOLVER]
      encoding test: random fixed subspaces; the SAT answer must equal a
      direct computation (standard library) for several bounds.
SOLVER: cadical153 (default) or glucose4.
A satisfiable instance prints its model as one JSON line ("MODELL {...}").
"""
import sys
import json
import random
from itertools import combinations

from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver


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


def colour_dims(full):
    return [4, 4, 3 if full else 4]


def build(bounds, full):
    pool = IDPool()
    cnf = CNF()

    def m(c, P, a):
        return pool.id(("m", c, P, a))

    for c, dm in enumerate(colour_dims(full)):
        sets = {k: indep_sets(dm, k) for k in range(1, dm + 1)}
        gl = []
        for P in range(1, 8):
            vs = range(1, 1 << dm)
            for a in vs:
                for b in vs:
                    if a < b:
                        cnf.append([-m(c, P, a), -m(c, P, b), m(c, P, a ^ b)])
            for k in range(1, dm + 1):
                g = pool.id(("g", c, P, k))
                gl.append(g)
                for S in sets[k]:
                    cnf.append([-m(c, P, a) for a in S] + [g])
        enc = CardEnc.atmost(lits=gl, bound=bounds[c], vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
    adm = []
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            n = cross(p, q)
            for a in range(1, 16):
                v = pool.id(("a", p, q, a))
                adm.append((v, n, a))
                cnf.append([-v, m(0, p, a)])
                cnf.append([-v, m(1, q, a)])
                if full:
                    if a & 7:
                        cnf.append([-v, m(2, p ^ q, a & 7)])
                else:
                    cnf.append([-v, m(2, p ^ q, a)])
    for T in range(1, 1 << 12):
        img = [(T >> (3 * j)) & 7 for j in range(4)]
        cl = []
        for v, n, a in adm:
            Ta = 0
            for j in range(4):
                if a >> j & 1:
                    Ta ^= img[j]
            if dot3(n, Ta):
                cl.append(v)
        cnf.append(cl)
    return cnf, pool


def subspaces4(d):
    """All d-dimensional subspaces of F_2^4 as frozensets of nonzero elements."""
    out = set()
    for S in combinations(range(1, 16), d):
        if rank(list(S)) == d:
            out.add(frozenset(span_of(S) - {0}))
    return sorted(out, key=sorted)


def lemma_s_clauses(pool, slack):
    """Mode 'ohne' only.  For every subspace N of M (dim 1, 2, 3):
    sum_{c,P} dim(M[c][P] cap N) <= f(2 + 3 dim N) - f(K) = (9, 15, 21)[dim N - 1] - 3,
    plus 'slack' (slack > 0 only for counter-checks)."""
    cls = []
    caps = {1: 6, 2: 12, 3: 18}
    for d in (1, 2, 3):
        for N in subspaces4(d):
            lits = []
            for c in range(3):
                for P in range(1, 8):
                    # indicator variables x_k >= [dim(M cap N) >= k], k = 1..d
                    for k in range(1, d + 1):
                        x = pool.id(("cap", c, P, tuple(sorted(N)), k))
                        lits.append(x)
                        for S in combinations(sorted(N), k):
                            if rank(list(S)) == k:
                                cls.append([-pool.id(("m", c, P, a)) for a in S] + [x])
            enc = CardEnc.atmost(lits=lits, bound=caps[d] + slack, vpool=pool, encoding=EncType.seqcounter)
            cls.extend(enc.clauses)
    return cls


def solve(cnf, pool, full, solver, extra=()):
    with Solver(name=solver, bootstrap_with=cnf.clauses) as s:
        for cl in extra:
            s.add_clause(cl)
        r = s.solve()
        if not r:
            return None
        model = set(x for x in s.get_model() if x > 0)
    res = {"modus": "voll" if full else "ohne", "M": []}
    for c, dm in enumerate(colour_dims(full)):
        res["M"].append([[a for a in range(1, 1 << dm) if pool.id(("m", c, P, a)) in model]
                         for P in range(1, 8)])
    return res


def span_of(elems):
    s = {0}
    for e in elems:
        s |= {x ^ e for x in s}
    return s


def direct_check(Ms, bounds, full):
    """Standard-library check of a fixed configuration (lists of members per point)."""
    for c in range(3):
        if sum(rank(Ms[c][P]) for P in range(7)) > bounds[c]:
            return False
    vecs = []
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            n = cross(p, q)
            for a in range(1, 16):
                ok = a in Ms[0][p - 1] and a in Ms[1][q - 1]
                if full:
                    ok = ok and (not (a & 7) or (a & 7) in Ms[2][(p ^ q) - 1])
                else:
                    ok = ok and a in Ms[2][(p ^ q) - 1]
                if ok:
                    t = 0
                    for k in range(3):
                        if n >> k & 1:
                            t ^= a << (4 * k)
                    vecs.append(t)
    return rank(vecs) == 12


def fixed_units(pool, Ms, full):
    units = []
    for c, dm in enumerate(colour_dims(full)):
        for P in range(1, 8):
            for a in range(1, 1 << dm):
                v = pool.id(("m", c, P, a))
                units.append([v] if a in Ms[c][P - 1] else [-v])
    return units


def mode_fest(seed, solver):
    rnd = random.Random(seed)
    results = []
    for full in (False, True):
        cnf, pool = build([28, 28, 28], full)  # bounds are added below per test
        for trial in range(5):
            Ms = []
            for c, dm in enumerate(colour_dims(full)):
                row = []
                for P in range(7):
                    gens = [rnd.randrange(1, 1 << dm) for _ in range(rnd.choice([1, 2, 2, 3, 3, 4][:dm + 2]))]
                    row.append(sorted(span_of(gens) - {0}))
                Ms.append(row)
            sums = [sum(rank(Ms[c][P]) for P in range(7)) for c in range(3)]
            for delta in ([0, 0, 0], [-1, 0, 0], [0, -1, 0], [0, 0, -1]):
                b = [sums[c] + delta[c] for c in range(3)]
                if min(b) < 0:
                    continue
                # tighter cardinality bounds via an extra encoding on the g-literals
                extra = []
                for c, dm in enumerate(colour_dims(full)):
                    gl = [pool.id(("g", c, P, k)) for P in range(1, 8) for k in range(1, dm + 1)]
                    enc = CardEnc.atmost(lits=gl, bound=b[c], vpool=pool, encoding=EncType.seqcounter)
                    extra.extend(enc.clauses)
                extra.extend(fixed_units(pool, Ms, full))
                sat = solve(cnf, pool, full, solver, extra) is not None
                direct = direct_check(Ms, b, full)
                results.append((full, trial, tuple(sums), tuple(b), sat, direct))
    bad = 0
    for full, trial, sums, b, sat, direct in results:
        flag = "ok" if sat == direct else "MISMATCH"
        if sat != direct:
            bad += 1
        print("fest", "voll" if full else "ohne", "trial", trial, "dims", sums, "bounds", b,
              "sat" if sat else "unsat", "direct", "ja" if direct else "nein", flag)
    print("encoding test:", len(results), "cases,", bad, "mismatches")
    return bad == 0


def main(argv):
    mode = argv[0]
    if mode == "voll":
        lines = [l for l in open(argv[1]).read().split("\n") if l.strip()]
        idx = int(argv[2])
        b = [int(x) for x in argv[3:6]]
        solver = argv[6] if len(argv) > 6 else "cadical153"
        mbar = [int(x) for x in lines[idx].split()]
        cnf, pool = build(b, True)
        extra = []
        for R in range(1, 8):
            for a in range(1, 8):
                v = pool.id(("m", 2, R, a))
                extra.append([v] if (mbar[R - 1] >> a & 1) else [-v])
        res = solve(cnf, pool, True, solver, extra)
        print("voll klasse", idx, mbar, "schranken", b, solver, "SAT" if res else "UNSAT", flush=True)
        if res:
            res["schranken"] = b
            print("MODELL", json.dumps(res, separators=(",", ":")))
    elif mode == "ohne":
        args = [x for x in argv[1:] if not x.startswith("--")]
        fix = "--fix" in argv
        b = [int(x) for x in args[0:3]]
        solver = args[3] if len(args) > 3 else "cadical153"
        cnf, pool = build(b, False)
        extra = [[pool.id(("a", 1, 2, 1))]] if fix else []
        lemma = None
        for x in argv:
            if x.startswith("--lemma-s"):
                lemma = int(x.split("=")[1]) if "=" in x else 0
        if lemma is not None:
            extra.extend(lemma_s_clauses(pool, lemma))
        res = solve(cnf, pool, False, solver, extra)
        print("ohne", "fix" if fix else "frei", "ohne-lemma-s" if lemma is None else "lemma-s+%d" % lemma,
              "schranken", b, solver, "SAT" if res else "UNSAT", flush=True)
        if res:
            res["schranken"] = b
            if lemma is not None:
                res["lemma_s"] = lemma
            print("MODELL", json.dumps(res, separators=(",", ":")))
    elif mode == "fest":
        seed = int(argv[1])
        solver = argv[2] if len(argv) > 2 else "cadical153"
        if not mode_fest(seed, solver):
            sys.exit(1)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
