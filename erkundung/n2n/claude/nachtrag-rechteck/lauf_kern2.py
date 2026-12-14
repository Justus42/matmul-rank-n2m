"""Algorithms with a common kernel of dimension >= 2: <5,2,5> construction (40) plus the
naive products for k extra columns.  Exercises E_y, (S_y), (R) with zero weights and the
shortening of section 3.2 (where (11) must fail, since the algorithm exists)."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nachtrag-allgemein"))
from felder import Rationals, GF2k, gf2_irreducible  # noqa: E402
from verfahren_rechteck import construct, verify  # noqa: E402
from rechenprobe_rechteck import run  # noqa: E402


def padded(F, n, m0, m):
    base = construct(F, n, m0, [F.from_int(a) if hasattr(F, "p") or F.char == 0 else a
                                for a in range(m0)])
    algo = []
    for al, be, C in base:
        algo.append((al, [row + [F.zero] * (m - m0) for row in be],
                     [row + [F.zero] * (m - m0) for row in C]))
    for i in range(n):
        for k in range(2):
            for j in range(m0, m):
                al = [[F.one if (a, b) == (i, k) else F.zero for b in range(2)] for a in range(n)]
                be = [[F.one if (a, b) == (k, j) else F.zero for b in range(m)] for a in range(2)]
                C = [[F.one if (a, b) == (i, j) else F.zero for b in range(m)] for a in range(n)]
                algo.append((al, be, C))
    return algo


out = open("rechenprobe-kern2-ausgabe.txt", "w")
for F in (Rationals(), GF2k(31, gf2_irreducible(31))):
    for m in (6, 8):
        algo = padded(F, 5, 5, m)
        out.write(f"# <5,2,{m}> = construction <5,2,5> + naive columns, {F.name}, r = {len(algo)}, "
                  f"verified: {verify(F, algo, 5, m)}\n")
        res = run(F, algo, 5, m, 1, out)
        print(F.name, m, len(algo), {k: res[k] for k in ("l", "h", "rho", "delta",
              "dim H(Gamma)", "dim common kernel")}, all(res["checks"].values()),
              {k: v for k, v in res.items() if k.startswith(("(S_y)", "(R)", "E_y", "zero",
               "dim N'", "dim B'", "dim C", "dim(C", "(12)", "b(y0)"))}, flush=True)
out.close()


def direct_sum(F, n, m1, m2):
    """Column direct sum of two constructions <n,2,m1> + <n,2,m2>."""
    m = m1 + m2
    al1 = [F.from_int(a) if F.char != 2 else a for a in range(m1)]
    al2 = [F.from_int(a) if F.char != 2 else a for a in range(m2)]
    algo = []
    for off, mm, al in ((0, m1, al1), (m1, m2, al2)):
        for a, be, C in construct(F, n, mm, al):
            be2 = [[F.zero] * off + row + [F.zero] * (m - off - mm) for row in be]
            C2 = [[F.zero] * off + row + [F.zero] * (m - off - mm) for row in C]
            algo.append((a, be2, C2))
    return algo


out = open("rechenprobe-kern2-ausgabe.txt", "a")
for F in (Rationals(), GF2k(31, gf2_irreducible(31))):
    for label, algo, m in (("direct sum <5,2,5> + <5,2,5>", direct_sum(F, 5, 5, 5), 10),
                           ("direct sum <5,2,5> + <5,2,6>", direct_sum(F, 5, 5, 6), 11),
                           ("construction <5,2,10>", construct(F, 5, 10, [F.from_int(a) if F.char != 2 else a for a in range(10)]), 10)):
        out.write(f"# {label}, {F.name}, r = {len(algo)}, verified: {verify(F, algo, 5, m)}\n")
        res = run(F, algo, 5, m, 1, out)
        print(F.name, label, len(algo), {k: res[k] for k in ("l", "h", "rho", "delta",
              "dim H(Gamma)", "dim common kernel")}, all(res["checks"].values()),
              {k: v for k, v in res.items() if k.startswith(("(S_y)", "(R)", "E_y", "zero",
               "dim N'", "dim B'", "dim C", "dim(C", "(12)", "b(y0)"))}, flush=True)
out.close()
