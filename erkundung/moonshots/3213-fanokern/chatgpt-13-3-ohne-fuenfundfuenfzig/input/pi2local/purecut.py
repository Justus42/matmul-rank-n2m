from functools import lru_cache
from gap1 import b,t,red
from itertools import product
MOD=0b1000010001  # z^9 + z^4 + 1
def mul(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1
  if a&512:a^=MOD
  b>>=1
 return z
# Check irreducibility by verifying inverse of every nonzero element.
Inv=[0]*512
for a in range(1,512):
 u,v=1,a;e=510
 while e:
  if e&1:u=mul(u,v)
  v=mul(v,v);e>>=1
 assert mul(a,u)==1
 Inv[a]=u
def bas(E):
 Q={}
 for z in E:
  a=list(z)
  for i,t0 in enumerate(a):
   if t0:
    if i in Q:a=[b^mul(t0,c) for b,c in zip(a,Q[i])]
    else:Q[i]=[mul(Inv[t0],b) for b in a];break
 return Q
def contains(Q,a):
 for i,t0 in enumerate(a):
  if t0:
   if i not in Q:return False
   a=[b^mul(t0,c) for b,c in zip(a,Q[i])]
 return True
def forced(ctr,E):
 Q=bas(E);m=len(ctr);A={}
 assert m+3<9
 for x in range(1,1<<(m+1)):
  if all(contains(Q,[int(bool(x>>k&1) and p>>i&1) for k,p in enumerate(ctr)]+[int(j==i and bool(x>>m&1)) for j in range(3)]) for i in range(3)):
   A[x]=1
 return b(A)
def checkcut(ctr,E,X,cases3,s,ex,nker):
 K=forced(ctr,E);m=len(ctr);n=m+1
 if not K:return 0
 def T(p,x,c):return t(p,x,n)<<(3*n*c)
 B=[]
 if ex:B.append(T(ctr[0],1,0))
 # Caller supplies colour boundaries.
 i1,i2=s
 for j in range(int(ex),m):B.append(T(ctr[j],1<<j,1 if j<i1 else 2))
 for d in (0,1):
  z=cases3[d][0]
  B.append(sum(T(p,X[c][d],c) for c,p in enumerate(z) if X[c][d]))
 Q=b(B)
 assert len(Q)==m+2
 def proj(z):return sum(red((z>>(j*n))&((1<<n)-1),K)<<(j*n) for j in range(9))
 V=b(map(proj,B))
 f=len(Q)-len(V)
 if f>max(0,2*nker-1):return 1
 if f<2:return 0
 # Local projected subspace pure; arbitrary further right quotient preserves purity.
 P=[]
 for c,p,x in product(range(3),range(1,8),range(1,1<<n)):
  if red(x,K)==x:
   v=T(p,x,c)
   if not red(v,V):P.append(v)
 return 2 if len(b(P))==len(V) else 0

