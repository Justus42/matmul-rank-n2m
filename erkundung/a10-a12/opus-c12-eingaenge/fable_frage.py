#!/usr/bin/env python3
"""Fable's question (gegenlesung-c12-nr2-nr7.md, Teil 2, Punkt 2) in the model of modell.py.
Normalisation of the reports: atom colour (1,0), (M(x), M(y)) = (1, 161).
For every atom class and every reference class whose signature plane has E != 0
(second component of the non-atom signature), compute the rank of the corrected
fourth values modulo Pure, split into
  K3-part : antisymmetric part of the ker-M slices, (V (x) V / Sym) (x) K3 = 9 dims,
            i.e. the binary normal columns (alpha x beta) (x) eta_K,
  rest    : the remaining 5 dims (V (x) X' modulo the pure x- and (x+y)-vectors).
Needed: 9 and 5 (together 14)."""
from collections import Counter
from modell import *
from stufe1 import solve_sig

def kpart(z):
    v = 0
    for l in range(3):
        v |= asym(z, l) << (3 * l)
    return v

def run(colour=(1, 0), Mx=1, My=161):
    m = Model(Mx, My)
    bank = m.omega_bank()
    refs = {}
    for x in bank:
        if x["d"]:
            refs.setdefault((x["al"], x["be"], x["d"], x["eta"] & 24), x)
    res = Counter()
    for P in range(1, 8):
        seen = set()
        for s in m.atoms(P, colour):
            if s["d"] in seen:
                continue
            seen.add(s["d"])
            bs, ss = blocks(s["w"]), sig(s["w"])
            for r in refs.values():
                sr = sig(r["w"])
                if sr in (0, ss):
                    continue
                Evals = {v >> 3 for v in (sr, ss ^ sr)}
                E0 = (Evals != {0})
                br = blocks(r["w"])
                full = Basis(m.pure.piv.values()); kb = Basis()
                for w in bank:
                    ij = solve_sig(sig(w["w"]), ss, sr)
                    if ij is None:
                        continue
                    i, j = ij
                    bw = blocks(w["w"])
                    if any(m.pure.reduce(bw[k] ^ (bs[k] if i else 0) ^ (br[k] if j else 0)) for k in range(3)):
                        continue
                    z = bw[3] ^ (bs[3] if i else 0) ^ (br[3] if j else 0)
                    full.add(z); kb.add(kpart(z))
                tot = len(full) - len(m.pure)
                res[(E0, len(kb), tot - len(kb), tot)] += 1
    return res

if __name__ == "__main__":
    for col in ((1, 0), (0, 1), (1, 1)):
        res = run(col)
        print("colour", col)
        for (E0, k, rest, tot), c in sorted(res.items()):
            print(f"   E!=0: {E0!s:5}  K3-part {k}/9  rest {rest}/5  total {tot}/14  : {c} (s,r) classes")
