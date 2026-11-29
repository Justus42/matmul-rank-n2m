#!/usr/bin/env python3
"""S8-03: residual case for <3,2,m>, m = 5k+2, length r = 24k+10.

Enumerates all integer tuples (dimQ, rkL, rkH, dimN, Delta, dimS) allowed by the
general inequalities in the form of the Lean lemmas of YangN3Teil3.lean:
  finrank_Kbar : dimQ + 4m = r
  rank_L_le_q  : rkL <= dimQ
  ineq_G       : 2m + rkH <= rkL + 2 dimQ
  lemma_H      : dimN + rkL <= dimS + 2 rkH            (i.e. dimS >= dimN - Delta)
  lemma_I      : rkL + min(2, dimN) <= 2 rkH
  lemma_B(S^)  : dimS = 0 or dimS + 2 <= dimN           (restfall_Ssub_add_two_le)
  rank-nullity : dimN + rkH = m
plus the trivial ranges 0 <= rkL <= 2m, 0 <= rkH <= m, 0 <= dimS <= dimN.
Integers only, no dependencies. Also prints the derived dimensions.
"""
import sys

def tuples(m, r, use=("G", "Lq", "H", "I", "B")):
    q = r - 4 * m
    out = []
    if q < 0:
        return out
    for rkL in range(0, 2 * m + 1):
        for rkH in range(0, m + 1):
            dN = m - rkH
            for dS in range(0, dN + 1):
                D = 2 * rkH - rkL
                if "Lq" in use and not rkL <= q: continue
                if "G" in use and not 2 * m + rkH <= rkL + 2 * q: continue
                if "H" in use and not dN + rkL <= dS + 2 * rkH: continue
                if "I" in use and not rkL + min(2, dN) <= 2 * rkH: continue
                if "B" in use and not (dS == 0 or dS + 2 <= dN): continue
                out.append((q, rkL, rkH, dN, D, dS))
    return out

def derived(m, r, t):
    q, rkL, rkH, dN, D, dS = t
    dJ = m
    dKp = r - 3 * m
    dJ30 = 3 * dJ - dKp          # J^3 -> K', surjective because rkL = dimQ
    dKpp_star = 3 * dKp - 3 * dJ + dN   # upper bound (*)
    dKpp_low = r - dKp           # K^r = K'' + b0 K'
    return dict(dimJ=dJ, dimKp=dKp, dimf0N=dN, dimV0=dS, dimJ30=dJ30,
                Kpp_upper=dKpp_star, Kpp_lower=dKpp_low,
                delta_image=3 * dN - dS)

def main():
    print("== k = 2: m = 12, r = 58 ==")
    T = tuples(12, 58)
    for t in T:
        print("tuple (dimQ, rkL, rkH, dimN, Delta, dimS) =", t)
        print("  derived:", derived(12, 58, t))
    print("number of tuples:", len(T))
    print()
    print("== drop one inequality at a time (k = 2) ==")
    full = ("G", "Lq", "H", "I", "B")
    for drop in full:
        use = tuple(x for x in full if x != drop)
        T2 = tuples(12, 58, use)
        print(f"without {drop}: {len(T2)} tuples", T2 if len(T2) <= 8 else "(more than 8)")
    print()
    print("== k = 1..30: compare with closed forms ==")
    ok = True
    for k in range(1, 31):
        m, r = 5 * k + 2, 24 * k + 10
        T = tuples(m, r)
        exp = [(4 * k + 2, 4 * k + 2, 2 * k + 2, 3 * k, 2, 3 * k - 2)]
        d = derived(m, r, exp[0])
        dexp = dict(dimJ=5 * k + 2, dimKp=9 * k + 4, dimf0N=3 * k, dimV0=3 * k - 2,
                    dimJ30=6 * k + 2, Kpp_upper=15 * k + 6, Kpp_lower=15 * k + 6,
                    delta_image=6 * k + 2)
        good = (T == exp) and (d == dexp) and (24 * m + 2 == 5 * r)
        ok &= good
        if k <= 4 or not good:
            print(k, m, r, T, "OK" if good else "MISMATCH")
    print("all k = 1..30 match closed forms:", ok)
    print()
    print("== other lengths near 24k+10 for m = 12 (for orientation) ==")
    for r in range(56, 62):
        print("r =", r, "tuples:", tuples(12, r) if len(tuples(12, r)) <= 6 else f"{len(tuples(12, r))} tuples")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
