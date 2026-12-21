#!/usr/bin/env python3
from quot4 import basis, ten, red, pf, si
from itertools import permutations
from collections import Counter

def data(p,q):
    # cosets of a fixed projected 2x2 right block
    B=basis(ten(l,x,2)<<(6*i) for i,(l,x) in enumerate(((p,1),(q,2),(p^q,3))))
    I=[]
    T={}
    M={}
    for l in range(64):
      a,b=l&7,l>>3
      if not l:continue
      for r in range(1,16):
        x,y=r&3,r>>2
        u=red(pf(a,b,x,y,2),B)
        v=si(a,b,x,y,2)
        if not u:I.append(v)
        else:
            T.setdefault(u,[]).append(v)
            M[u]=M.get(u,0)|(1<<l)
    Z=sorted(M); out=[]
    om=sum(1<<l for l in range(64) if l&7 and l>>3 and (l&7)!=(l>>3))
    for k,u in enumerate(Z):
      for v in Z[k+1:]:
        w=u^v
        if w<v and w in M:continue
        L=(u,v,w)
        m=tuple(M.get(t,0) for t in L)
        if sum(t.bit_count() for t in m)<7 or sum((t&om).bit_count() for t in m)<4:continue
        if len(basis(I+[a for t in L for a in T.get(t,())]))==11:out.append((L,m))
    return out,om
def main():
    H=Counter(); certified=0
    first,om=data(1,2)
    print('Lokale Zweiebenen (1,2):',len(first),flush=True)
    for p in range(1,8):
      for q in range(1,8):
        if p==q:continue
        second,_=data(p,q)
        for U,A in first:
          for V,B in second:
            for perm in permutations(range(3)):
              K=[A[i]&B[perm[i]] for i in range(3)]
              n=sum(x.bit_count() for x in K)
              o=sum((x&om).bit_count() for x in K)
              H[n,o]+=1
              if n>=7 and o>=4:certified+=1
    print('Gekoppelt',sum(H.values()),'bestanden',certified)
    print('Maximum bei mindestens vier Omega',max((n for n,o in H if o>=4),default=0))
    print('Histogramm (alle, Omega, Anzahl)',[(n,o,H[n,o]) for n,o in sorted(H)])
if __name__=='__main__':main()
