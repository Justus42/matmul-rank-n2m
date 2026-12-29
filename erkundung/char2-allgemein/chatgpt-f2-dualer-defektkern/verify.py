from quotprice import local_terms
from core import *
for line in open('lift.txt'):
 if not line.startswith('POINTMODEL '):continue
 c,t,q,alpha,p,r,*L=map(int,line.split()[1:]);d=2+q;w=3*d
 T,U,M=local_terms(L,d,c,p,r)
 B=basis(prodv(a,b,x,y,w)|(label<<(12*w)) for a,b,x,y,label in T)
 assert all(not rem(tau(a,x,w),B) for a in (1,2,4) for x in basis(U))
 assert rank(tensor(P,n,d)for P,ns in M.items()for n in ns)==len(basis(U))
 keys={}
 for a,b,x,y,t0 in T:
  assert x in U and y in U
  if a and b and a!=b and t0:keys.setdefault((a,b),set()).add(t0)
 cap=sum(min(2,len(s))for s in keys.values())
 print(c,t,q,alpha,p,r,L,'terms',len(T),'rank',len(B),'cap',cap)
