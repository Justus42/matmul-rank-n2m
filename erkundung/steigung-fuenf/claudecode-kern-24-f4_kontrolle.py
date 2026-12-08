"""SAT search for a conic frame over F_4 (method of the report) and size count of the encoding.

Calls:
  python3 claudecode-kern-24-f4_kontrolle.py solve hk5 ALL
  python3 claudecode-kern-24-f4_kontrolle.py solve hk5 F2       (only the three F_2-rational y-points)
  python3 claudecode-kern-24-f4_kontrolle.py solve hk4 F2
  python3 claudecode-kern-24-f4_kontrolle.py count k24          (clause count without building the formula)
  python3 claudecode-kern-24-f4_kontrolle.py known hk5          (diagnosis with the known HK frame, see known())
An optional fourth argument names the solver of python-sat (default cadical195, also kissat404).
Time limits are set from outside (coreutils timeout); a found frame is checked against the
membership/duality conditions and, after conversion into a <3,2,m> algorithm over F_4,
against the full Brent equations, and written to claudecode-kern-24-f4_rahmen-<case>.txt.
"""

import importlib.util
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FR = load("rahmen", HERE / "claudecode-kern-24-f4_rahmen.py")
SAT = load("sat", HERE / "claudecode-kern-24-f4_sat.py")
G = FR.G


def frame_of(which):
    if which == "hk5":
        A, B, C, m, _ = FR.hk(5)
    elif which == "hk4":
        A, B, C, m, _ = FR.hk(4)
    elif which == "six":
        A, B, C, m = FR.sechserkern(0)
    else:
        A, B, C, m = FR.kern24()
    return FR.Frame(A, B, C, m, which)


def ypoints(F, sel):
    if sel == "F2":
        return [y for y in F.ypts if all(v < 2 for v in y)]
    return list(F.ypts)


class CountEnc(SAT.Enc):
    """Same encoder, but only counts clauses (for instances too large to hold in memory)."""

    def __init__(self):
        super().__init__()
        self.count = 0
        self.lits = 0

    def add(self, c):
        self.count += 1
        self.lits += len(c)


def solve(which, sel, solver="cadical195"):
    F = frame_of(which)
    ys = ypoints(F, sel)
    t = time.time()
    E, vars_, info = SAT.build(F, ys=ys)
    print(which, sel, "n", F.n, "encoding", info, "%.1fs" % (time.time() - t), flush=True)
    t = time.time()
    res, model, stats = SAT.solve(E, name=solver)
    print("solver", solver, "result", res, "%.1fs" % (time.time() - t), flush=True)
    if not res:
        return
    cols, rows, xs, ys2 = SAT.decode(model, vars_, F.n)
    print("check (cols pure, rows pure, dual):", FR.check_frame(F, list(zip(xs, cols)), list(zip(ys2, rows))))
    terms = FR.frame_to_terms(F, cols, rows, xs, ys2)
    ok, wrong = FR.brent_f4(F.m, terms)
    print("terms", len(terms), "Brent over F_4:", ok, "wrong coefficients:", wrong)
    print("y-distribution", dict(Counter(s for s in ("".join(map(str, y)) for y in ys2))))
    print("x-distribution", dict(Counter(s for s in ("".join(map(str, x)) for x in xs))))
    out = HERE / f"claudecode-kern-24-f4_rahmen-{which}-{sel}.txt"
    with open(out, "w") as f:
        f.write(f"# <3,2,{F.m}> over F_4, {len(terms)} terms (alpha 3x2 | beta 2x{F.m} | gamma 3x{F.m}),\n")
        f.write("# entries 0,1,2,3 = 0,1,w,w^2 (w^2 = w+1); first the kernel blocks, then the frame terms.\n")
        for al, be, ga in terms:
            f.write(" ".join("".join(map(str, r)) for r in al) + " | "
                    + " ".join("".join(map(str, r)) for r in be) + " | "
                    + " ".join("".join(map(str, r)) for r in ga) + "\n")
    print("written", out.name)


