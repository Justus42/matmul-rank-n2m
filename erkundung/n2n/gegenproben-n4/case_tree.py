#!/usr/bin/env python3
"""Mechanical enumeration of the numerical case tree for <4,2,m>, m = 6..9.

Outside the stages, unverified, no status.

Companion to erkundung/n2n/chatgpt-n4-beweisfassung.md, sections 5 and 6.
For every m the script lists all integer tuples (rho, delta, s, l, t, h) that
satisfy the basic constraints of sections 2 and 4 and assigns each tuple to the
named branch of the write-up that excludes it. A tuple that no branch excludes
is printed as OPEN. The script only checks that the arithmetic of the case
distinction is exhaustive; it does not check the lemmas behind the branches.

Usage:  python3 case_tree.py
Exit code 0 if no tuple stays open, 1 otherwise. Standard library only.
"""
import sys
from collections import Counter
from math import ceil


def basic_tuples(m):
    """All integer profiles allowed by the constraints that hold unconditionally.

    r = 6m + 1, dim Q = m + 1, dim U = m - s, dim N_U = dim U - rho.
      3 <= rho <= l <= m + 1                    (section 2.2)
      0 <= dim N_U <= 2 delta, and delta = 0 exactly if N_U = 0   (Zahl)
      q = l - rho,  ceil(q / 2) <= t <= rho     (section 2.2, section 4.1)
      2 rho + delta + t <= h <= l + 3           ((S_t) and Yang's (1))
      h <= 3 dim U                              (H~ is defined on U^3)
    """
    for rho in range(3, m + 2):
        for delta in range(0, rho + 1):
            for s in range(0, m + 1):
                dim_u = m - s
                n_u = dim_u - rho
                if n_u < 0 or n_u > 2 * delta:
                    continue
                if (delta == 0) != (n_u == 0):
                    continue
                for l in range(rho, m + 2):
                    q = l - rho
                    for t in range(ceil(q / 2), rho + 1):
                        for h in range(2 * rho + delta + t, l + 3 + 1):
                            if h > 3 * dim_u:
                                continue
                            yield dict(m=m, rho=rho, delta=delta, s=s, l=l, q=q, t=t, h=h,
                                       dim_u=dim_u, n_u=n_u)


def excluding_branch(c):
    """Name of the branch of the write-up that excludes profile c, or None."""
    m, rho, delta, s = c['m'], c['rho'], c['delta'], c['s']
    l, q, t, h, dim_u, n_u = c['l'], c['q'], c['t'], c['h'], c['dim_u'], c['n_u']

    # (BS), section 4.1: q <= 2 rho - delta. Together with (Zahl) this gives delta <= 2.
    if q > 2 * rho - delta:
        return '4.1 (BS)'
    if delta >= 3:
        raise AssertionError('delta >= 3 survived (BS): %r' % c)

    # (K5), section 3.4: s >= 2 implies s <= m - 5.
    if s >= 2 and s > m - 5:
        return '3.4 (K5)'

    # Lower bound for the inner kernel from (HK), section 3.5; (Qshort) needs d + 9 <= m.
    d_min = s - (3 * dim_u - h)

    if s >= 2 and s == m - 5:
        if delta == 0:                                   # section 5.1
            if m == 9 and d_min >= 1:
                return '5.1 m=9 (HK)+(Qshort)'
            if m == 8 and (l, h, t, q) == (9, 12, 2, 4):
                return '5.1 m=8 common kernel'
            return None
        if 2 * q > 3 * t:                                # section 5.2, (SS) with e = 0
            return '5.2 (SS)'
        if delta == 1 and n_u == 2 and t > rho - 1:
            return '5.2 (Tline)'
        if (rho, delta) == (4, 1):
            if l > m + 1:
                return '5.2 (4,1) l <= m+1'
            if d_min >= 1 and d_min + 9 > m:
                return '5.2 (4,1) (HK)+(Qshort)'
            return None
        if (rho, delta) == (3, 1) and (t, q) == (2, 3):
            return '5.2 (3,1) (Inv)'
        return None

    if s >= 2 and s == m - 6:                            # section 5.3, (SS6) with e = 1
        if 2 * q > 3 * t + 1:
            return '5.3 (SS6)'
        if delta == 1 and n_u == 2 and t > rho - 1:
            return '5.3 (Tline)'
        if (rho, delta) == (3, 2) and q >= 5:
            return '5.3 (3,2) rk C_i <= 2'
        if (rho, delta) == (4, 1) and t == 3 and q >= 5:
            return '5.3 (4,1) (Inv)'
        return None

    if delta == 2:                                       # section 5.4
        return '5.4 (D1)'

    if s == 1 and delta == 1 and n_u == 2:               # sections 6.1 and 6.2
        if t > rho - 1:
            return '6 (Tline)'
        if m == 6 and rho == 3:
            if (l, h, t) == (5, 8, 1):
                return '6.1 profile (3,5,8,1)'
            if l in (6, 7) and q >= 3:
                return '6.1 (Inv)+(Qmin)'
        if m == 7 and (rho, l, h, t) == (4, 8, 11, 2):
            return '6.2 (SI)+(Qmin)'
        return None

    return None


def main():
    total_open = 0
    for m in (6, 7, 8, 9):
        counts = Counter()
        open_cases = []
        for c in basic_tuples(m):
            branch = excluding_branch(c)
            if branch is None:
                open_cases.append(c)
            else:
                counts[branch] += 1
        print('m = %d: %d profiles, %d open' % (m, sum(counts.values()) + len(open_cases), len(open_cases)))
        for branch in sorted(counts):
            print('    %-28s %3d' % (branch, counts[branch]))
        for c in open_cases:
            print('    OPEN', c)
        total_open += len(open_cases)
    print('open profiles in total:', total_open)
    return 0 if total_open == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
