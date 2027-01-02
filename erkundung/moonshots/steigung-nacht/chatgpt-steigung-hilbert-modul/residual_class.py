from residual_conductor import *
from check import Bcoords
from itertools import combinations
# Use phi on 6 sym basis. q-values at 7 points.
pairs=[(0,1),(0,2),(1,2)]
def phi(q):
 return [q[1],q[2],q[4],q[3]^q[1]^q[2],q[5]^q[1]^q[4],q[6]^q[2]^q[4]]
def diag(p,q):return sum(((p>>i)&(q>>i)&1)<<i for i in range(3))
def split(p,q):
 # decomposing p q^T by representative for wedge using upper triangle, symmetric rest uses lower
 return diag(p,q)|sum(((p>>j)&(q>>i)&1)<<(k+3)for k,(i,j)in enumerate(pairs))
def value(FF,s):return Blin(FF,s)
def dline(f,n):
 return sum(f[p]for p in range(1,8)if not dot(n,p))%2
# model: c gives q(P)=P, each exceptional P v defines f on 6 points with 4 line sums n·v
F=[{p:1 for p in range(1,8)}];PH=[phi({p:p for p in range(1,8)})]
for P in range(1,8):
 pts=[p for p in range(1,8)if p!=P];ns=[n for n in range(1,8)if dot(P,n)]
 L=[sum((not dot(n,p))<<j for j,n in enumerate(ns))for p in pts]
 for i in range(3):
  b=Bcoords(L,sum(((n>>i)&1)<<j for j,n in enumerate(ns)))
  f={p:b>>j&1 for j,p in enumerate(pts)}
  q={p:p*v for p,v in f.items()};q[P]=0
  for p in pts:q[P]^=q[p]
  F.append(f);PH.append(phi(q))
def cls(n,p,q,x):
 z=0
 for i in range(22):
  if x>>i&1:z^=p*F[i][q]^value(PH[i],split(p,q))
 return z
COL=[];FULL=[];Ds=[]
for n in range(1,8):
 pts=[p for p in range(1,8)if not dot(n,p)]
 ids=[0]+[1+3*(p-1)+i for p in range(1,8)if dot(n,p)for i in range(3)]
 d=sum((1 if i==0 else n>>((i-1)%3)&1)<<i for i in ids)
 W=Bker([d>>i&1 for i in ids]);W=[sum(1<<i for j,i in enumerate(ids)if w>>j&1)for w in W]
 for x in W:
  S={cls(n,p,q,x)for p in pts for q in pts if p!=q}
  assert len(S)==1
  e=next(iter(S));COL.append(tensor(n,x,22));FULL.append(COL[-1]^(e<<66))
print('universal class ranks',rank(COL),rank(FULL),'diff',rank(FULL)-rank(COL))
