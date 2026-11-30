#!/usr/bin/env python3
"""S11-03: residual cases of Yang's inequalities for <3,2,m> at length r = ceil((24m+2)/5),
and whether the theorem (K) closes them.  Pure integer enumeration, no field arithmetic.

Variables (all for a scaled algorithm with (SN2)):
  q  = dim Q = r - 4m                (finrank_Kbar)
  l  = rk L, h = rk H, n = dim N = m - h, s = dim S^ = dim V_0
Constraints (Lean, lean/YangBounds/YangN3Teil3.lean and K327Restfall.lean):
  (I1) l <= q                         rank_L_le_q
  (I2) 2m + h <= l + 2q               ineq_G
  (I3) l + min(2, n) <= 2h            lemma_I
  (I4) n + l <= s + 2h                lemma_H
  (I5) s != 0  ->  s + 2 <= n         restfall_Ssub_add_two_le
  plus 0 <= s <= n (S^ <= N), 0 <= h <= m, 0 <= l.
Derived (see the report for which step is Lean and which is own computation):
  dim K'   = r - 3m
  dim J3_0 = 2m - l
  lower bound for dim K'' : dim K' + dim J3_0 = r - m - l
  upper bound for dim K'' (star): 3 dim K' + n - 3m = 3r - 12m + n
(K): if dim K'' = dim K' + dim J3_0 then s + 12m <= 4 dim K''.
"""
import sys


def ceil_div(a, b):
    return -(-a // b)


def cases(m, r):
    q = r - 4 * m
    out = []
    if q < 0:
        return out
    for l in range(0, q + 1):
        for h in range(0, m + 1):
            n = m - h
            if not (2 * m + h <= l + 2 * q):
                continue
            if not (l + min(2, n) <= 2 * h):
                continue
            for s in range(0, n + 1):
                if not (n + l <= s + 2 * h):
                    continue
                if s != 0 and not (s + 2 <= n):
                    continue
                out.append((l, h, n, s))
    return out


def judge(m, r, c):
    l, h, n, s = c
    kp = r - 3 * m
    j30 = 2 * m - l
    low = kp + j30
    up = min(3 * kp + n - 3 * m, r)
    if low > up:
        verdict = "star"          # excluded by (star) + Theta bound alone
    elif low == up:
        verdict = "K" if s + 12 * m > 4 * low else "open-K-no"   # (K) applies
    else:
        # (K) applies only in the subcase dim K'' = low
        verdict = "open-sub" if s + 12 * m > 4 * low else "open"
    return dict(l=l, h=h, n=n, s=s, kp=kp, j30=j30, low=low, up=up,
                K_lhs=s + 12 * m, K_rhs=4 * low, verdict=verdict)


def main():
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for m in range(2, mmax + 1):
        r = ceil_div(24 * m + 2, 5)
        cs = cases(m, r)
        print(f"m={m} (m mod 5 = {m % 5}, k={m // 5}) r={r} slack 5r-(24m+2)={5 * r - 24 * m - 2} q={r - 4 * m} cases={len(cs)}")
        for c in cs:
            d = judge(m, r, c)
            print("   rkL={l} rkH={h} dimN={n} dimV0={s} | dimK'={kp} dimJ30={j30} | "
                  "dimK'' in [{low},{up}] | (K): {K_lhs} <= {K_rhs}? -> {verdict}".format(**d))


if __name__ == "__main__":
    main()
