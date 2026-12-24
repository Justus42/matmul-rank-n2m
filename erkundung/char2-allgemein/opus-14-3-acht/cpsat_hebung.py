"""Solve the lifted model of hebung.py with OR-tools CP-SAT instead of a SAT solver.

The clauses are the same as in hebung.py.  The cardinality constraints (bounds on
sum dim M_{R,c} and the Omega balance (O)) are passed as native linear constraints
instead of sequential-counter clauses.  Needs python-sat (for the clause builder)
and ortools.

Usage: python3 cpsat_hebung.py b0 b1 b2 [hebung options] [--zeit=SECONDS] [--threads=N] [--max]
--lp (with --omega=N): add the redundant linear bounds pivots(p, q) <= dim M at its three slots.
--max (with --omega=N): maximise sum_{(p,q)} dim Z_{p,q} subject to the bound N.
Prints 'cpsat ... OPTIMAL/FEASIBLE/INFEASIBLE/UNKNOWN' and, if a model is found, 'MODELL {json}'.
"""
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hebung  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

CARD = []


class _Enc:
    def __init__(self):
        self.clauses = []


class FakeCardEnc:
    @staticmethod
    def atmost(lits, bound, vpool=None, encoding=None):
        CARD.append(("le", list(lits), bound))
        return _Enc()

    @staticmethod
    def atleast(lits, bound, vpool=None, encoding=None):
        CARD.append(("ge", list(lits), bound))
        return _Enc()


def main(argv):
    hebung.CardEnc = FakeCardEnc
    args = [x for x in argv if not x.startswith("--")]
    bounds = [int(x) for x in args[0:3]]
    omega = None
    zeit = 1500.0
    threads = 4
    falsch = None
    for x in argv:
        if x.startswith("--omega="):
            omega = int(x.split("=")[1])
        if x.startswith("--zeit="):
            zeit = float(x.split("=")[1])
        if x.startswith("--threads="):
            threads = int(x.split("=")[1])
        if x.startswith("--falsch="):
            falsch = x.split("=")[1]
    mdl = hebung.Model(bounds, frei_k="--frei-k" in argv, ohne_d="--ohne-d" in argv, falsch=falsch,
                       omega=omega, ohne_n="--ohne-n" in argv)
    extra = []
    if "--lemma-s" in argv:
        extra += mdl.lemma_s()
    if "--norm" in argv:
        extra += mdl.norm()
    if "--norm-gl" in argv:
        extra += mdl.norm_gl()
    for x in argv:
        if x.startswith("--gl-fall="):
            d, e, i = (int(t) for t in x.split("=")[1].split(","))
            extra.append([mdl.pool.id(("glsel", d, e, i))])
    clauses = list(mdl.cnf.clauses) + list(extra)
    n = mdl.pool.top
    m = cp_model.CpModel()
    v = [None] + [m.NewBoolVar("v%d" % i) for i in range(1, n + 1)]

    def lit(x):
        return v[x] if x > 0 else v[-x].Not()

    for cl in clauses:
        m.AddBoolOr([lit(x) for x in cl])
    for kind, lits, b in CARD:
        expr = sum(lit(x) for x in lits)
        if kind == "le":
            m.Add(expr <= b)
        else:
            m.Add(expr >= b)
    if "--lp" in argv and omega is not None:
        # redundant, valid: the number of pivots of Z_{p,q} is at most dim Z_{p,q}, which is
        # at most dim M_{p,0}, dim M_{q,1}, dim M_{p+q,2}; and dim M_{R,c} <= sum_k g(c, R, k)
        # (g(c, R, k) is forced by every independent k-set in M_{R,c}).
        pool = mdl.pool
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                pv = sum(v[pool.id(("piv", p, q, j))] for j in range(4))
                for c, R in ((0, p), (1, q), (2, p ^ q)):
                    m.Add(pv <= sum(v[pool.id(("g", c, R, k))] for k in range(1, 5)))
    if "--max" in argv:
        pivs = [lits for kind, lits, b in CARD if kind == "ge"][0]
        m.Maximize(sum(lit(x) for x in pivs))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_search_workers = threads
    st = s.Solve(m)
    name = s.StatusName(st)
    tags = [t for t in ("--frei-k", "--ohne-d", "--lemma-s", "--ohne-n", "--norm", "--norm-gl", "--lp") if t in argv] \
        + (["omega>=%d" % omega] if omega is not None else []) + [x[2:] for x in argv if x.startswith("--gl-fall=")]
    if "--max" in argv:
        tags.append("max")
    print("cpsat schranken", bounds, " ".join(tags) or "voll", name, flush=True)
    if "--max" in argv and st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print("ziel %d schranke %d" % (round(s.ObjectiveValue()), round(s.BestObjectiveBound())), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        mod = set(i for i in range(1, n + 1) if s.Value(v[i]))
        print("MODELL", json.dumps(mdl.decode(mod), separators=(",", ":")))


if __name__ == "__main__":
    main(sys.argv[1:])
