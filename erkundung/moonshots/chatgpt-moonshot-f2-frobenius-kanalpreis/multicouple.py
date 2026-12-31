from check import *
from universal import cols
from quadratic_univ import pmul
from random import Random
# R1,R2 disjoint diagonal triples, n=6
n=6
R=[sum(1<<(i*n+3*j+i)for i in range(3))for j in range(2)]
D=kernel(trans(R,3*n));d=len(D)
MASK=(1<<n)-1
def cr(p,z):
 out=0
 for j,(i,k) in enumerate(((0,1),(0,2),(1,2))):
  x=((z>>(i*n))&MASK)if p>>k&1 else 0
  y=((z>>(k*n))&MASK)if p>>i&1 else 0
  out|=(x^y)<<(j*n)
 return out
def normal(u,v):
 return sum((((u>>j&1)*(v>>k&1))^((u>>k&1)*(v>>j&1)))<<i for i,(j,k)in enumerate(((1,2),(0,2),(0,1))))
def fpol(a,b,E,m,l):
 # get F0 polynomial per relation block divided by s(s+1), on rank2.
 u,v=cols(a);AA=[(u>>i&1)|((v>>i&1)<<1)for i in range(3)]
 if not all((u,v)) or u==v:return (0,0)
 # E(s)(b1+s b0)
 Z=[]
 for j in range(l+2):
  x=lin(E[j],b>>m) if j<=l else 0
  if j:x^=lin(E[j-1],b&((1<<m)-1))
  Z.append(x)
 # Pick outer coordinate with constant or linear ℓ; divide polynomial exactly.
 i=next(i for i in range(3)if AA[i])
 from support_projection import div
 vec=[div(sum((z>>(i*n+h)&1)<<j for j,z in enumerate(Z)),AA[i])for h in range(n)]
 return tuple((vec[3*k] if v&1 else 0)^(vec[3*k+1] if v&2 else 0)^(vec[3*k+2] if v&4 else 0)for k in range(2))
def model(groups,l=1,X=None,constant=True,build=False,seed=None):
 if X is None:X=[1<<i for i in range((l+1)*d)]
 m=len(X);E=[[lin(D,(x>>(j*d))&((1<<d)-1))for x in X]for j in range(l+1)]
 P=[];terms=[];Vmark=[]
 for a in range(1,64):
  u,v=cols(a);N=normal(u,v);c=groups.get(N,0)
  alpha=[(u>>i&1)|((v>>i&1)<<1)for i in range(3)]
  bits=[]
  for b in range(2*m):
   j=0 if b>=m else 1;w=0
   for q in range(l+1):
    z=E[q][b%m]
    w^=(cr(u,z)<<((j+q)*3*n))^(cr(v,z)<<((j+q+1)*3*n))
    if N:
     # For each outer row, v·η_k needs c_k common, and optionally constant in s.
     for i in range(3):
      zz=(z>>(i*n))&MASK
      z0=(zz&v).bit_count()%2;z1=((zz>>3)&v).bit_count()%2
      for k,cond in enumerate(([1,2]if not c else ([2]if c==1 else [1]if c==2 else [3]))):
       r=z0*(cond&1)^z1*(cond>>1&1)
       if r:w^=1<<(3*n*(l+3)+k*3*(l+2)+3*(j+q)+i)
      # constant v·η: after dividing ℓ_i, polynomial should degree0. Can enforce
      # directly on E(s) row: high degree coefficients >1 vanish, degree0/1 ratio equals ℓ_i.
      if constant and c:
       val=z0 if c&1 else z1
       offset=3*n*(l+3)+2*3*(l+2)
       if val:
        if j+q>=2:w^=1<<(offset+3*(j+q)+i)
        elif (alpha[i]>>(1-(j+q)))&1:w^=1<<(offset+i)
   bits.append(w)
  for b in kernel(bits):
   mark=fpol(a,b,E,m,l)
   if N:
    assert not c and mark==(0,0) or c==1 and not mark[1] or c==2 and not mark[0] or c==3 and mark[0]==mark[1]
    if constant:assert max(mark)<=1
   P.append(ten(a,b,2*m));terms.append((a,b));Vmark.append((N,mark))
 B=pivot(P);tars=[[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for k in range(m)]for i in range(3)]
 Y=[[reduce(t,B)for t in V]for V in tars]
 bad=rank([x for Z in Y for x in Z])
 F=[y[0]|(y[1]<<(12*m))|(y[2]<<(24*m))for y in zip(*Y)]
 K=kernel(F);Ynew=[lin(X,k)for k in K]
 if bad or not build:return (m,len(P),len(B),bad),Ynew,E,None
 # To have group indicators in U0, extend columns A⊗B with extra coordinates for active marks.
 # Rank target should span extended columns with zero extra components.
 if constant:
  extra=sorted(groups)
  PP=[p|sum(1<<(12*m+j)for j,N in enumerate(extra)if N==Vmark[i][0] and any(Vmark[i][1]))for i,p in enumerate(P)]
 else:PP=P
 # independent subset, optionally random order
 order=list(range(len(P)))
 if seed is not None:Random(seed).shuffle(order)
 ix=[];V=[];B={}
 for j in order:
  v=reduce(PP[j],B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(PP[j])
 C=[0]*len(ix)
 for i,t in enumerate([t for W in tars for t in W]):
  q=coords(V,t)
  if q is None:return (m,len(P),len(B),-1),Ynew,E,None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 return (m,len(P),len(B),bad),Ynew,E,[(*terms[j],c)for j,c in zip(ix,C)if c]
def run(groups,l,constant=True,seed=None):
 from moving_reduce import generic_rank
 X=None;hist=[]
 while True:
  d0,Y,E,T=model(groups,l,X,constant,True,seed);m=d0[0];r=generic_rank(E,n)if m else 0
  hist.append((d0,len(Y),r));print('step',hist[-1],len(T)if T else None,flush=True)
  if len(Y)==m or len(Y)<d:break
  X=Y
 return hist,T,X
if __name__=='__main__':
 for c in (False,True):
  for l in (1,2,3):
   print('CASE',l,c,flush=True)
   h,T,X=run({1:1,2:2,4:3},l,c)
   if T:json.dump([c,l,X,T],open('coupled-'+str(c)+'.json','w'));break
