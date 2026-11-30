"""S11-02: enumerate the residual cases for <3,2,5k+3>, r = 24k+15, and test the route via (K).

Only integer bookkeeping. Constraints (Lean names in YangBounds):
  q = r - 4m                         finrank_Kbar
  2m + h <= l + 2q                   ineq_G
  l <= q                             rank_L_le_q
  l + min(2, n) <= 2h                lemma_I
  n + l <= s + 2h                    lemma_H
  s > 0  ->  s + 2 <= n              restfall_Ssub_add_two_le
  n = m - h, 0 <= s <= n             rank-nullity for H, Ssub <= N
Derived (own computation):
  dK1  = r - 3m                      decomp_finrank_Kprime
  dJ30 = 3m - dim(J + a1 J + a2 J) = 2m - l
  dim K'' in [dK1 + dJ30, 3 dK1 + n - 3m]   inclusion K' (+) Theta(J30) <= K'', kpp_dim_bound_alg
Route: if dim K'' = dK1 + dJ30 is forced, (K) says s + 12m <= 4 dim K''; contradiction iff violated.
"""
import sys


def cases(k):
    m, r = 5 * k + 3, 24 * k + 15
    q = r - 4 * m
    out = []
    for h in range(m + 1):
        n = m - h
        for l in range(q + 1):
            if not (2 * m + h <= l + 2 * q and l + min(2, n) <= 2 * h):
                continue
            for s in range(n + 1):
                if n + l <= s + 2 * h and (s == 0 or s + 2 <= n):
                    out.append((l, h, n, s))
    return m, r, q, out


def route(k):
    m, r, q, cs = cases(k)
    dK1 = r - 3 * m
    rows = []
    for (l, h, n, s) in cs:
        dJ30 = 2 * m - l
        lo, hi = dK1 + dJ30, 3 * dK1 + n - 3 * m
        forced = lo == hi
        if lo > hi:
            verdict = "Widerspruch schon aus A/B"
        elif not forced:
            verdict = "Voraussetzung von (K) folgt nicht"
        elif s + 12 * m > 4 * lo:
            verdict = "Widerspruch"
        else:
            verdict = "kein Widerspruch"
        rows.append((l, h, n, s, dK1, dJ30, lo, hi, s + 12 * m, 4 * lo, verdict))
    return m, r, q, rows


if __name__ == "__main__":
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for k in range(kmax + 1):
        m, r, q, rows = route(k)
        print(f"k={k} m={m} r={r} q={q}")
        for row in rows:
            print("  rkL=%d rkH=%d dimN=%d dimV0=%d dimK'=%d dimJ30=%d dimK''in[%d,%d] "
                  "lhs(K)=%d rhs(K)=%d -> %s" % row)
