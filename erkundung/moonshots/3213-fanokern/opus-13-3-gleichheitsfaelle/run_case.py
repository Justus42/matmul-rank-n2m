# Außerhalb der Stufen, ungeprüft, kein Status.
import sys, time, json
from model import build, extract
from checker import check
from configs import configs, l0_list
pp = (int(sys.argv[1]), int(sys.argv[2]))
idx = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] != "all" else None
implied = len(sys.argv) > 4 and sys.argv[4] == "1"
cs = configs(pp)
for i, S in enumerate(cs):
    if idx is not None and i not in idx:
        continue
    t = time.time()
    C, h = build(pp=pp, Pfix=list(S), l0fix=l0_list(S, pp), implied=implied)
    ok, sol = C.s.solve()
    line = {"pp": pp, "case": i, "S": S, "sat": ok, "sec": round(time.time() - t, 1), "vars": C.n}
    if ok:
        cfg = extract(sol, h)
        line["cfg"] = cfg
        line["check"] = check(cfg)
    print(json.dumps(line), flush=True)
