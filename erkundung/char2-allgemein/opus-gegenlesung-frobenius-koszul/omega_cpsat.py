# Independent check of section 3: recompute the two |Omega| count restrictions
# with an own rank-2 test and re-enumerate every window system with OR-Tools
# CP-SAT (not exact.cpp). Run from a copy of chatgpt-m15-frobenius-koszul/
# after run.sh, with this file's directory passed as argv[1]:
#   cd <copy>; python3 <this>/omega_cpsat.py
import sys, json
from pathlib import Path
sys.path.insert(0, ".")
from windows import windows, comp, induced, read
from ortools.sat.python import cp_model

def rank2(u):
    # left factor: 3x2 binary matrix, row i = bits (2i, 2i+1); rank over F2
    rows = [(u >> (2 * i)) & 3 for i in range(3)]
    nz = {r for r in rows if r}
    return len(nz) >= 2  # two distinct nonzero vectors in F2^2 are independent

for name, p, l, d, F, s, G, Y in windows():
    if name not in ("0.2", "2.8", "2.11", "2.4"):
        continue
    P = comp(induced(read(p), l, d), 0)
    assert len(P) == 75
    outside = [t for t in P if t[0] not in F]
    old = sum(rank2(t[0]) for t in outside)
    lines = Path(name + ".txt").read_text().splitlines()
    target, num = map(int, lines[0].split())
    assert target == s - 1 and len(outside) + target == 74
    cons = [tuple(map(int, x.split())) for x in lines[1:]]
    m = cp_model.CpModel()
    x = [m.NewIntVar(0, target, f"x{j}") for j in range(31)]
    m.Add(sum(x) == target)
    for mask, lo in cons:
        m.Add(sum(x[j] for j in range(31) if mask >> j & 1) >= lo)
    r2 = [j for j, u in enumerate(F) if rank2(u)]
    m.Add(old + sum(x[j] for j in r2) >= 16)
    m.Add(old + sum(x[j] for j in r2) <= 24)
    sols = []
    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            sols.append(tuple(self.Value(v) for v in x))
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_workers = 1
    st = solver.Solve(m, CB())
    ref = {tuple(map(int, z.split())) for z in Path(name + ".omega.sol").read_text().splitlines() if z.strip()}
    print(name, "old", old, "rank2-in-window", len(r2), "status", solver.StatusName(st),
          "cpsat", len(sols), "exact.cpp", len(ref), "equal", set(sols) == ref, flush=True)
    assert set(sols) == ref and len(sols) == len(set(sols))
print("all four windows: CP-SAT solution sets equal exact.cpp")
