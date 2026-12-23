# Independent integer check for Part 1, check point 1.
# Not a copy of Dot's profiles.py: instead of the two summary inequalities
# (d>0 => m>=9k+2, d=0 => 2m>=19k+7g+6e) it enumerates the primitive budget
# variables of the coupling price (Opus review #1977, part E) and applies the
# underlying inequalities one by one.
#
# Variables: k=5m-r, g,d,e >= 0, s=0, q (Omega quotient), dO (d_Omega),
# uS = dim(S cap F^Omega), nu >= 0, rhoH = 3n - k_H.
# Constraints (all taken over from chatgpt-f2-kopplungspreis-44-9.md, checked in #1977):
#   n  = 3k+g+d+e,  h* = m-8k-2g-3d-3e >= 0,  dim S = 2m-k-g
#   q <= g+d,  0 <= dO <= d,  uS+nu <= d+q,  rhoH >= 3n-m (k_H <= m),
#   rhoH <= uS,  rhoH >= 0
#   (K+) : g=0 and rhoH>0  =>  rhoH < dO+q
#   zero defect: d=0 => 6n <= dim S
import sys
m = 19
hits = set()
for r in range(0, 5*m+1):
    k = 5*m - r
    if k < 1:
        continue
    for g in range(m+1):
        for d in range(m+1):
            for e in range(m+1):
                h = m - 8*k - 2*g - 3*d - 3*e
                if h < 0:
                    continue
                n = 3*k + g + d + e
                dimS = 2*m - k - g
                if d == 0 and 6*n > dimS:
                    continue
                ok = False
                for q in range(g+d+1):
                    for dO in range(d+1):
                        for uS in range(d+q+1):
                            for rho in range(max(0, 3*n-m), uS+1):
                                if g == 0 and rho > 0 and not rho < dO+q:
                                    continue
                                ok = True
                                break
                            if ok: break
                        if ok: break
                    if ok: break
                if ok:
                    hits.add((r, k, g, d, e, h, n, dimS))
low = sorted(x for x in hits if x[0] <= 93)
for row in low:
    print("surviving r<=93 (r,k,g,d,e,h*,n,dimS) =", row)
assert low == [(93, 2, 0, 0, 0, 3, 6, 36)], low
print("number of budget profiles surviving at r = 94 (k = 1, not excluded, as expected):",
      sum(1 for x in hits if x[0] == 94))
print("r <= 93 forces exactly (k,g,d,e,h*,n) = (2,0,0,0,3,6), dim S = 36")
# second view: which r are excluded at all (sanity: r=94 must survive somewhere)
print("dimension identities at the tight profile: 6n =", 6*6, "; dim J^3_0 = 3m - dim S =", 3*m-36,
      "; dim C = 3m =", 3*m, "; |Y| = r - |Omega| =", 93-21)
