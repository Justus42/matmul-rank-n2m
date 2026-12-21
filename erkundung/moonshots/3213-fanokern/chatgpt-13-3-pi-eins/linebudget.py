"""Whole-line right quotients: budgets necessary for the universal kappa=11 row."""
from itertools import permutations, product
from functools import lru_cache
from collections import Counter

L=sorted({tuple(sorted((p,q,p^q))) for p in range(1,8) for q in range(1,p)})
G=[]
for p,q,r in permutations(range(1,8),3):
    if p^q==r: continue
    a=[0,p,q,p^q,r,p^r,q^r,p^q^r]
    G.append(tuple(L.index(tuple(sorted(a[x] for x in l))) for l in L))
assert len(set(G))==168

def comp(n,k):
    if k==1:yield (n,);return
    for i in range(n+1):
        for v in comp(n-i,k-1):yield (i,)+v

@lru_cache(None)
def Q(t):
    return tuple(comp(t,7))

def budget(v, j=13):
    p=[sum(v[i] for i,l in enumerate(L) if x in l) for x in range(1,8)]
    n=[sum(v[i]>0 for i,l in enumerate(L) if x in l) for x in range(1,8)]
    oz=sum(a>0 for a in v)
    mx=[max(v[i] for i,l in enumerate(L) if x in l) for x in range(1,8)]
    total=22-j
    for q in Q(total):
        if any(2*b>a or b>a-m for a,b,m in zip(p,q,mx)):continue
        if sum(min((z-1)*b,a-b) for a,b,z in zip(p,q,n))<j-oz:continue
        if any(2*a-1>sum(min(a,q[x-1]) for x in L[i]) for i,a in enumerate(v) if a):continue
        yield q

if __name__=='__main__':
    A=Counter();B=Counter();F=[]
    for v in comp(11,7):
        if v!=min(tuple(v[i] for i in g) for g in G):continue
        z=sum(x>0 for x in v);A[z]+=1
        q=next(budget(v),None)
        if q is not None:
            B[z]+=1
            F.append((z,v,q))
    for z in range(1,8):print('Linien=%d Lastbahnen=%3d Querfenster=%3d'%(z,A[z],B[z]))
    print('kleinste Last mit Zeugen fuer das Zaehlmodell:',min(F))
    print('Geradenreihenfolge:',L)
