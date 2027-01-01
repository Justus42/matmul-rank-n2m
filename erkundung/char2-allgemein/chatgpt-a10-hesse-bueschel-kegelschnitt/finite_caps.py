# Independent finite-field control using point coordinates and direct elimination.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from points import Field
from itertools import product,combinations
from collections import Counter

def data(F):
 mu=[x for x in range(F.q) if F.mul(F.mul(x,x),x)==1]
 N=[(0,1,0),(0,0,1)]+[(1,u,v) for u,v in product(mu,repeat=2) if u!=v]
 H=[(0,1)]*2+[(1,F.scale(-3,F.mul(u,v))) for u,v in product(mu,repeat=2) if u!=v]
 P=F.pts();M={p:frozenset(i for i,n in enumerate(N) if F.dot(p,n)==0) for p in P}
 return P,N,H,M

def g(F,P,h):
 x,y,z=P;X0=y;X1=x;X2=F.add(y,z)
 f1=F.mul(h[0],F.sum([F.scale(3,F.mul(X0,X0)),F.scale(-3,F.mul(X0,X2)),F.mul(X2,X2)]))
 f2=F.add(F.neg(F.mul(h[0],F.mul(X1,X1))),F.mul(h[1],F.sub(F.mul(X0,X0),F.mul(X0,X2))))
 if not (X1 or X2):return None
 v=F.mul(f1,F.inv(X1)) if X1 else F.mul(f2,F.inv(X2))
 return v if F.mul(X1,v)==f1 and F.mul(X2,v)==f2 else None

def cap(F,K):return all(F.dot(F.cross(a,b),c) for a,b,c in combinations(K,3))

def check(F):
 P,N,H,M=data(F);B=[p for p in P if len(M[p])==3];D=[p for p in P if len(M[p])==2];cnt=Counter()
 for K in combinations(B,4):
  if not cap(F,K):continue
  r=F.rank([list(p)+[g(F,p,(1,0)),g(F,p,(0,1))] for p in K]);cnt[r]+=1
  if r==3:assert set.union(*(set(M[p]) for p in K))==set(range(8))
 assert cnt=={3:6,4:24}
 # true class y=0,z=0; special x=0. Other classes are checked by the uniform marker test.
 h=(0,1);S=[p for p in P if g(F,p,h) is not None];assert all(p[0]*p[1]*p[2]==0 for p in S) # integer zero equivalent to one zero coordinate
 C0=set(p for p in S if p[1]==0);C1=set(p for p in S if p[2]==0);C2=set(p for p in S if p[0]==0)
 S=list(S);stats=Counter();Ksplit=[]
 for K0 in combinations(S,4):
  if not cap(F,K0):continue
  if F.rank([list(p)+[g(F,p,h)] for p in K0])!=3:stats['fail G']+=1;continue
  K=set(K0);u,v,w=[len(K&C) for C in (C0,C1,C2)]
  assert (u,v,w) in ((2,2,0),(1,1,2)) or (u==2 and v==2 and w<=2)
  if u==v==2:
   assert K<=C0|C1 and not (K&C0&C1);stats['ordinary split']+=1
  else:
   assert u==v==1 and w==2 and not (K&C2&(C0|C1));stats['special split']+=1;Ksplit.append(K)
 print('F',F.q,'augmented caps',sorted(cnt.items()),'rank1 class',sorted(stats.items()))
 # Direct check of the pole price: for any four points of x=0 away from P*,
 # the four projected square+G vectors in fixed h=(0,1) have rank 4.
 # Pointwise H squares alone have rank3. The G pole supplies the 4th.
 # use the same special x=0 for class h=(0,1).
 Q=[p for p in P if p[0]==0 and g(F,p,h) is not None];pole=0
 for K in combinations(Q,4):
  sq=[[F.mul(p[1],p[1]),F.mul(p[1],p[2]),F.mul(p[2],p[2])] for p in K]
  ax=[v+[F.mul(p[1],g(F,p,h)),F.mul(p[2],g(F,p,h))] for p,v in zip(K,sq)]
  assert F.rank(sq)==3 and F.rank(ax)==4;pole+=1
 print('pole quadruples',pole,'rank(square)=3, rank(square+G)=4')
 return P,N,H,M,Ksplit

if __name__=='__main__':
 for F in (Field(2,True),Field(7),Field(13)):
  check(F)
