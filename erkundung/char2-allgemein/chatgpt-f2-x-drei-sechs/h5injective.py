"""Full DK parametrization for h=5,k2=0,n=1, with one annihilator row."""
from model import *
for c in (0,1):
 hist=Counter();out=[]
 for L,I,G in local_spaces(0,c):
  if len(L)!=1:continue
  for S in subs(G):
   B=coeff(S,G);q=len(B);d=2+q
   if q>3:continue
   LL=tuple(sum(((z>>(2*a)&3)|sum(((g>>(3*i+a))&1)<<(2+j)for j,g in enumerate(B)))<<(d*a)for a in range(3))for i,z in enumerate(L))
   for p,r in product((2,4),(1,4)):
    val,reason=local(1,d,LL,c,p,r,25);hist[reason]+=1
    if val:
     T,U,M,S0,cap,jp=val
     dn=tuple(len(U)-rank(tensor(P,n,d)for P,ns in M.items()if dot(f,P)for n in ns) for f in range(1,8));bounds=tuple(dot(f,p)+dot(f,r)for f in range(1,8))
     if all(a<=b for a,b in zip(dn,bounds)):out.append((d,p,r,LL,S0,cap,dn))
 print(c,'hist',sorted(hist.items()),'pass',len(out),'capacities',sorted(Counter(x[5]for x in out).items()))
 for row in out:print(row)
