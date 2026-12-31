from check import *
from universal import outer_rank,cols
from itertools import product
def model(n,R,l,X=None,make=False,details=False):
 D=kernel(trans(R,3*n));d=len(D)
 if X is None:X=[1<<i for i in range((l+1)*d)]
 m=len(X);mask=(1<<d)-1
 E=[[lin(D,(x>>(j*d))&mask)for x in X]for j in range(l+1)]
 P=[];terms=[]
 def cr(p,Z):
  z=0
  for j,(i,k)in enumerate(((0,1),(0,2),(1,2))):
   x=((Z>>(i*n))&((1<<n)-1))if p>>k&1 else 0
   y=((Z>>(k*n))&((1<<n)-1))if p>>i&1 else 0
   z|=(x^y)<<(j*n)
  return z
 for a in range(1,64):
  u,v=cols(a);bits=[]
  for k in range(2):
   j=1-k;shift=3*n*j
   for b in range(m):
    z=0
    for q in range(l+1):z^=(cr(u,E[q][b])^(cr(v,E[q][b])<<(3*n)))<<(3*n*q)
    bits.append(z<<shift)
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for k in range(m)]for i in range(3)]
 Y=[[reduce(t,B)for t in V]for V in tars]
 bad=rank([x for Z in Y for x in Z])
 F=[y[0]|(y[1]<<(12*m))|(y[2]<<(24*m))for y in zip(*Y)]
 # quotient reducing all output rows, restrict width subspace.
 K=kernel(F);Ynew=[lin(X,k)for k in K];assert len(Ynew)==rank(Ynew)
 if details:return m,len(P),len(B),bad,Ynew,E
 return m,len(P),len(B),bad,Ynew
def generic_rank(E,n):
 # exact upper if rank of union < D, otherwise sample extensions.
 # compute over GF(2^16) using numpy; rank generic lower via specialization.
 import os,sys
 sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'fable'))
 from lib import mul,rank as grank
 import numpy as np
 rows=[]
 for s in [2,17,89]:
  M=np.zeros((len(E[0]),3*n),dtype=np.int64);w=1
  for X in E:
   M^=mul(np.array([[a>>j&1 for j in range(3*n)]for a in X]),w);w=int(mul(w,s))
  rows.append(grank(M))
 return max(rows)
def reductions(n,R,l):
 d=3*n-len(R);X=None;hist=[]
 while True:
  m,p,badspan,f,Y,E=model(n,R,l,X,details=True);r=generic_rank(E,n)if m else 0
  hist.append((m,p,badspan,f,len(Y),r))
  if len(Y)==m or len(Y)<d:break
  assert len(Y)<m
  X=Y
 return hist
# enumerate exact orbits of relation subspace L of F2^6 with projections disjoint
def gl3():
 return [(a,b,c)for a in range(1,8)for b in range(1,8)for c in range(1,8)if rank([a,b,c])==3]
def transform(x,G,perm):
 p=x&7;q=x>>3
 u,v=lin(G,p),lin(G,q)
 S=(u,v,u^v);return S[perm[0]]|(S[perm[1]]<<3)
def orbits():
 S=spaces(3);G=gl3();perms=list(__import__('itertools').permutations(range(3),2));out={}
 for d in [1,2,3]:
  W={F for F in S[d] if all((x&7)and(x>>3)and (x&7)!=(x>>3)for x in F if x)}
  orig=len(W);C=[]
  while W:
   U=min(W,key=lambda z:tuple(sorted(z)));O={frozenset(transform(x,g,p)for x in U)for g in G for p in perms}
   assert O<=W;W-=O
   n=6-d;B=pivot(U);# quotient six coefficient slots
   Q=basis([reduce(1<<i,B)for i in range(6)])
   S0=[coords(Q,reduce(1<<i,B))for i in range(6)]
   R=[sum(S0[i+3*j]<<(n*i)for i in range(3))for j in range(2)]
   assert all(outer_rank(x,n)==3 for x in R+[R[0]^R[1]])
   C.append((tuple(sorted(U)),len(O),R))
  print('class h',6-d,'total',orig,'orbits',C,flush=True);out[d]=C
 return out
if __name__=='__main__':
 O=orbits()
 R=[1|(2<<3)|(4<<6)]
 for l in range(1,5):print('R1',l,reductions(3,R,l),flush=True)
 for d,C in O.items():
  for j,(U,count,R)in enumerate(C):
   n=6-d
   for l in range(1,7):print('R2',n,j,U,l,reductions(n,R,l),flush=True)
