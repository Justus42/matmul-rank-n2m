import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
m,terms=load('pappus79.json');R=full_check(m,terms);V=basis(path(*t,m)for t in terms)
assert (m,len(R))==(16,79)
print('79er',m,len(R),'path rank',len(V))
# Three different coordinate charts, including noncoordinate kernel.
for K in [tuple(1<<j for j in range(13)),tuple((1<<j)^(1<<15)for j in range(13)),tuple((1<<j)^(1<<14)^(1<<15)for j in range(12))]:
 Q=basis(K);d=m-len(Q);C=basis(rem(1<<j,Q)for j in range(m));lookup={x:s for s in range(1<<d)for x in [reduce(xor,(v for j,v in enumerate(C)if s>>j&1),0)]}
 def pr(x):return lookup[rem(x,Q)]
 pro=lambda v:sum(pr((v>>(a*m))&((1<<m)-1))<<(d*a)for a in range(9))
 Vq=basis(pro(v)for v in V)
 Vk=inter(V,tuple(tensor(1<<a,x,m)for a in range(9)for x in Q),9*m)
 assert len(Vq)+len(Vk)==len(V)
 tt=[(p,q,pr(x),pr(y))for p,q,x,y in terms]
 RR=basis(prodv(*t,d)for t in tt)
 assert all(not rem(tau(1<<a,1<<j,d),RR)for a in range(3)for j in range(d))
 assert len(Vq)==rank(path(*t,d)for t in tt)
 print('quotient',d,'V quotient',len(Vq),'V kernel',len(Vk),'product rank',len(RR),'Brent ok')
