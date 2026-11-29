#!/usr/bin/env python3
"""S7-02: residual case of Yang's machine for <3,2,m> at length r.

Pure integer enumeration, no dependencies. For given (m, r) it lists all
integer tuples (rkL, rkH, dimN, dimS) that satisfy the inequalities used in
chain links K-14 (i), K-15 (G), K-16 (Lemma H), K-17 (Lemma I) and the bound
dim S + 2 <= dim N from K-13 (Lemma B for X = S, if S != 0), with
q = dim Q = r - 4m, dim N = m - rkH, Delta = 2 rkH - rkL, 0 <= rkL <= q,
0 <= rkH <= m, rkL <= 2m (trivial), 0 <= dimS <= dimN.
Then it prints the derived dimensions used further down the chain:
dim K' = r - 3m, dim J30 = 6m - r (needs K' = J + a1 J + a2 J, i.e. rkL = q),
the Koszul count 3 dimN - dimS, the upper bound 3 dim K' - 3m + dimN for
dim K'' and the lower bound r - dim K' (K-24), and |Y|, |Omega| from the
counting in K-35 (G2) if dim K'' = 3m.
"""
import sys


def residual(m, r):
    q = r - 4 * m
    out = []
    if q < 0:
        return out
    for rkL in range(0, q + 1):
        for rkH in range(0, m + 1):
            dimN = m - rkH
            delta = 2 * rkH - rkL
            # (G): 2m + rkH <= rkL + 2q
            if not (2 * m + rkH <= rkL + 2 * q):
                continue
            # Lemma I: Delta >= min(2, dimN)
            if not (delta >= min(2, dimN)):
                continue
            for dimS in range(0, dimN + 1):
                # Lemma H: dimS >= dimN - Delta
                if dimS < dimN - delta:
                    continue
                # Lemma B for X = S: dimS + 2 <= dimN if S != 0
                if dimS > 0 and dimS + 2 > dimN:
                    continue
                out.append((rkL, rkH, dimN, delta, dimS))
    return out


def report(m, r):
    q = r - 4 * m
    res = residual(m, r)
    print(f"<3,2,{m}> r={r}: q=dim Q={q}, dim K'={r-3*m}, "
          f"Yang bound ceil((24m+2)/5)={-(-(24*m+2)//5)}")
    print(f"  {len(res)} residual tuple(s) (rkL, rkH, dimN, Delta, dimS):")
    for t in res:
        rkL, rkH, dimN, delta, dimS = t
        line = f"    {t}"
        if rkL == q:
            dK = r - 3 * m
            dJ30 = 3 * m - dK
            kos = 3 * dimN - dimS
            upper = 3 * dK - 3 * m + dimN
            lower = r - dK
            line += (f"  dimJ30={dJ30} koszul={kos} "
                     f"dimK''<= {upper} dimK''>= {lower}")
            if upper == lower:
                Y = 2 * dK
                line += f"  => dimK''={upper}, |Y|={Y}, |Omega|={r-Y}"
        print(line)
    return res


if __name__ == "__main__":
    if len(sys.argv) == 3:
        report(int(sys.argv[1]), int(sys.argv[2]))
    else:
        report(7, 33)
        report(7, 34)
        report(12, 57)
        report(12, 58)
        report(12, 59)
        print("equality family m = 2 mod 5, r = (24m+2)/5:")
        for m in range(7, 63, 5):
            report(m, (24 * m + 2) // 5)
