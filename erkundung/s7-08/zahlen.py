#!/usr/bin/env python3
"""S7-08, computation 1: integer bookkeeping of the modified kernel path
for <3,2,m> in the equality case m = 5k+2, r = 24k+10.

Part A enumerates all integer tuples (rkL, rkH, dimN, Delta, dimS) allowed by
exactly the inequalities used in K-19 (no K-20), for every k in 1..KMAX,
independently of the programs of rounds 1 (s7-01, s7-02, s7-03).

Part B evaluates, for the unique tuple, every number that the modified path
G-03 .. G-22 uses, and checks the identities the path relies on:
  (1) dim J30 = 3m - dim K'                (K-25 (a) with K' = J + a1 J + a2 J)
  (2) 3 dim N - dim S = dim J30            (surjectivity of delta, i.e. (KS'))
  (3) dim S + 2 = dim N                    (f0(N) = V0*P1, K-13 with equality)
  (4) dim K' + dim J30 = 3m = r - dim K'   (lower bound K-24 meets K' + Theta(J30))
  (5) |Y| = 2(r - 3m), |Omega| = 6m - r, |Y| + |Omega| = r, |Omega| > 0
  (6) dim K''|_Y = r - 3m = dim K'         (bijection K' -> K''|_Y in K-37)
  (7) dim N >= 2 (needed for min(2, dim N) = 2 in K-17), dim S >= 1
Integers only, no dependencies.  Usage: python3 zahlen.py [KMAX]
"""
import sys

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40


def residual_tuples(m, r):
    """Tuples allowed by K-19's inequalities (K-14 (i), K-15 (G), K-16, K-17, K-13)."""
    q = r - 4 * m                      # dim Q (K-14 (i))
    out = []
    if q < 0:
        return q, out
    for rkL in range(0, q + 1):        # rk L <= dim Q
        for rkH in range(0, m + 1):
            if 2 * m + rkH > rkL + 2 * q:          # (G), K-15
                continue
            dimN = m - rkH
            if rkL + min(2, dimN) > 2 * rkH:       # Lemma I, K-17
                continue
            Delta = 2 * rkH - rkL
            for dimS in range(0, dimN + 1):
                if dimN + rkL > dimS + 2 * rkH:    # Lemma H, K-16
                    continue
                if dimS > 0 and dimS + 2 > dimN:   # Lemma B on S-hat, f(S) inside f0(N)
                    continue
                out.append((rkL, rkH, dimN, Delta, dimS))
    return q, out


def main():
    print("k  m   r    dimQ cases tuple(rkL,rkH,dimN,Delta,dimS)  dimK' dimJ30 3N-S dimK''=3m |Y| |Om| ok")
    all_ok = True
    for k in range(1, KMAX + 1):
        m, r = 5 * k + 2, 24 * k + 10
        assert 5 * r == 24 * m + 2               # equality case of Yang's bound
        q, tup = residual_tuples(m, r)
        q57, tup57 = residual_tuples(m, r - 1)   # one below: must be empty
        ok = (len(tup) == 1 and len(tup57) == 0)
        if not ok:
            all_ok = False
            print(k, m, r, q, len(tup), tup, "r-1 cases:", len(tup57))
            continue
        rkL, rkH, dimN, Delta, dimS = tup[0]
        dimKp = r - 3 * m
        dimJ30 = 3 * m - dimKp
        target = 3 * m
        Y, Om = 2 * (r - target), 6 * m - r
        checks = [
            rkL == q,                                   # rk L = dim Q, so K' = J + a1J + a2J
            (rkL, rkH, dimN, Delta, dimS) == (4*k+2, 2*k+2, 3*k, 2, 3*k-2),
            3 * dimN - dimS == dimJ30,                  # (2)
            dimS + 2 == dimN,                           # (3)
            dimKp + dimJ30 == target == r - dimKp,      # (4)
            Y + Om == r and Om > 0 and Y == 18*k+8 and Om == 6*k+2,  # (5)
            r - target == dimKp,                        # (6)
            dimN >= 2 and dimS >= 1,                    # (7)
        ]
        ok = all(checks)
        all_ok &= ok
        print(f"{k:<2} {m:<3} {r:<4} {q:<4} {len(tup):<5} {str(tup[0]):<31} {dimKp:<5} {dimJ30:<6} "
              f"{3*dimN-dimS:<4} {target:<9} {Y:<3} {Om:<4} {ok}")
    print("all identities hold for k = 1 ..", KMAX, ":", all_ok)


if __name__ == "__main__":
    main()
