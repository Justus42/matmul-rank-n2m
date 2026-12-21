#!/usr/bin/env python3
from quot4 import basis, ten, red, pf, si
from itertools import combinations
from collections import Counter

def sub3():
    s={tuple(basis(xs).values()) for n in range(4) for xs in combinations(range(1,8),n)}
    return sorted(s,key=lambda x:(len(x),x))
def run():
  H=Counter();N=Counter()
  S=sub3()
  for i,A in enumerate(S):
    for j in range(i,len(S)):
      B=S[j]
      for C in S[j:]:
        b=len(A)+len(B)+len(C)
        if b not in (1,2):continue
        N[b]+=1
        V=basis(list(A)+[x<<3 for x in B]+[x<<6 for x in C])
        T={};I=[];M={};om=sum(1<<l for l in range(1,64) if l&7 and l>>3 and (l&7)!=(l>>3))
        for l in range(1,64):
          a,e=l&7,l>>3
          for r in range(1,4):
            x,y=r&1,r>>1
            u=red(pf(a,e,x,y,1),V);v=si(a,e,x,y,1)
            if not u:I.append(v)
            else:
                T.setdefault(u,[]).append(v)
                M[u]=M.get(u,0)|(1<<l)
        Z=sorted(M)
        for k,u in enumerate(Z):
          for v in Z[k+1:]:
            w=u^v
            if w<v and w in M:continue
            L=(u,v,w);m=[M.get(t,0) for t in L]
            a=sum(x.bit_count() for x in m)
            o=sum((x&om).bit_count() for x in m)
            if a<8 or o<5:continue
            z=len(basis(I+[a for t in L for a in T.get(t,())]))
            assert z<=5+b
            H[b,z]+=1
  print('Reine Räume',sorted(N.items()))
  print('Ränge für >=8 aktive und >=5 Omega:',sorted(H.items()))
if __name__=='__main__':run()
