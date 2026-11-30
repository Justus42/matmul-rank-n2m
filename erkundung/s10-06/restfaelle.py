#!/usr/bin/env python3
"""S10-06: residual cases of Yang's inequalities for <4,2,m> at length r,
and what the Z_2 bound says in each case.

Integers only, no dependencies.  Written for this task (S10-06); it does not
reuse erkundung/s3-01-restfaelle.py or s3-02-restfaelle.py.

Invariants of Yang's normal form (n = 4, d = 3), see lean/prosa/yang_n4.md:
  q   = dim Q = r - 5m
  rho = max_gamma rk(sum gamma_i F_i)
  l   = rk L
  h   = rk H
  s   = dim sum_i F_i(ker G) for a maximiser G (Lemma 13')
Conditions used (all for n = 4, m >= 3):
  (Q)    0 <= l <= q
  (2)    h - l <= 3 (r - 6m)
  (13)   2h >= 3 rho + l
  (11')  h >= l
  (14)   rho >= 3
  (8')   l >= 3
  (15a)  l <= 3 rho
  (15b)  l = 3 rho  =>  rho = m and l = 3m
  (box)  0 <= rho <= m, 0 <= h <= min(3m, 3q)
  (13')  3 rho + 2s + l <= 2h,  0 <= s <= min(l, 2(m - rho))
Derived quantities (section 2 of the report):
  dim Z_2 = 3m - h                                   (Z_2 = f_0(ker H))
  dim K'' in [max(4m, r - m - l), 4r - 19m - h]      (lower: K' + Theta(J_0);
                                                      upper: Z_2 bound)
  dim D  <= dmax, where 3d + (1 if d >= 1) <= 3m - h  (D^3 + Kos(D) in Z_2,
                                                      Lemma 9)
  dim D  >= m - rho if s = 0 is forced                (Lemma 13')
"""
import sys


def cases(m, r, extra=False):
    q = r - 5 * m
    out = []
    for rho in range(0, m + 1):
        for l in range(0, q + 1):
            for h in range(0, min(3 * m, 3 * q) + 1):
                if h - l > 3 * (r - 6 * m):
                    continue
                if 2 * h < 3 * rho + l:
                    continue
                if h < l:
                    continue
                if rho < 3 or l < 3:
                    continue
                if l > 3 * rho:
                    continue
                if l == 3 * rho and not (rho == m and l == 3 * m):
                    continue
                if extra and (rho > l or h > 3 * l):
                    continue
                smax = max(s for s in range(0, min(l, 2 * (m - rho)) + 1)
                           if 3 * rho + 2 * s + l <= 2 * h) if 3 * rho + l <= 2 * h else None
                out.append((rho, l, h, smax))
    return out


def derived(m, r, case):
    rho, l, h, smax = case
    dimKp = r - 4 * m
    z2 = 3 * m - h
    lo = max(4 * m, r - m - l)
    hi = 4 * r - 19 * m - h
    dmax = 0
    for d in range(1, m + 1):
        if 3 * d + 1 <= z2:
            dmax = d
    dmin = (m - rho) if smax == 0 else 0
    return dict(dimKp=dimKp, z2=z2, Kpp_lo=lo, Kpp_hi=hi,
                a_forced=(z2 <= 2 * m - 4), Kpp_4m_possible=(lo <= 4 * m <= hi),
                dmin=dmin, dmax=dmax, slack1=l + 3 * (r - 6 * m) - h)


def brute_cases(m, r):
    """Second count: plain enumeration of the box, all conditions as a list."""
    q = r - 5 * m
    res = []
    for rho in range(m + 1):
        for l in range(q + 1):
            for h in range(3 * m + 1):
                conds = [h <= 3 * q, h - l <= 3 * (r - 6 * m), 2 * h >= 3 * rho + l,
                         h >= l, rho >= 3, l >= 3, l <= 3 * rho,
                         (l != 3 * rho) or (rho == m and l == 3 * m)]
                if all(conds):
                    res.append((rho, l, h))
    return res


def report(m, r, extra=False):
    cs = cases(m, r, extra)
    assert [c[:3] for c in cs] == brute_cases(m, r) or extra, "two counts differ"
    print(f"<4,2,{m}> r={r}  dim K'={r-4*m}  dim Q={r-5*m}  4m={4*m}  2m-4={2*m-4}"
          f"  extra={'on' if extra else 'off'}  cases={len(cs)}")
    print("  nr rho  rkL  rkH s_max | dimZ2 (a)  dimK'' range   4m poss. | dim D range slack(1)")
    for i, c in enumerate(cs, 1):
        dv = derived(m, r, c)
        print(f"  {i:2d} {c[0]:3d} {c[1]:4d} {c[2]:4d} {c[3]:5d} | {dv['z2']:5d} "
              f"{'yes' if dv['a_forced'] else 'no ':3s}  [{dv['Kpp_lo']:2d}, {dv['Kpp_hi']:2d}]"
              f"       {'yes' if dv['Kpp_4m_possible'] else 'no ':3s}    | "
              f"[{dv['dmin']}, {dv['dmax']}]       {dv['slack1']}")
        # consistency: (a) <=> dim K'' range is exactly {4m}
        assert dv['a_forced'] == (dv['Kpp_lo'] == dv['Kpp_hi'] == 4 * m)
        assert dv['Kpp_lo'] <= dv['Kpp_hi']
    return cs


if __name__ == "__main__":
    extra = "--extra" in sys.argv
    c4 = report(4, 25, extra)
    print()
    c5 = report(5, 31, extra)
    print()
    # self tests
    assert [c[:3] for c in cases(4, 25)] == [(3, 3, 6), (3, 4, 7), (3, 5, 7), (3, 5, 8)]
    for m in range(4, 9):
        assert cases(m, 6 * m) == [], m          # Yang's Satz 2 (n = 4) reproduced
    for m in range(4, 9):
        cs = cases(m, 6 * m + 1)
        forced = [c for c in cs if derived(m, 6 * m + 1, c)["a_forced"]]
        print(f"m={m}: r=6m+1 cases={len(cs)}, (a) forced in {len(forced)}: "
              f"{[c[:3] for c in forced]}")
    print("self-tests passed")
