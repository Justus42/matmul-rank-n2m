"""Run the positive control (see rechenprobe.py) and write rechenprobe-ausgabe.txt."""
import sys
import time
from felder import Rationals, GFp, GF2k, gf2_irreducible
from verfahren525 import construct, verify, load_gf2
from rechenprobe import run

out = open("rechenprobe-ausgabe.txt", "w")


def report(F, algo, seeds, label):
    out.write(f"# {label}: field {F.name}, r = {len(algo)}, decomposition verified: "
              f"{verify(F, algo)}\n")
    for s in seeds:
        t0 = time.time()
        res = run(F, algo, s, out)
        print(label, s, res["l"], res["h"], res["rho"], res["delta"], res["dim H(Gamma)"],
              all(res["checks"].values()), res["(6)"], res["(T)"], round(time.time() - t0, 1),
              flush=True)
    out.flush()


Q = Rationals()
algoQ = construct(Q, [Q.from_int(a) for a in range(5)])
report(Q, algoQ, [1, 2, 3], "construction over Q, z random rational")

if len(sys.argv) > 1:
    k = 31
    F2 = GF2k(k, gf2_irreducible(k))
    algo2 = load_gf2(sys.argv[1])
    report(F2, algo2, [1, 2, 3], "GF(2) scheme, evaluated in GF(2^31), z random")
out.close()
