# Profile filter for <4,2,m> at length 6m+2 (e = 2), for general m.
# Written from the chain G1-G22 (erkundung/n2n/opus-kette-4210-63.md) and the sources it names,
# with every constant that depends on m written as a function of m. The template is
# erkundung/n2n/opus-laenge63-programme/filter63.py (m = 10).
#
# Universe (definitions only): 0<=s<=m, k=m-s, 0<=rho<=k, j=k-rho, 0<=delta<=2j,
#   rho<=l<=dimQ=m+e, 0<=h<=min(3k,3l), and an integer t with 0<=t<=min(k,rho).
# Slack upsilon = 3e+l-h.  States (Delta, eta1, eta2, gamma) with Delta+eta1+eta2 = upsilon,
#   eta1<=3l-h, eta2<=4*lambda, lambda = m+e-l, 0<=gamma<=Delta.
from collections import Counter
import sys

E = 2                                  # length 6m+e

def pmin(s):                           # lower bound for the return span p_* (G9)
    return 0 if s == 0 else 3 if s == 1 else 5

def hk_bound(m, k, s, variant):
    # (HK) s-d <= 3k-h, i.e. h <= 4k-m+d.  (Qshort) d>0 => d <= m-9.
    # m <= 9: d = 0 is forced.  m = 10: d = 0 by G11/G12 (bridge + Astra).
    # m >= 11: variant 'D0=0' assumes a transfer of G11/G12; variant 'raw' only uses d <= min(s, m-9).
    # variant 'none' drops (HK) altogether (trend check, any m).
    if variant == 'none':
        return 3*k
    if m <= 10 or variant == 'D0=0':
        return 4*k - m
    return 4*k - m + min(s, m - 9)

def conditions(m, variant):
    C = {}
    C['rho>=3']       = lambda r,l,h,d,s,t: r >= 3                                   # G5
    C['budget']       = lambda r,l,h,d,s,t: h <= l + 3*E                             # G4: 3m+h <= l+3dimQ
    C['star']         = lambda r,l,h,d,s,t: h >= 2*r + d + t and l - r <= 2*t        # G6 (S_t)
    C['j<=2delta']    = lambda r,l,h,d,s,t: (m-s-r) <= 2*d                           # G6 (Zahl)
    C['delta<=3']     = lambda r,l,h,d,s,t: d <= 2*E - 1                             # G8
    C['B+1']          = lambda r,l,h,d,s,t: l <= 3*r - max(d, m-s-r)                 # G8
    C['B+2']          = lambda r,l,h,d,s,t: t <= r - max(0, m-s-r-d)                 # G8
    C['line']         = lambda r,l,h,d,s,t: d != 1 or t <= r - 1                     # G7
    C['imgline']      = lambda r,l,h,d,s,t: not (d == 1 and s >= 2) or l - r <= 2*r - 4   # G8
    C['K5']           = lambda r,l,h,d,s,t: s <= 1 or s <= m - 5                     # G9 (K5)
    C['C+1']          = lambda r,l,h,d,s,t: 2*(l-r) <= 3*t + (m-s) - pmin(s)         # G10
    C['C+2']          = lambda r,l,h,d,s,t: pmin(s) <= 3*(m-s-t)                     # G8
    C['HK']           = lambda r,l,h,d,s,t: h <= hk_bound(m, m-s, s, variant)        # G11-G13
    return C

ALL = ['rho>=3','budget','star','j<=2delta','delta<=3','B+1','B+2','line','imgline','K5','C+1','C+2','HK']

def universe(m):
    Q = m + E
    for s in range(m + 1):
        k = m - s
        for r in range(k + 1):
            j = k - r
            for d in range(2*j + 1):
                for l in range(r, Q + 1):
                    for h in range(min(3*k, 3*l) + 1):
                        yield (r, l, h, d, s)

def survivors(m, on, variant='D0=0'):
    C = conditions(m, variant)
    preds = [C[c] for c in on]
    out = {}
    for P in universe(m):
        r, s = P[0], P[4]
        ts = [t for t in range(min(m - s, r) + 1) if all(f(*P, t) for f in preds)]
        if ts:
            out[P] = ts
    return out