def count(which, sel):
    F = frame_of(which)
    ys = ypoints(F, sel)
    orig = SAT.Enc
    SAT.Enc = CountEnc
    try:
        t = time.time()
        E, vars_, info = SAT.build(F, ys=ys)
    finally:
        SAT.Enc = orig
    print(which, sel, "n", F.n, "labels", info["labels"], "variables", E.pool.top,
          "clauses", E.count, "literals", E.lits, "%.1fs" % (time.time() - t), flush=True)


def known(which, sel, solver="cadical195"):
    """Diagnosis of the encoding with the known HK frame (from split_hk_f2), brought into the
    canonical form of the symmetry breaking (labels sorted, reduced echelon basis per label block):
    (a) all variables of the known frame as assumptions: must be satisfiable;
    (b) only the labels (x_s, y_s) of the known frame as assumptions: the solver has to find the
        columns and rows itself;
    (c) only the y-labels y_s as assumptions: the solver also has to choose the x_s."""
    from pysat.solvers import Solver
    A, B, C, m, frame = FR.hk(int(which[2:]))
    F = FR.Frame(A, B, C, m, which)
    n = F.n
    labels = [(tuple(y), tuple(x)) for y in F.ypts for x in F.xpts if F.P[tuple(x)].shape[0] > 0]
    order = {lab: i for i, lab in enumerate(labels)}
    blocks = {}
    for x, y, Bs, Cs in frame:
        lab = (tuple(int(v) for v in y), tuple(int(v) for v in x))
        blocks.setdefault(lab, []).append(F.col(np.array(x, np.uint8), Bs))
    cols, xs, ys = [], [], []
    for lab in sorted(blocks, key=lambda l: order[l]):
        R, _ = G.rref(np.array(blocks[lab], dtype=np.uint8))
        for r in R:
            cols.append(r)
            ys.append(lab[0])
            xs.append(lab[1])
    cols = np.array(cols, dtype=np.uint8)
    rows = G.inverse(cols).T.copy()
    print(which, "known frame, canonical form: check", FR.check_frame(F, list(zip(xs, cols)), list(zip(ys, rows))),
          "Brent", FR.brent_f4(m, FR.frame_to_terms(F, list(cols), list(rows), xs, ys)))
    print("labels of the known frame (y, x):", dict(Counter("".join(map(str, y)) + "/" + "".join(map(str, x)) for y, x in zip(ys, xs))))
    E, (cr, co, dr, do, X, Y), info = SAT.build(F)
    print("encoding (all five y-points)", info, flush=True)
    lab_ass = []
    for s_ in range(n):
        lab_ass += [X[s_][xs[s_]], Y[s_][ys[s_]]]
    full = list(lab_ass)
    for s_ in range(n):
        for j in range(n):
            full += [cr[s_][j] if cols[s_, j] & 1 else -cr[s_][j], co[s_][j] if cols[s_, j] & 2 else -co[s_][j],
                     dr[s_][j] if rows[s_, j] & 1 else -dr[s_][j], do[s_][j] if rows[s_, j] & 2 else -do[s_][j]]
    y_ass = [Y[s_][ys[s_]] for s_ in range(n)]
    for name, ass in (("(a) full assignment", full), ("(b) labels only", lab_ass), ("(c) y-labels only", y_ass)):
        S = Solver(name=solver, bootstrap_with=E.cl)
        t = time.time()
        res = S.solve(assumptions=ass)
        print(name, "satisfiable:", res, "%.1fs" % (time.time() - t), flush=True)
        if res and not name.startswith("(a)"):
            c2, r2, x2, y2 = SAT.decode(S.get_model(), (cr, co, dr, do, X, Y), n)
            print("   found frame: check", FR.check_frame(F, list(zip(x2, c2)), list(zip(y2, r2))),
                  "Brent", FR.brent_f4(m, FR.frame_to_terms(F, list(c2), list(r2), x2, y2)))
        S.delete()


if __name__ == "__main__":
    mode, which, sel = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "ALL")
    if mode == "solve":
        solve(which, sel, *(sys.argv[4:5]))
    elif mode == "known":
        known(which, sel)
    else:
        count(which, sel)
