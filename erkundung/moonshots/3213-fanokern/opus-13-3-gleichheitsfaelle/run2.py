# Außerhalb der Stufen, ungeprüft, kein Status.
import sys, time, json
from model2 import build2, extract2
from checker import check
from configs import configs, l0_list, admissible
pp = (int(sys.argv[1]), int(sys.argv[2]))
w = int(sys.argv[3])
sel = sys.argv[4]
tl = float(sys.argv[5]) if len(sys.argv) > 5 else None
cs = [S for S in configs(pp) if admissible(S, pp)]
idx = range(len(cs)) if sel == "all" else [int(x) for x in sel.split(",")]
for i in idx:
    S = cs[i]
    t = time.time()
    C, h = build2(S, pp, l0_list(S, pp), w=w, time_limit=tl)
    ok, sol = C.s.solve()
    res = {True: "SAT", False: "UNSAT", None: "OPEN"}[ok]
    line = {"pp": pp, "w": w, "case": i, "S": S, "result": res, "sec": round(time.time() - t, 1), "vars": C.n}
    if ok:
        cfg = extract2(sol, h)
        line["cfg"] = cfg
        line["check"] = check(cfg)
    print(json.dumps(line), flush=True)
