# Außerhalb der Stufen, ungeprüft, kein Status.
"""Soundness smoke test on small parameters where solutions exist."""
import sys, time, json
from model import build, extract
from checker import check
args = dict(m=int(sys.argv[1]), n0=int(sys.argv[2]), b1=int(sys.argv[3]), b2=int(sys.argv[4]),
            nO=int(sys.argv[5]), dimI=int(sys.argv[6]), fixI=sys.argv[7] == "1",
            pp=(int(sys.argv[8]), int(sys.argv[9])))
t = time.time()
C, h = build(**args)
print("vars", C.n, "clauses", C.nclauses, "xors", C.nxor, flush=True)
ok, sol = C.s.solve()
print("sat", ok, "%.1fs" % (time.time() - t))
if ok:
    cfg = extract(sol, h)
    print(json.dumps(cfg))
    print(check(cfg))
