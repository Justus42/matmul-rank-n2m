"""Further algorithms (r = 44, r = 50) as controls with other invariants."""
from felder import Rationals
from verfahren525 import standard, bordered44, verify
from rechenprobe import run
Q = Rationals()
out = open("rechenprobe-ausgabe-vergleich.txt", "w")
for label, algo in (("bordered <4,2,4> + naive border, r = 44", bordered44(Q)),
                    ("naive, r = 50", standard(Q))):
    out.write(f"# {label}: field Q, r = {len(algo)}, decomposition verified: {verify(Q, algo)}\n")
    for s in (1, 2):
        res = run(Q, algo, s, out)
        print(label, s, {k: res[k] for k in ("l", "h", "dim Q", "rho", "dim N", "delta",
              "dim H(Gamma)", "rk Lbar", "rk Hbar", "dim common kernel")},
              all(res["checks"].values()), res["(6)"], res["(T)"], res["Lemma 10: rk Phi = 20 + h"], flush=True)
out.close()