def base_fast(m, variant='D0=0'):
    # same set as survivors(m, ALL, variant), with the loops cut by the conditions
    out = {}
    for s in range(0, m + 1):
        if s >= 2 and s > m - 5:
            continue
        k = m - s; p = pmin(s)
        for r in range(3, k + 1):
            j = k - r
            for d in range(0, 2*E):
                if not (d <= 2*j and j <= 2*d):
                    continue
                for l in range(r, min(m + E, 3*r - max(d, j)) + 1):
                    q = l - r
                    if d == 1 and s >= 2 and q > 2*r - 4:
                        continue
                    for h in range(2*r + d, min(3*k, 3*l, l + 3*E, hk_bound(m, k, s, variant)) + 1):
                        ts = [t for t in range(min(k, r - max(0, j - d)) + 1)
                              if q <= 2*t and h >= 2*r + d + t and 2*q <= 3*t + k - p
                              and p <= 3*(k - t) and (d != 1 or t <= r - 1)]
                        if ts:
                            out[(r, l, h, d, s)] = ts
    return out

def original_m10():
    # the script of erkundung/n2n/chatgpt-moonshot-4210.md section 5, unchanged
    P = []
    for rho in range(3, 9):
        for delta in range(4):
            for k in range(5, 11):
                s = 10-k; j = k-rho; p = 5 if s >= 2 else 3 if s == 1 else 0
                if not (delta <= 2*j and j <= 2*delta): continue
                for l in range(rho, min(12, 3*rho-max(delta, j))+1):
                    q = l-rho
                    if delta == 1 and s >= 2 and q > 2*rho-4: continue
                    for h in range(2*rho+delta, min(l+6, 3*k, 4*k-10)+1):
                        ts = [t for t in range(rho-max(0, j-delta)+1) if q <= 2*t and h >= 2*rho+delta+t
                              and 2*q <= 3*t+k-p and p <= 3*(k-t) and (delta != 1 or t <= rho-1)]
                        if ts: P.append((rho, l, h, delta, s))
    return P

def slack(P):
    return 3*E + P[1] - P[2]

# ---------------------------------------------------------------------------------------------
# State tests, constants written as functions of m (report section 1).
def states(m, P):
    r, l, h, d, s = P
    ups = slack(P); lam = m + E - l
    for D in range(ups + 1):
        for a in range(ups - D + 1):
            b = ups - D - a
            if a > 3*l - h or b > 4*lam:
                continue
            for g in range(D + 1):
                yield (D, a, b, g)

