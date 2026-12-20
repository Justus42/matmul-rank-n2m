"""Inequalities of the descent for 8 <= m <= M_MAX, m+1 <= k <= K_MAX (Python 3.10+, stdlib).

Quantities (notation of codex-astra-a11-a12-f2.md, sections 3-5):
  r_c   rank of the colour-c endpoint tensors, r_c >= ceil(k/2), sum r_c <= 2m-1-3l
  w_c   right span of colour c, k <= 3 w_c - r_c, w_c <= r_c
  defect r_c - w_c <= floor((2 r_c - k)/3)
  e_c   local excess; e_c = 0 for defect <= 1, e_c <= 1 for defect 2
  b     dim of the relation kernel, b >= k - D + m - l, D = sum r_c + sum e_c
  S     sum of local column dimensions, 7b <= S <= 3k - D
"""
from itertools import combinations_with_replacement, product


def triples(m, k, l):
    lo = (k + 1) // 2
    return [t for t in combinations_with_replacement(range(lo, 2 * m), 3)
            if sum(t) <= 2 * m - 1 - 3 * l]


def defect(r, k):
    return (2 * r - k) // 3


def cases(m, k):
    """All (r-triple, l, e-vector, b, S-range) that survive the counting."""
    out = []
    for l in range(0, m):
        for t in triples(m, k, l):
            # e_c may be 1 only where the defect is exactly 2; defect >= 3 is flagged
            dmax = max(defect(r, k) for r in t)
            eopts = [(0, 1) if defect(r, k) == 2 else (0,) for r in t]
            for e in product(*eopts):
                D = sum(t) + sum(e)
                bmin = max(1, k - D + m - l)   # b >= 1: the A-data have a relation? see report
                for b in range(bmin, 8):
                    smin, smax = 7 * b, 3 * k - D
                    if smin <= smax:
                        out.append(dict(r=t, l=l, e=e, b=b, D=D, S=(smin, smax), dmax=dmax))
    return out


def min_rank_sum(d):
    ranks = [t for t in product(range(d + 1), repeat=7)
             if sum(2 ** (d - x) - 1 for x in t) <= 2 ** d - 1]
    return min(map(sum, ranks))


if __name__ == "__main__":
    for d in (1, 2, 3, 4):
        print("relation dimension", d, "minimum rank sum", min_rank_sum(d))
    for M, K in ((13, 14), (16, 17)):
        print(f"=== induction range 8 <= m <= {M}, m+1 <= k <= {K}")
        for m in range(8, M + 1):
            for k in range(m + 1, K + 1):
                ts = triples(m, k, 0)
                if not ts:
                    print(f"m={m} k={k}: no r-triple")
                    continue
                md = max(defect(t[-1], k) for t in ts)
                cs = cases(m, k)
                print(f"m={m} k={k}: r-triples {len(ts)}, max defect {md}, surviving cases {len(cs)}")
                for c in cs:
                    flag = " DEFECT>=3 (e_c unbounded by the section-3 argument)" if c['dmax'] >= 3 else ""
                    print("   ", c, flag)
