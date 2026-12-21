#!/usr/bin/env python3
"""Stage 1 (necessary, Y-free): compatibility modulo the full pure space.
For atom class s and reference r: every Omega product w with sig(w) = i sig(s) + j sig(r)
must have Pi_k(w) + i Pi_k(s) + j Pi_k(r) in Pure (k = 1,2,3), and the corrected fourth
values z_w must span (V(x)X)/Pure (dimension 14).  Pure contains every B_k and B."""
import sys
from collections import Counter
from modell import *

def solve_sig(sw, ss, sr):
    for i in (0, 1):
        for j in (0, 1):
            if (ss if i else 0) ^ (sr if j else 0) == sw:
                return i, j
    return None

def stage1(Mx, My, colours=((1, 0), (0, 1), (1, 1)), verbose=False):
    m = Model(Mx, My)
    bank = m.omega_bank()
    act = [x for x in bank if x["d"]]
    # one representative per reference class (k-lift irrelevant modulo Pure)
    refs = {}
    for x in act:
        refs.setdefault((x["al"], x["be"], x["d"], x["eta"] & 24), x)
    target = len(m.VX) - len(m.pure)
    surv = []
    stats = Counter()
    for P in range(1, 8):
        for col in colours:
            seen = set()
            for s in m.atoms(P, col):
                key = s["d"]
                if key in seen:      # tau, ups modulo N_P only change Pi by pure vectors
                    continue
                seen.add(key)
                bs, ss = blocks(s["w"]), sig(s["w"])
                if ss == 0:
                    continue
                for r in refs.values():
                    sr = sig(r["w"])
                    if sr == 0 or sr == ss:
                        continue
                    br = blocks(r["w"])
                    zb = Basis(m.pure.piv.values())
                    comp = 0
                    for w in bank:
                        ij = solve_sig(sig(w["w"]), ss, sr)
                        if ij is None:
                            continue
                        i, j = ij
                        bw = blocks(w["w"])
                        okk = True
                        for k in range(3):
                            dlt = bw[k] ^ (bs[k] if i else 0) ^ (br[k] if j else 0)
                            if m.pure.reduce(dlt):
                                okk = False; break
                        if not okk:
                            continue
                        comp += 1
                        zb.add(bw[3] ^ (bs[3] if i else 0) ^ (br[3] if j else 0))
                    rk = len(zb) - len(m.pure)
                    stats[rk] += 1
                    if rk >= target:
                        E = sr >> 3 if (ss >> 3) == 0 else None
                        surv.append((P, col, s["d"], (r["al"], r["be"], r["d"], r["eta"] & 24), ss, sr, comp))
    return m, surv, stats

if __name__ == "__main__":
    pairs = [(1, 161), (161, 1), (1, 160), (160, 1), (160, 161), (161, 160)]
    for Mx, My in pairs:
        m, surv, stats = stage1(Mx, My)
        print(f"Mx={Mx} My={My}: (s,r) classes by rank mod Pure {dict(sorted(stats.items()))}; survivors {len(surv)}")
        planes = Counter()
        for (P, col, d, rk, ss, sr, comp) in surv:
            plane = frozenset({ss, sr, ss ^ sr})
            planes[(tuple(sorted(plane)))] += 1
        for pl, c in sorted(planes.items()):
            second = [v >> 3 for v in pl]
            print("   signature plane", pl, "second components", second, "count", c)
