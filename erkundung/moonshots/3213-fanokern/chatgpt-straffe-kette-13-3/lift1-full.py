"""Exact width-one lift. Gauge the outside vector by one of the two nonzero
projected rights of the unmarked term. Only the null-colour right remains."""
import ast,sys
from functools import lru_cache
from itertools import combinations
from collections import Counter
import complete as co
import grau as g
import quot1
def world(x,j):
 m=(1<<(3*j))-1
 return sum(((x>>(3*j*c+j*i+j-1))&1)<<(3*c+i) for c in range(3) for i in range(3))
@lru_cache(None)
def cached(f,c):return tuple(quot1.q_options(f,c))
def cases(F,j,r,D,u,C):
 assert j==12
 Q0=[co.basis(g.rr.tensor(f[c],u[3*t+c],13) for t,f in enumerate(F)) for c in range(3)]
 assert sum(map(len,Q0))==22
 df=tuple(x-y for x,y in zip(r,D))
 assert sorted(df)==[0,1,1]
 c=df.index(0); non=[i for i in range(3) if i!=c]
 raw=g.raw(13)
 for a,b in g.L:
  if not(a and b and a!=b):continue
  f=(a,b,a^b)
  W=co.basis(u[3*t+c] for t,f0 in enumerate(F) if f0[c]==f[c])
  if not W:continue
  qp=g.flat(g.pure(f,c,1),1)
  opts=[]
  for w,d in cached(f,c):
   om=[A for A in d if A[0] and A[1] and A[0]!=A[1]]
   assert len(om)==2 and all(len(x)==1 for x in d.values())
   y=[A for A in d if A not in om]
   for L in combinations(y,2):
    if (L[0][0]==0,L[0][1]==0)==(L[1][0]==0,L[1][1]==0):opts.append((w,tuple(om)+L))
  for x in co.points(W):
   B0=[co.basis(T.values()) for T in Q0]
   vv=[0]*3
   vv[c]=x;vv[non[0]]=1<<12;vv[non[1]]=(1<<12)^x
   for i in range(3):co.add(B0[i],g.rr.tensor(f[i],vv[i],13))
   if tuple(map(len,B0))!=r:continue
   B=g.flat(B0,13)
   Q={A:co.basis(co.rem(B,s) for s in raw[A]) for A in {A for w,L in opts for A in L}}
   S=set()
   for w,L in opts:
    C['systems']+=1
    V=Q[L[0]]
    for A in L[1:]:
     V=co.meet(V,Q[A])
     if not V:break
    for z in co.points(V):
     if co.rem(qp,world(z,13))==w:S.add(z)
   C['w tested']+=len(S)
   for z in S:
    V=co.basis([*B.values(),z])
    r0=g.prodrank(V,13,raw)
    C['product rank',r0]+=1
    if r0==64:print('FULL',F,r,u,f,x,z,flush=True)
if __name__=='__main__':
 C=Counter();N=0
 for ln in open(sys.argv[1]):
  F,K,j,r,D,W,u=ast.literal_eval(ln)
  if len(F)==11:
   N+=1;cases(F,j,r,D,u,C)
 print(N,sorted(C.items(),key=str))
