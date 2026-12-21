#!/usr/bin/env python3
from six import rank, dot
from itertools import product,combinations
from collections import Counter
import functools
Pts=tuple((p,) for p in range(1,8))+tuple(combinations(range(1,8),2))
def q(p,T):return min(p,p^T)
@functools.lru_cache(None)
def modes(L):
 T=L[0]^L[1];r=q(L[0],T)
 Z=[]
 for A,B in product(Pts,repeat=2):
  W=sorted(set(A+B))
  H=[S for S in range(1,8) if q(W[0],S) and all(q(P,S)==q(W[0],S) for P in W)]
  for z in range(8):
   if q(z,T)!=z:continue
   w=z^r
   if w and any(q(p,T)!=w for p in B):continue
   if z and any(q(p,T)!=z for p in A):continue
   for J in range(1<<len(H)):
    centres=(T,)+tuple(H[i] for i in range(len(H)) if J>>i&1)
    mask=(1<<len(centres))-2
    reps=(bool(z)|mask,bool(w)|mask,1)
    if reps[0] and reps[1]:Z.append((A,B,centres,reps))
 return Z
def sets(A,B):
 Q=list(product(A,B))
 for Z in combinations(Q,2):
  if set(p for p,q in Z)==set(A) and set(q for p,q in Z)==set(B):yield Z
def compute():
 U=(1,2); h=Counter(); ex=None
 for V in combinations(range(1,8),2):
  Y=list(product(U,V))
  if sum(p==q for p,q in Y)>1:continue
  for A,B,K,r in modes(U):
   for a,b,L,s in modes(V):
    if len(A)*len(a)<2 or len(B)*len(b)<2:continue
    for A0,B0 in product(sets(A,a),sets(B,b)):
     P=(A0,B0,Y); ys=[[p for p,q in R if p==q] for R in P]
     if sum(map(len,ys))<2:continue
     if any(len(z)>1 for z in ys) or (all(ys) and len({y[0] for y in ys})==1):continue
     ctr=K+L;m=len(ctr);Q=set()
     for d,R in enumerate(P):
      i,j=r[d],s[d]<<len(K)
      for p,q in R:
       for f in range(1,8):
        if dot(f,p) or dot(f,q):continue
        X=tuple(int(bool(i>>k&1) and dot(f,t)) for k,t in enumerate(ctr))
        Z=tuple(int(bool(j>>k&1) and dot(f,t)) for k,t in enumerate(ctr))
        if p==q:Q.add(tuple(3*x^z for x,z in zip(X,Z)))
        else:Q.add(X);Q.add(Z)
     # m pure directions, two independent defects carried by their common span.
     # u = 0, so ker E has dimension at most one.
     k=rank(Q)
     if m-k+1<(m+4)//2:h[1]+=1;continue
     if k-rank([tuple(x for i,x in enumerate(z) if i not in (0,len(K))) for z in Q])==2:
      h[2]+=1;continue
     h[0]+=1
     if ex is None:ex=(U,V,P,ctr,r,s,m,k)
 print('788 direkt, nichttransvers, 2+2+4:',dict(sorted(h.items())),ex)
 assert h and not h[0]
if __name__=='__main__':compute()
