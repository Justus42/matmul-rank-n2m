# Independent recount of the profile filter for <4,2,10> at length 62 and 63.
# Written from the prose of erkundung/n2n/chatgpt-4210-laenge63.md, sections 2-3,
# not from the program in its section 5.
#
# Universe: integer tuples (rho,l,h,delta,s) together with an integer t, under
# definitional bounds only:
#   0<=s<=10, k=10-s, 0<=rho<=k, j=k-rho, 0<=delta<=2j, rho<=l<=dimQ,
#   0<=h<=min(3k,3l), 0<=t<=min(k,rho).
# Length r=60+e, dimK=20+e, dimQ=10+e, lambda=10+e-l, slack upsilon=3e+l-h.
# Every condition is a named predicate, so it can be switched off.
from collections import Counter, defaultdict
import sys

def pmin(s):                      # lower bound for the return span p_* (G9)
    return 0 if s == 0 else 3 if s == 1 else 5

VERONESE = (6, 10, 15, 0, 4)

def conditions(e):
    Q = 10 + e
    C = {}
    C['rho>=3']        = lambda r,l,h,d,s,t: r >= 3                                  # G5
    C['budget']        = lambda r,l,h,d,s,t: h <= l + 3*e                            # G4: 30+h<=l+3dimQ
    C['star']          = lambda r,l,h,d,s,t: h >= 2*r + d + t and l - r <= 2*t       # G6 (S_t)
    C['j<=2delta']     = lambda r,l,h,d,s,t: (10-s-r) <= 2*d                         # G6 (Zahl)
    C['delta<=bound']  = lambda r,l,h,d,s,t: d <= 2*e - 1                            # 3*delta<=6e, equality excluded
    C['B+1']           = lambda r,l,h,d,s,t: l <= 3*r - max(d, 10-s-r)              # G8
    C['B+2']           = lambda r,l,h,d,s,t: t <= r - max(0, 10-s-r-d)              # G8
    C['line']          = lambda r,l,h,d,s,t: d != 1 or t <= r - 1                    # G7
    C['imgline']       = lambda r,l,h,d,s,t: not (d == 1 and s >= 2) or l - r <= 2*r - 4   # G8
    C['k>=5']          = lambda r,l,h,d,s,t: s <= 5                                  # G9
    C['C+1']           = lambda r,l,h,d,s,t: 2*(l-r) <= 3*t + (10-s) - pmin(s)       # G10
    C['C+2']           = lambda r,l,h,d,s,t: pmin(s) <= 3*(10-s-t)                   # G8
    # (HK)+(Qshort): d<=1 so h<=4k-9; h=4k-9 forces d=1, which forces the Veronese profile.
    # At length 62 Astra excludes d>0 (G12); at 63 the Veronese profile is kept.
    C['HK']            = lambda r,l,h,d,s,t: h <= 4*(10-s) - 10 or (
                                   e == 3 and h == 4*(10-s) - 9 and (r,l,h,d,s) == VERONESE)
    return C

def universe(e):
    Q = 10 + e
    for s in range(11):
        k = 10 - s
        for r in range(k + 1):
            j = k - r
            for d in range(2*j + 1):
                for l in range(r, Q + 1):
                    for h in range(min(3*k, 3*l) + 1):
                        yield (r, l, h, d, s)

def survivors(e, on, U=None):
    C = conditions(e)
    preds = [C[c] for c in on]
    out = {}
    for P in (U if U is not None else universe(e)):
        r = P[0]; s = P[4]
        ts = [t for t in range(min(10 - s, r) + 1) if all(f(*P, t) for f in preds)]
        if ts:
            out[P] = ts
    return out

ALL = ['rho>=3','budget','star','j<=2delta','delta<=bound','B+1','B+2','line','imgline',
       'k>=5','C+1','C+2','HK']

# ---------------------------------------------------------------------------
# Additional tests of sections 2.3-3.4 on states (Delta, eta1, eta2, gamma), length 63.
def states(P, e=3):
    r,l,h,d,s = P
    ups = 3*e + l - h
    lam = 10 + e - l
    for D in range(ups + 1):
        for a in range(ups - D + 1):            # a = eta1
            b = ups - D - a                     # b = eta2
            if a > 3*l - h or b > 4*lam:        # capacities (2.3)
                continue
            for g in range(D + 1):
                yield (D, a, b, g)

def const_ok(P):
    # 2.4: constant product dual space: free return s<=2, strict root bound, Q20 at s=2
    r,l,h,d,s = P
    return s <= 2 and 30 - l < 3*(r - d) and (s != 2 or l >= 10)

