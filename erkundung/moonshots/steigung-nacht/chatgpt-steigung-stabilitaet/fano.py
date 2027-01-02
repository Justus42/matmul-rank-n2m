from model import *
import random
from itertools import product
def allspaces(n):
 out={frozenset([0])};old=out.copy()
 while old:
  new=set()
  for S in old:
   for x in range(1,1<<n):
    if x not in S:
     T=S|{a^x for a in S}
     if T not in out:new.add(T)
  out|=new;old=new
 return sorted(out,key=lambda a:(len(a),tuple(sorted(a))))
def tensor(p,x,n):return sum(x<<(i*n) for i in range(3) if p>>i&1)
def prof(S,n):
 t=rank(x for A in S for x in A)
 d=sum(len(A).bit_length()-1 for A in S)
 c=len(set.intersection(*(set(A)for A in S))).bit_length()-1
 v=rank(tensor(p,x,n) for p,A in enumerate(S,1) for x in basis(A))
 return t,d,c,v
if __name__=='__main__':
 for n,N in [(1,None),(2,None),(3,20000),(4,20000),(5,10000)]:
  rng=random.Random(42+n);spaces=allspaces(n)
  seq=product(spaces,repeat=7) if N is None else (tuple(rng.choice(spaces) for p in range(7)) for _ in range(N))
  C=Counter();w=None
  for S in seq:
   t,d,c,v=prof(S,n)
   f=5*v-3*t-2*(d-c)
   C[f]+=1
   if f<0:w=(S,t,d,c,v);break
  print(n,'count',sum(C.values()),'min slack',min(C),'witness',w)
