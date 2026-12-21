import complete as co
import grau as g
from itertools import combinations
from collections import Counter
if __name__=='__main__':
 RAW=g.raw(1)
 Bspaces={tuple(sorted(co.basis(S).values())) for S in combinations([p<<(3*c) for c in range(3) for p in range(1,8)],2)}
 C=Counter()
 for bs in Bspaces:
  B=co.basis(bs)
  for w in range(1,1<<9):
   if co.rem(B,w)!=w:continue
   n=sum(any(co.rem(B,g.path(a,i,j,1))==w for i in range(2) for j in range(2)) for a in g.L)
   if n<5:continue
   V=co.basis((*bs,w))
   if g.prodrank(V,1,RAW)==6:
    active=[a for a in g.L if any(co.rem(B,g.path(a,i,j,1))==w for i in range(2) for j in range(2))]
    ys=[sum(a==0 for a,b in active),sum(b==0 for a,b in active),sum(a==b for a,b in active)]
    om=sum(bool(a and b and a!=b) for a,b in active)
    mix=om>=5 or om>=4 and n>om or om>=3 and max(ys)>=2
    C[n,mix,tuple(sum(bool(x&(7<<(3*c))) for x in bs) for c in range(3)),sum(bool(w&(7<<(3*c))) for c in range(3)),sum(a and b and a!=b for a,b in active)]+=1
 print('pure pair subspaces (representations):',len(Bspaces),'full rank with >=5 lefts',sorted(C.items()))
