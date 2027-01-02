from cubic_y import *
from itertools import product
from collections import Counter
# assigned scalar h channel at each P, color d or absent 3.
allowed={1:{0:3,2:2},2:{1:3,2:1},3:{0:1,1:2}}
def check(colors):
 E=[i for i,(n,fr)in enumerate(FR)if all(colors[P-1]==c for c,P in enumerate(fr))]
 o=len(E)
 if not o:return (0,0,0,0)
 G=[sum(1<<j for j,i in enumerate(E)if FR[i][1][c]==P)for P in range(1,8)for c in range(3)]
 d=o-rank(G)
 if not d:return (o,0,0,0)
 R=G[:]
 for P in range(1,8):
  for psi in (1,2,3):
   beta=allowed[psi].get(colors[P-1],0)
   for a in range(1,4):
    if (a&beta).bit_count()%2:continue
    for j in range(3):
     z=0
     for i in range(2):
      if a>>i&1:
       if P!=7:
        ix=KEY.index((P,psi,1<<i,1<<j))
        z^=sum(((C[e]>>ix)&1)<<k for k,e in enumerate(E))
       z^=1<<(o+((psi-1)*2+i)*3+j)
     R.append(z)
 L=null(R,o+18);r=rank(x&((1<<o)-1)for x in L)
 return o,d,r,len(L)
if __name__=='__main__':
 H=Counter();w=None
 for c in product(range(4),repeat=7):
  o,d,r,n=check(c)
  H[d,r]+=1
  if r and w is None:w=c
 print('scalar colors d,r hist',sorted(H.items()),'nonzero witness',w,flush=True)
