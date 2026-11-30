#!/usr/bin/env python3
"""S11-03: group the residual cases by residue class j = m mod 5, write each case with offsets
from the linear forms 4k (rk L), 2k (rk H), 3k (dim N, dim V_0), and record for which k the
verdict of restklassen.judge holds.  Usage: karte.py KMAX"""
import sys
from collections import defaultdict
sys.path.insert(0, __import__("os").path.dirname(__file__))
from restklassen import cases, judge, ceil_div

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for j in range(5):
    print(f"=== m = 5k + {j}")
    table = defaultdict(dict)
    for k in range(0, KMAX + 1):
        m = 5 * k + j
        if m < 2:
            continue
        r = ceil_div(24 * m + 2, 5)
        for c in cases(m, r):
            d = judge(m, r, c)
            key = (d["l"] - 4 * k, d["h"] - 2 * k, d["n"] - 3 * k, d["s"] - 3 * k)
            table[key][k] = d
    for key in sorted(table):
        ks = sorted(table[key])
        verdicts = []
        cur = None
        for k in ks:
            v = table[key][k]["verdict"]
            if cur is None or cur[0] != v or cur[2] != k - 1:
                cur = [v, k, k]
                verdicts.append(cur)
            else:
                cur[2] = k
        d0 = table[key][ks[-1]]
        k0 = ks[-1]
        # offsets of derived quantities at the last k
        print(f"  rkL=4k{key[0]:+d} rkH=2k{key[1]:+d} dimN=3k{key[2]:+d} dimV0=3k{key[3]:+d}  "
              f"k in [{ks[0]},{ks[-1]}]  "
              + "; ".join(f"{v}: k={a}..{b}" for v, a, b in verdicts)
              + f"  | at k={k0}: dimK''in[{d0['low']},{d0['up']}] K:{d0['K_lhs']}vs{d0['K_rhs']}")
