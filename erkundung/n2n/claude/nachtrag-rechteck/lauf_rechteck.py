"""Positive control at <5,2,6> (50 products) and <5,2,8> (67 products), plus <5,2,5>."""
import os
import random
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nachtrag-allgemein"))
from felder import Rationals, GFp, GF2k, gf2_irreducible, GF3k, gf3_irreducible  # noqa: E402
from verfahren_rechteck import construct, verify  # noqa: E402
from rechenprobe_rechteck import run  # noqa: E402

out = open("rechenprobe-rechteck-ausgabe.txt", "w")
Q = Rationals()
F2 = GF2k(31, gf2_irreducible(31))
f3 = gf3_irreducible(13, random.Random(1))
F3 = GF3k(13, f3)
el3 = [[0], [1], [2], [0, 1], [1, 1], [2, 1], [0, 2], [1, 2]]
fields = [(Q, lambda m: [Q.from_int(a) for a in range(m)], "Q"),
          (GFp(1000003), lambda m: list(range(m)), "GF(1000003)"),
          (F2, lambda m: list(range(m)), "GF(2^31)"),
          (F3, lambda m: [F3.elem(c) for c in el3[:m]], "GF(3^13)")]
keys = ("r", "dim Q", "l", "h", "rho", "delta", "dim H(Gamma)", "rk Lbar", "rk Hbar",
        "rk Phi", "dim common kernel")
for n, m in ((5, 6), (5, 8), (5, 5)):
    for F, al, label in fields:
        algo = construct(F, n, m, al(m))
        out.write(f"# <{n},2,{m}> over {label}: r = {len(algo)}, verified: {verify(F, algo, n, m)}\n")
        for s in (1, 2):
            res = run(F, algo, n, m, s, out)
            extra = {k: v for k, v in res.items() if k.startswith(("(S_y)", "(R)", "E_y", "zero", "dim N'", "dim B'", "dim C", "dim(C", "(12)", "b(y0)"))}
            print(n, m, label, s, {k: res[k] for k in keys}, all(res["checks"].values()),
                  res["(8)"], extra, flush=True)
        out.flush()
out.close()
