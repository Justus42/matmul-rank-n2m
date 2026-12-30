from check import *
from random import Random
def pure(p,x,n):return ten(p,x,n)
def cols(a):return tuple(sum((a>>(2*i+j)&1)<<i for i in range(3))for j in range(2))
def outer_rank(R,n):return rank([(R>>(i*n))&((1<<n)-1)for i in range(3)])
def setup(n,R):
 # D coords: annihilator of relation R in outer⊗label dual.
 # here G_h matrix evaluation X→A⊗H* = D.
 D=kernel(trans(R,3*n));m=len(D)
 def xcoord(v):return coords(D,v)
 L={}
 for p in range(1,8):
  L[p]=kernel([sum(((r&pure(p,1<<i,n)).bit_count()%2)<<j for j,r in enumerate(R))for i in range(n)])
 P=[];terms=[]
 for a in range(1,64):
  u,v=cols(a)
  if u and v and u!=v:
   C=kernel([sum(((r&pure(p,1<<i,n)).bit_count()%2)<<(j+len(R)*k)for k,p in enumerate((u,v))for j,r in enumerate(R))for i in range(n)])
   for η in C:
    x,y=xcoord(pure(u,η,n)),xcoord(pure(v,η,n));assert x is not None and y is not None
    b=y|(x<<m);P.append(ten(a,b,2*m));terms.append((a,b))
  else:
   p=u or v
   for η in L[p]:
    x=xcoord(pure(p,η,n));assert x is not None
    for b in (x,x<<m):P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for i in range(3)for k in range(m)]
 fail=rank([reduce(t,B)for t in tars])
 return m,len(P),len(B),fail,D,P,terms,tars

def build(n,R):
 m,l,r,f,D,P,terms,tars=setup(n,R)
 if f:return None,(m,l,r,f)
 ix=[];V=[];B={}
 for j,p in enumerate(P):
  v=reduce(p,B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(p)
 C=[0]*len(ix)
 for i,t in enumerate(tars):
  q=coords(V,t);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 T=[(*terms[j],c)for j,c in zip(ix,C)if c]
 return T,(m,l,r,f)
if __name__=='__main__':
 R=[1|(2<<3)|(4<<6)]
 T,S=build(3,R);print('I3',S,'length',len(T)if T else None)
 for n in range(3,8):
  for r in range(0,min(4,n)+1):
   rng=Random(n*10+r);done=0;C=Counter()
   for _ in range(1000):
    R=basis([rng.randrange(1,1<<(3*n))for _ in range(r)])
    if len(R)!=r or not all(outer_rank(x,n)==3 for x in span(R)[1:]):continue
    m,l,d,f,*_=setup(n,R);C[m,l,d,f]+=1;done+=1
    if done>=20:break
   print('n',n,'rho',r,'results',sorted(C.items()),flush=True)
