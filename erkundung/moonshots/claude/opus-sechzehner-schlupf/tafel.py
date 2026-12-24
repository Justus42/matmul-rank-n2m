"""Counting table for tight schemes of length 5m - 1 with a point defect (report, section 5).

Smallest counterexample hypothesis: every width j < m has rank >= 5j.  Then S1, S2 hold, there is no
linear defect, and (section 4, defekt.py) e_c = 1 forces r_c - w_c >= 2, e_c >= 2 forces r_c - w_c >= 4.
Constraints per colour c (r_c = dim sum_P P (x) G_{P,c}, w_c = dim sum_P G_{P,c}, e_c the defect):
  w_c <= r_c,   m + 1 <= 3 w_c - r_c   (Astra's count),   sum_c r_c <= 2m - 1 - 3l.
Relations: b >= dim F_2^Omega - dim(kernel of the summation) = 2m + 1 - l - sum_c r_c - e_tot
(>= 2 + 2l - e_tot), and, if b >= 1, b <= delta_c - 2 for every colour,
where delta_c = m + 1 - r_c - e_c is the dimension of ker phi_c.
Printed: every surviving profile with e_tot >= 1 for 10 <= m <= 16.
"""
import sys
from itertools import combinations_with_replacement

MIN_GAP = {0: 0, 1: 2, 2: 4}      # lower bound for r_c - w_c by defect; 2 stands for ">= 2"


def colour_options(m):
    out = []
    for r in range(0, 2 * m):
        for w in range(0, r + 1):
            if m + 1 > 3 * w - r:
                continue
            for e in (0, 1, 2):
                if r - w >= MIN_GAP[e]:
                    out.append((r, w, e))
    return out


def main():
    total = 0
    for m in range(10, 17):
        opts = sorted(colour_options(m), reverse=True)
        for key in combinations_with_replacement(opts, 3):
            rsum = sum(c[0] for c in key)
            etot = sum(c[2] for c in key)
            if etot == 0 or rsum > 2 * m - 1:
                continue
            deltas = [m + 1 - r - e for (r, w, e) in key]
            if min(deltas) < 0:
                continue
            for l in range(0, (2 * m - 1 - rsum) // 3 + 1):
                blo = max(2 * m + 1 - l - rsum - etot, 0)
                bhi = min(deltas) - 2
                if blo >= 1 and bhi < blo:
                    continue
                if blo == 0:
                    bhi = max(bhi, 0)
                desc = " ".join("(r=%d,w=%d,e=%s)" % (r, w, ">=2" if e == 2 else e) for (r, w, e) in key)
                print("m=%d l=%d %s  delta=%s  b in [%d,%d]" % (m, l, desc, sorted(deltas), blo, bhi))
                total += 1
    print("surviving profiles:", total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
