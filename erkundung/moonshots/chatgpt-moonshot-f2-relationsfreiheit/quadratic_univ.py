from check import *
from universal import cols
from random import Random
from itertools import product
# formal polynomial in s coefficients as ints (GF2)
def pmul(a,b):
 z=0
 while b:j=(b&-b).bit_length()-1;b&=b-1;z^=a<<j
 return z
def qeval(u,v,Q):
 A=[(u>>i&1)|((v>>i&1)<<1)for i in range(3)]
 mons=[pmul(A[i],A[j])for i,j in [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]]
 V=0
 # caller extracts H-vector coefficients
 return [sum((Q[j]>>i&1)*0 for j in []) for i in []] if False else mons

def model(n,Q,l,build=True):
 # X = direct sum of all l+1 coefficient spaces A⊗H*; no R imposed.
 d=3*n;m=d*(l+1)
 P=[];terms=[]
 def cr(p,z):
  w=0
  for j,(i,k)in enumerate(((0,1),(0,2),(1,2))):
   x=((z>>(i*n))&((1<<n)-1))if p>>k&1 else 0
   y=((z>>(k*n))&((1<<n)-1))if p>>i&1 else 0
   w|=(x^y)<<(j*n)
  return w
 for a in range(1,64):
  u,v=cols(a);bits=[]
  # cross condition for E(s)rφ, plus qeval*η = 0. 
  # For rank2 and generic ℓ, η can be extracted from one nonzero ℓ coordinate, 
  # so impose T(ℓ) dot each outer row of E(s)rφ =0 (equivalent for nonzero ℓ).
  mons=qeval(u,v,Q)
  T=[]
  for h in range(n):
   z=0
   for i in range(6):
    if Q[i]>>h&1:z^=mons[i]
   T.append(z)
  N0=3*n*(l+3) # cross component space size
  for b in range(2*m):
   j=(b%m)//d+(0 if b>=m else 1);z=1<<((b%m)%d)
   oc=(b%m)%d//n;h=(b%m)%n
   # polys packed by degree and component
   mask=(cr(u,z)<<(j*3*n))^(cr(v,z)<<((j+1)*3*n))
   for k in range(3):
    if T[h]>>k&1:mask^=1<<(N0+3*(j+k)+oc)
   bits.append(mask)
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for i in range(3)for k in range(m)]
 fail=rank([reduce(t,B)for t in tars])
 if fail or not build:return (m,len(P),len(B),fail),None
 ix=[];V=[];B={}
 for j,p in enumerate(P):
  v=reduce(p,B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(p)
 C=[0]*len(ix)
 for i,t in enumerate(tars):
  q=coords(V,t);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 return (m,len(P),len(B),fail),[(*terms[j],c)for j,c in zip(ix,C)if c]

if __name__=='__main__':
 hits=[]
 n=3
 for diag in product(range(8),repeat=3):
  Q=list(diag)+[1,2,4]
  for l in [0,1,2,3]:
   D,T=model(n,Q,l)
   if T:
    print('FOUND',n,Q,l,D,len(T),flush=True);hits.append((Q,l,T,D));break
  if len(hits)>=8:break
 print('hits',len(hits),flush=True);json.dump(hits,open('quad_hits.json','w'))