def slice_ok(P, eps):
    # 2.5: exists q_Z, eps'<=eps with q_Z+eps'>=5, l-q_Z<=4rho-20+4eps', q_Z<=rho
    r,l,h,d,s = P
    return any(qz + ee >= 5 and l - qz <= 4*r - 20 + 4*ee
               for ee in range(eps + 1) for qz in range(0, r + 1))

def nonconst_delta1_ok(P):
    # 2.5: Delta=1, product dual not constant: constant two-slice with R_Z constant,
    # 5<=q_Z<=rho, 0<l-q_Z<=4rho-20
    r,l,h,d,s = P
    return any(5 <= qz <= r and 0 < l - qz <= 4*r - 20 for qz in range(r + 1))

def c_values(P):
    # 3.1: delta=1, j=1: 1<=c<=rho-ceil(q/2); for s>0 also ceil(q/2) < rho-c
    r,l,h,d,s = P
    q = l - r; hq = -(-q // 2)
    return [c for c in range(1, r + 1) if hq <= r - c and (s == 0 or hq < r - c)]

def why_out(P, st, e=3):
    r,l,h,d,s = P
    D, a, b, g = st
    k = 10 - s; j = k - r; q = l - r; hq = -(-q // 2)
    # 3.1 delta=1 consequences (profile level)
    if d == 1 and h > 3*r:
        return 'h<=3rho'
    if d == 1 and j == 1 and not c_values(P):
        return 'SL-invariance'
    # 2.4 Delta=0
    if D == 0 and not const_ok(P):
        return 'Delta0-const'
    # 2.5 Delta=1: constant (2.4 conditions) or nonconstant (PZ)
    if D == 1 and not (const_ok(P) or nonconst_delta1_ok(P)):
        return 'Delta1-PZ'
    # 2.5 Delta<=2: hull with eps<=Delta-gamma
    if D <= 2 and not slice_ok(P, D - g):
        return 'PZ+'
    if g == 0:
        # 2.5 stable D^vee: hull of the full product dual, E<=2Delta, strict root bound
        if not any((30 - l - E <= 0) or (30 - l - E < 3*(r + E)) for E in range(2*D + 1)):
            return 'hull-root'
        if D == 2 and l > 5*r - 16:
            if l > 3*r - 4:
                return 'KT'
            if l == 3*r - 4 and r in (4, 5):
                return 'KT-equality'
    # 2.2 Veronese profile, partial Astra transfer
    if P == VERONESE and (D <= 1 or (D == 2 and g == 0)):
        return 'Veronese-Astra'
    # 3.2-3.4 conductor criterion (K63)
    if a == 0 and b == 0 and d == 1 and (j == 2 or (j == 1 and c_values(P) == [1])):
        if h - 2*r - 1 == hq:
            kap = 3*r - h
            if kap <= 1 or (kap == 2 and r <= 6):
                return 'conductor'
    return None

def main():
    e2 = survivors(2, ALL)
    print('length 62: base filter', len(e2), sorted(Counter(6 + P[1] - P[2] for P in e2).items()))
    e3 = survivors(3, ALL)
    print('length 63: base filter', len(e3), sorted(Counter(9 + P[1] - P[2] for P in e3).items()))
    print('Veronese profile in base filter:', VERONESE in e3, 'admissible t', e3.get(VERONESE))

    rest = {}
    reasons = defaultdict(Counter)
    for P in e3:
        ok = [st for st in states(P) if why_out(P, st) is None]
        for st in states(P):
            w = why_out(P, st)
            if w:
                reasons[9 + P[1] - P[2]][w] += 1
        if ok:
            rest[P] = ok
    print('rest profiles', len(rest), 'rest states', sum(map(len, rest.values())))
    for v in range(6):
        rows = [P for P in e3 if 9 + P[1] - P[2] == v]
        rr = [P for P in rest if 9 + P[1] - P[2] == v]
        byD = Counter(D for P in rr for D in {st[0] for st in rest[P]})
        print(' slack', v, 'base', len(rows), 'rest', len(rr), 'states', sum(len(rest[P]) for P in rr),
              'by Delta', dict(sorted(byD.items())))
    cond = sorted({P for P in e3 for st in states(P) if why_out(P, st) == 'conductor'})
    print('conductor profiles', len(cond), cond)
    for P in cond:
        v = 9 + P[1] - P[2]
        print('   ', P, 'slack', v, 'in rest:', P in rest)
    print('Veronese rest states', rest.get(VERONESE))
    return e2, e3, rest

if __name__ == '__main__':
    main()