def ceil_half(x):
    return -(-x // 2)

def const_ok(m, P):
    # G17 Ansatz 1 / KON: free return 4s <= m (FR), strict root bound 3m-l < 3(rho-delta) (STR),
    # Q20 at s = 2: 20 <= dim P = m+l.
    r, l, h, d, s = P
    return 4*s <= m and 3*m - l < 3*(r - d) and (s != 2 or m + l >= 20)

def nonconst_delta1_ok(m, P):
    # G18 (PZ): constant two-slice Z, q_Z = dim R_Z - m, 2(m-q_Z) <= m, q_Z <= rho, 0 < l-q_Z <= 4rho-2m
    r, l, h, d, s = P
    return any(ceil_half(m) <= qz <= r and 0 < l - qz <= 4*r - 2*m for qz in range(r + 1))

def slice_ok(m, P, eps):
    # G20 (PZ+): q_Z+eps' >= ceil(m/2), l-q_Z <= 4rho-2m+4eps', q_Z <= rho, eps' <= eps
    r, l, h, d, s = P
    return any(qz + ee >= ceil_half(m) and l - qz <= 4*r - 2*m + 4*ee
               for ee in range(eps + 1) for qz in range(r + 1))

def c_values(P):
    # G22 (SL) at delta = 1, j = 1: 1 <= c <= rho-ceil(q/2); for s > 0 also ceil(q/2) < rho-c
    r, l, h, d, s = P
    hq = ceil_half(l - r)
    return [c for c in range(1, r + 1) if hq <= r - c and (s == 0 or hq < r - c)]

def kt_equality_closed(m, r):
    # G21 equality l = 3rho-4: (RECT) and (ESS) close e_E = d = rho-2; (E-BUD) gives d <= e_E <= 2d+8-m.
    # So closed if 2d+8-m <= d, i.e. rho <= m-6; at m = 10, rho = 5 the 7/6 argument of rest14 2.5.
    return r <= m - 6 or (m == 10 and r == 5)

TESTS = ['h<=3rho', 'SL-invariance', 'Delta0-const', 'Delta1-PZ', 'PZ+', 'hull-root', 'KT',
         'KT-equality', 'conductor']

def why_out(m, P, st, off=()):
    r, l, h, d, s = P
    D, a, b, g = st
    k = m - s; j = k - r; q = l - r; hq = ceil_half(q)
    if 'h<=3rho' not in off and d == 1 and h > 3*r:
        return 'h<=3rho'                                    # G22 (KL/SL), length-free
    if 'SL-invariance' not in off and d == 1 and j == 1 and not c_values(P):
        return 'SL-invariance'
    if 'Delta0-const' not in off and D == 0 and not const_ok(m, P):
        return 'Delta0-const'                               # G17 Ansatz 1, G20 section 2
    if 'Delta1-PZ' not in off and D == 1 and not (const_ok(m, P) or nonconst_delta1_ok(m, P)):
        return 'Delta1-PZ'                                  # G16, G18
    if 'PZ+' not in off and D <= 2 and not slice_ok(m, P, D - g):
        return 'PZ+'                                        # G20
    if g == 0:
        if 'hull-root' not in off and not any((3*m - l - Ee <= 0) or (3*m - l - Ee < 3*(r + Ee))
                                              for Ee in range(2*D + 1)):
            return 'hull-root'                              # G20 (RH) on the hull of the full dual
        if D == 2 and l > 5*r - 2*m + 4:
            if 'KT' not in off and l > 3*r - 4:
                return 'KT'                                 # G21 (CROSS), (KT)
            if 'KT-equality' not in off and l == 3*r - 4 and kt_equality_closed(m, r):
                return 'KT-equality'                        # G21 (RECT), (E-BUD), (ESS)
    if 'conductor' not in off and a == 0 and b == 0 and d == 1 and (j == 2 or (j == 1 and c_values(P) == [1])):
        if h - 2*r - 1 == hq:                               # (R3*)
            kap = 3*r - h
            if kap <= 1 or (kap == 2 and r <= m - 4):
                return 'conductor'                          # G22 / K-criterion, n = m+2-rho
    return None

def rest_of(m, base, off=()):
    rest = {}
    for P in base:
        ok = [st for st in states(m, P) if why_out(m, P, st, off) is None]
        if ok:
            rest[P] = ok
    return rest

def by_slack(profiles):
    c = Counter(slack(P) for P in profiles)
    return [c.get(v, 0) for v in range(max(c) + 1)] if c else []

def main(ms):
    o = sorted(original_m10())
    b10 = base_fast(10)
    full10 = survivors(10, ALL)
    print('m=10 control: original script', len(o), 'fast filter', len(b10), 'universe filter', len(full10),
          'all equal', set(o) == set(b10) == set(full10), 'slack', by_slack(b10))
    for m in ms:
        for variant in (['D0=0', 'raw'] if m >= 11 else ['D0=0']):
            base = base_fast(m, variant)
            rest = rest_of(m, base)
            print(f'm={m:2d} {variant:5s} 6m+2={6*m+2:3d} base {len(base):4d} slack {by_slack(base)}'
                  f'  rest {len(rest):4d} slack {by_slack(rest)}'
                  f'  states {sum(map(len, rest.values()))}')
    return

def trend(m_from, m_to):
    # without (HK): maximal slack, and the rest with PZ+ as the only state test
    only_pz = tuple(t for t in TESTS if t != 'PZ+')
    worst = []
    for m in range(m_from, m_to + 1):
        base = base_fast(m, 'none')
        ups = max(slack(P) for P in base) if base else None
        r_all = len(rest_of(m, base))
        r_pz = len(rest_of(m, base, off=only_pz))
        worst.append((m, len(base), ups, r_all, r_pz))
    for row in worst:
        if row[0] <= 22 or row[2] != 2 or row[3] or row[4]:
            print('  m=%d without HK: base %d, max slack %s, rest (all tests) %d, rest (PZ+ only) %d' % row)
    print('  m=%d..%d without HK: max slack <= 2 throughout: %s; rest (PZ+ only) empty for all m >= 17: %s'
          % (m_from, m_to, all(r[2] is not None and r[2] <= 2 for r in worst if r[0] >= 8),
             all(r[4] == 0 for r in worst if r[0] >= 17)))

if __name__ == '__main__':
    if sys.argv[1:2] == ['trend']:
        trend(int(sys.argv[2]), int(sys.argv[3]))
    else:
        ms = [int(x) for x in sys.argv[1:]] or list(range(6, 15))
        main(ms)
