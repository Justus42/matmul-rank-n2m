#!/usr/bin/env python3
"""S7-01, auxiliary computation 1 (exploration only, proves nothing).

For <3,2,m> and length r, enumerate all integer tuples (rkL, rkH, dimS) that
satisfy exactly the inequalities used in the proof of G-01 (K-19):

  q      = dim Q = r - 4m >= 0                      (K-14 (i))
  0 <= rkL <= min(q, 2m), 0 <= rkH <= m             (trivial)
  dimN   = m - rkH                                  (definition)
  (G)    2m + rkH <= rkL + 2q                       (K-15)
  Delta  = 2 rkH - rkL >= min(2, dimN)              (K-17, Lemma I)
  dimS  >= dimN - Delta, 0 <= dimS <= dimN          (K-16, Lemma H)
  dimS > 0  =>  dimS + 2 <= dimN                    (K-13 with X = S-hat)

Output per (m, r): the number of tuples, whether rkL = q is forced, and the
list of tuples. Pure integers, no dependencies.
Usage: python3 restfaelle_allgemein.py
"""


def cases(m, r):
    q = r - 4 * m
    if q < 0:
        return None
    out = []
    for rkL in range(0, min(q, 2 * m) + 1):
        for rkH in range(0, m + 1):
            dimN = m - rkH
            if 2 * m + rkH > rkL + 2 * q:
                continue
            delta = 2 * rkH - rkL
            if delta < min(2, dimN):
                continue
            for dimS in range(max(0, dimN - delta), dimN + 1):
                if dimS > 0 and dimS + 2 > dimN:
                    continue
                out.append((rkL, rkH, dimN, delta, dimS))
    return out


def rmin(m):
    # smallest r with 24m + 2 <= 5r (Yang, n = 3)
    return -(-(24 * m + 2) // 5)


def main():
    print("m  r   q  #cases  rkL=q forced  cases (rkL, rkH, dimN, Delta, dimS)")
    for m in range(3, 13):
        for r in sorted({rmin(m), rmin(m) + 1, 5 * m}):
            cs = cases(m, r)
            if cs is None:
                print(f"{m:<2} {r:<3} q<0")
                continue
            q = r - 4 * m
            forced = bool(cs) and all(c[0] == q for c in cs)
            shown = cs if len(cs) <= 6 else cs[:6] + ["..."]
            print(f"{m:<2} {r:<3} {q:<2} {len(cs):<7} {str(forced):<13} {shown}")
    # below Yang's bound the list must be empty
    for m in range(3, 13):
        assert cases(m, rmin(m) - 1) in (None, []), m
    print("check: no case below ceil((24m+2)/5) for m = 3..12")


if __name__ == "__main__":
    main()
