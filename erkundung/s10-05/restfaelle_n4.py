#!/usr/bin/env python3
"""S10-05: residual cases of Yang's inequalities for <4,2,m> at length r = 6m + 1,
and the derived window for delta = dim K'' - 4m.

Integer arithmetic only, no external packages.
Usage: python3 erkundung/s10-05/restfaelle_n4.py

Invariants (Yang's normal form, n = 4, d = n - 1 = 3):
  q   = dim Q = r - 5m
  rho = max_gamma rk(sum gamma_i F_i)
  l   = rk L,  h = rk H
Conditions (each with its source in lean/prosa/yang_n4.md):
  (Q)    0 <= l <= q                       Lemma 4.1(iii), im L in Q
  (1)    d*m + h <= l + d*q                Lemma 10 (equation (1))
  (13)   2h >= d*rho + (d-2)*l             Lemma 13
  (11)   2h >= (d-1)*l                     Lemma 11 (11')
  (14)   rho >= d  (needs m >= d)          Lemma 14
  (8')   l >= d                            Lemma 8'
  (15a)  l <= d*rho                        Lemma 15(a)
  (15b)  l == d*rho  =>  rho == m and l == d*m     Lemma 15(b)
  (box)  0 <= rho <= m, 0 <= h <= min(3m, 3q)
Optional extra conditions (switch extra=True):
  (X1)   rho <= l      (X2)  h <= d*l
Derived (this file, see Section 2 of the report):
  delta_low  = q - l               (Theta bound:  dim K'' >= dim K' + dim J^4_0)
  delta_high = (4r - 23m) - h      (bound with Z_2, dim Z_2 = 3m - h)
  delta_low <= delta_high  is equivalent to (1).
"""


def cases(m, r, extra=False):
    d = 3
    q = r - 5 * m
    out = []
    for rho in range(0, m + 1):
        for l in range(0, q + 1):
            for h in range(0, min(3 * m, 3 * q) + 1):
                if d * m + h > l + d * q:
                    continue
                if 2 * h < d * rho + (d - 2) * l:
                    continue
                if 2 * h < (d - 1) * l:
                    continue
                if m >= d and rho < d:
                    continue
                if l < d:
                    continue
                if l > d * rho:
                    continue
                if l == d * rho and not (rho == m and l == d * m):
                    continue
                if extra and (rho > l or h > d * l):
                    continue
                out.append((rho, l, h))
    return out


def cases_closed_form(m, r):
    """Second, independent count: h-interval for fixed (rho, l) by hand-solved bounds."""
    d = 3
    q = r - 5 * m
    out = []
    for rho in range(max(d, 0) if m >= d else 0, m + 1):
        for l in range(d, min(q, d * rho) + 1):
            if l == d * rho and not (rho == m and l == d * m):
                continue
            lo = max(-(-(d * rho + (d - 2) * l) // 2), -(-((d - 1) * l) // 2), 0)
            hi = min(l + d * q - d * m, 3 * m, 3 * q)
            for h in range(lo, hi + 1):
                out.append((rho, l, h))
    return out


def lemma13prime_smax(m, rho, l, h):
    """Lemma 13': d*rho + 2s + (d-2)*l <= 2h, 0 <= s <= min(l, (d-1)(m-rho))."""
    d = 3
    s = (2 * h - d * rho - (d - 2) * l) // 2
    return max(-1, min(s, l, (d - 1) * (m - rho)))


def report(m, r):
    q = r - 5 * m
    a = cases(m, r)
    b = sorted(cases_closed_form(m, r))
    assert sorted(a) == b, (m, r, a, b)
    ax = cases(m, r, extra=True)
    print(f"<4,2,{m}> r={r}  dim K'={r - 4 * m}  q=dim Q={q}  cases={len(a)}  (with X1,X2: {len(ax)})")
    print("  rho  rkL  rkH  dimZ2=3m-rkH  2m-4  slack(1)  delta_low  delta_high  s_max  N!=0 forced")
    for (rho, l, h) in a:
        z2 = 3 * m - h
        slack = l + 3 * q - 3 * m - h
        dlo = max(0, q - l)
        dhi = 4 * r - 23 * m - h
        smax = lemma13prime_smax(m, rho, l, h)
        nforced = "yes" if (smax == 0 and rho < m) else "no"
        assert dhi - (q - l) == slack
        print(f"  {rho:3d}  {l:3d}  {h:3d}  {z2:12d}  {2 * m - 4:4d}  {slack:8d}  {dlo:9d}  {dhi:10d}  {smax:5d}  {nforced}")
    print()
    return a


if __name__ == "__main__":
    c4 = report(4, 25)
    assert c4 == [(3, 3, 6), (3, 4, 7), (3, 5, 7), (3, 5, 8)], c4
    c5 = report(5, 31)
    # one below Yang's bound must be empty (reproduces r >= 6m + 1)
    for m in range(1, 13):
        assert cases(m, 6 * m) == [], m
    print("self-test: r = 6m gives no case for m = 1..12")
    for m in range(4, 9):
        cs = cases(m, 6 * m + 1)
        print(f"m={m}: {len(cs)} cases at r=6m+1; with delta forced 0: "
              f"{[c for c in cs if 4 * (6 * m + 1) - 23 * m - c[2] == 0]}")
