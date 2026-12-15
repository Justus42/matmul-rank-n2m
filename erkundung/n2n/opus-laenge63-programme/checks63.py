# Sensitivity and back-test checks for the length-63 filter (see filter63.py).
import sys
from collections import Counter, defaultdict
sys.path.insert(0, '.')
import filter63 as F

def slack(P, e): return 3*e + P[1] - P[2]

# 1. Which base conditions are load-bearing at length 63?
base = F.survivors(3, F.ALL)
print('base 63:', len(base))
for c in F.ALL:
    S = F.survivors(3, [x for x in F.ALL if x != c])
    extra = sorted(set(S) - set(base))
    print('  without %-13s %5d  (+%d)' % (c, len(S), len(extra)), extra[:4] if 0 < len(extra) <= 4 else '')
# delta=6 at all in the universe with every other condition?
S = F.survivors(3, [x for x in F.ALL if x != 'delta<=bound'])
print('  delta values without delta<=5:', sorted(Counter(P[3] for P in S).items()))
# h<=3l: drop it from the universe
def universe_no3l(e):
    Q = 10 + e
    for s in range(11):
        k = 10 - s
        for r in range(k + 1):
            for d in range(2*(k - r) + 1):
                for l in range(r, Q + 1):
                    for h in range(3*k + 1):
                        yield (r, l, h, d, s)
S = F.survivors(3, F.ALL, U=list(universe_no3l(3)))
print('  without h<=3l in universe:', len(S), sorted(set(S) - set(base)))
# Veronese exception
print('  Veronese profile only profile with h=4k-9:',
      [P for P in base if P[2] == 4*(10 - P[4]) - 9])

# 2. Conductor profiles: data of K63
print('\nK63 data (rho,l,h,delta,s): j, q, d0=h-2rho-1, ceil(q/2), d_M=15+rho, n=12-rho, kappa')
for P in [(3,3,7,1,5),(3,4,8,1,5),(4,5,10,1,4),(4,6,10,1,4),(4,7,11,1,4),(5,8,13,1,3),(5,9,13,1,3),
          (5,10,14,1,3),(5,10,14,1,4),(6,11,16,1,2),(6,12,16,1,2),(6,13,17,1,2),(6,13,17,1,3)]:
    r,l,h,d,s = P; j = 10-s-r; q = l-r
    print('  ', P, 'slack', slack(P,3), 'j', j, 'c', F.c_values(P) if j == 1 else '-', 'q', q,
          'd0', h-2*r-1, 'ceil', -(-q//2), 'd_M', 15+r, 'n', 12-r, 'kappa', 3*r-h)

# 3. Profiles removed completely, and the tests each removal depends on
rest = {}
for P in base:
    ok = [st for st in F.states(P) if F.why_out(P, st) is None]
    if ok: rest[P] = ok
gone = [P for P in base if P not in rest]
print('\nremoved profiles', len(gone))
# a test is decisive for P if switching it off alone revives P
TESTS = ['h<=3rho','SL-invariance','Delta0-const','Delta1-PZ','PZ+','hull-root','KT','KT-equality',
         'Veronese-Astra','conductor']
nostates = sum(1 for P in gone if not list(F.states(P)))
def why_without(P, st, off):
    # re-evaluate skipping tests in 'off' (by evaluating tests in order manually)
    r,l,h,d,s = P; D,a,b,g = st; k=10-s; j=k-r; q=l-r; hq=-(-q//2)
    if 'h<=3rho' not in off and d==1 and h>3*r: return 'h<=3rho'
    if 'SL-invariance' not in off and d==1 and j==1 and not F.c_values(P): return 'SL-invariance'
    if 'Delta0-const' not in off and D==0 and not F.const_ok(P): return 'Delta0-const'
    if 'Delta1-PZ' not in off and D==1 and not (F.const_ok(P) or F.nonconst_delta1_ok(P)): return 'Delta1-PZ'
    if 'PZ+' not in off and D<=2 and not F.slice_ok(P, D-g): return 'PZ+'
    if g==0:
        if 'hull-root' not in off and not any((30-l-E<=0) or (30-l-E<3*(r+E)) for E in range(2*D+1)): return 'hull-root'
        if D==2 and l>5*r-16:
            if 'KT' not in off and l>3*r-4: return 'KT'
            if 'KT-equality' not in off and l==3*r-4 and r in (4,5): return 'KT-equality'
    if 'Veronese-Astra' not in off and P==F.VERONESE and (D<=1 or (D==2 and g==0)): return 'Veronese-Astra'
    if 'conductor' not in off and a==0 and b==0 and d==1 and (j==2 or (j==1 and F.c_values(P)==[1])) and h-2*r-1==hq:
        kap=3*r-h
        if kap<=1 or (kap==2 and r<=6): return 'conductor'
    return None
for T in TESTS:
    rev = [P for P in gone if any(why_without(P, st, {T}) is None for st in F.states(P))]
    print('  switching off %-15s revives %4d profiles' % (T, len(rev)), dict(Counter(slack(P,3) for P in rev)) if rev else '')
    if T in ('KT', 'KT-equality', 'h<=3rho'): print('     ', rev)
print('  profiles with no admissible defect split:', nostates)

# 4. Back-test at length 62: same state tests, capacities with lambda=12-l, slack 6+l-h
def states62(P):
    r,l,h,d,s = P; ups = 6+l-h; lam = 12-l
    for D in range(ups+1):
        for a in range(ups-D+1):
            b = ups-D-a
            if a > 3*l-h or b > 4*lam: continue
            for g in range(D+1): yield (D,a,b,g)
b62 = F.survivors(2, F.ALL)
print('\nback-test at length 62 (base 238):')
for off in [set(), {'conductor'}]:
    res = {}
    for P in b62:
        ok = [st for st in states62(P) if why_without(P, st, off) is None]
        if ok: res[P] = ok
    for v in range(3):
        rr = sorted(P for P in res if slack(P,2) == v)
        print('  off=%s slack %d: %d' % (sorted(off), v, len(rr)),
              [(P, sorted({st[0] for st in res[P]}), sorted({st[3] for st in res[P]})) for P in rr] if len(rr) <= 8 else '')

# 5. Switch off groups of tests together (double coverage)
def count(off):
    prof = 0; sts = 0
    for P in base:
        ok = [st for st in F.states(P) if why_without(P, st, off) is None]
        prof += bool(ok); sts += len(ok)
    return prof, sts
print('\ngroups switched off -> (rest profiles, rest states):')
for off in [set(), {'SL-invariance','hull-root','Veronese-Astra','conductor'},
            {'conductor'}, {'Veronese-Astra'}, {'SL-invariance'}, {'hull-root'},
            {'KT','KT-equality'}, {'h<=3rho','SL-invariance'}]:
    print('  ', sorted(off), count(off))
