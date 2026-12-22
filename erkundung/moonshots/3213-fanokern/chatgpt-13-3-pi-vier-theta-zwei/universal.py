from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from contract_filter import *
from itertools import product

# Exact label/key capacity in the binary low-budget branch (distinct points).
P,Q,S=1,2,4
def point(t):
    return (P if t&1 else 0)^(Q if t&2 else 0)
mx=0;hist=Counter()
# K-labelled individual packet representatives in each colour use disjoint label supports.
# For the cheap colour, require at least one K-packet; the others need not have any.
for cheap in range(3):
    for K in product(range(4),repeat=3):
        if not K[cheap] or any(K[a]&K[b] for a in range(3) for b in range(a)):continue
        def places(c,t):
            if not t:return set(range(1,8))
            z=set()
            if t!=3 or K[c]==3:z.add(point(t))
            if c==cheap and K[c]&t==t:z.add(point(t)^S)
            return z
        cnt=0
        for a,b in product(range(4),repeat=2):
            if not(a or b):continue
            for x in places(0,a):
                for y in places(1,b):
                    if x!=y and x^y in places(2,a^b):cnt+=1
        hist[cnt]+=1;mx=max(mx,cnt)
assert mx==6
print('Binary low-budget label models:',sorted(hist.items()), 'maximum',mx)

# Universal contraction: all transverse pairs set to zero means no transverse
# restriction (largest permissible set of keys).
m=0
for eq in (0,1):
    for name,*_ in models():
        g1,g2=gammas(name)
        counts=Counter()
        for d0,d1 in ds(g1,g2):
            T=tables(eq,name,d0,d1,(0,0,0))
            if T:
                rr=rk([g1,g2,d0,d1])
                counts[rr]+=1
                m=max(m,rr)
        print('Universal',eq,name,sorted(counts.items()))
assert m==2
print('Maximum binary coefficient span of admissible skew models:',m)

# The two (5,8,8) rows: same width signature, first-colour demand six.
R=[]
for ks in product(range(5),repeat=3):
    if ks[0]!=4:continue
    for d0,d1 in ds(1,1):
        T=tables(False,'equal',d0,d1,ks)
        if T and T[0]>=8 and T[1][0]>=6:
            R.append((ks,d0,d1))
assert R and all(d0 in (0,1) and d1 in (0,1) for _,d0,d1 in R)
print('Smallest equal-model candidates:',len(R),'transverse patterns',sorted({ks for ks,_,_ in R}))
print('Both remaining normal coefficients binary multiples of gamma.')
