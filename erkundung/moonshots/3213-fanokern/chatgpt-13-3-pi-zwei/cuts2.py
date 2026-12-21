#!/usr/bin/env python3
from quot4 import basis, ten, red, pf, si
from itertools import combinations, permutations
from collections import Counter

def signature(B):
    L=[0]
    for b in B.values(): L += [x^b for x in L]
    return frozenset(L)
def trans(x,A,R,C):
    val=0
    for c in range(3):
      for i in range(3):
        v=x>>(6*c+2*i)&3
        if v: val^=ten(A[1<<i],R[v],2)<<(6*C[c])
    return val
def vectors(m):
    return [t for t in permutations(range(1,1<<m),m)
       if len({xor(t[i] for i in range(m) if k>>i&1) for k in range(1<<m)})==1<<m]
def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def linear(t):
    return [xor(v for i,v in enumerate(t) if k>>i&1) for k in range(1<<len(t))]
Au=[linear(t) for t in vectors(3)]
Ru=[linear(t) for t in vectors(2)]
Cu=list(permutations(range(3)))
pure=[ten(a,r,2)<<(6*c) for c in range(3) for a in range(1,8) for r in range(1,4)]
rights=[signature(basis(ten(1<<j,r,2)<<(6*c) for j in range(3) for c in range(3))) for r in (1,2,3)]

def spaces():
    S=set()
    for P in combinations(pure,3):
        B=basis(P)
        if len(B)!=3:continue
        L=signature(B)
        if L in S:continue
        S.add(L)
        if any(len(L&W)>4 for W in rights):continue
        S.update(frozenset(trans(t,A,R,C) for t in P0) for A in Au for R in Ru for C in Cu
            for P0 in [L])
        yield B
def run(B):
    T={};I=[];M={};om=sum(1<<l for l in range(1,64) if l&7 and l>>3 and (l&7)!=(l>>3))
    for l in range(1,64):
      a,b=l&7,l>>3
      for r in range(1,16):
        x,y=r&3,r>>2
        u=red(pf(a,b,x,y,2),B)
        v=si(a,b,x,y,2)
        if not u:I.append(v)
        else:
            T.setdefault(u,[]).append(v)
            M[u]=M.get(u,0)|(1<<l)
    Z=sorted(M);H=Counter();K=Counter()
    for k,u in enumerate(Z):
      for v in Z[k+1:]:
        w=u^v
        if w<v and w in M:continue
        L=(u,v,w)
        m=[M.get(t,0) for t in L]
        n=sum(x.bit_count() for x in m)
        o=sum((x&om).bit_count() for x in m)
        if n<8 or o<5:continue
        H[n,o]+=1
        z=len(basis(I+[a for t in L for a in T.get(t,())]))
        K[z]+=1
    return H,K
if __name__=='__main__':
    H=Counter();K=Counter();n=0
    for B in spaces():
        n+=1
        h,k=run(B);H.update(h);K.update(k)
    print('Reine Raumbahnen',n)
    print('Paar/Omega-Filter',sum(H.values()))
    print('Ranghistogramm',sorted(K.items()))
