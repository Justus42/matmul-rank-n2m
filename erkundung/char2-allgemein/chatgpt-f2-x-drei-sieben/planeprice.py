"""Normal saturation and two-Fano-point wedge price; independent brute check."""
from core import *
from ledger import subs
from keilpoint import cross
from collections import Counter
import random
def data(U,h):
 G=set(span(U));M={P:[mu for mu in range(1,1<<h)if tensor(P,mu,h)in G]for P in range(1,8)}
 uu=rank(tensor(P,mu,h)for P,B in M.items()for mu in B)
 nn=rank(mu for B in M.values()for mu in B)
 if uu!=len(U)or nn!=h:return None
 u=len(U);L=null(U,3*h);ell=len(L)
 V=basis(tensor(cross(P,Q),mu,h)for P,B in M.items()for Q in (1,2,4)for mu in B);l=3*h-len(V)
 b=rank(tensor(P,tensor(P,mu,h),3*h)for P,B in M.items()for mu in B)
 W=basis(tensor(cross(P,Q),mu,h)for P in range(1,8)for Q in range(P+1,8)for mu in set(M[P])&set(M[Q]))
 # actual cross(A,L); encode left rows of each map via coefficient slices.
 CL=basis(reduce(xor,(tensor(cross(p,1<<i),(z>>(h*i))&((1<<h)-1),h)for i in range(3)),0)for p in (1,2,4)for z in L)
 s=rank((z>>(h*i))&((1<<h)-1)for z in L for i in range(3))
 delta=3*u-len(V)-b
 dn=tuple(u-rank(tensor(P,mu,h)for P,B in M.items()if dot(n,P)for mu in B)for n in range(1,8))
 lp={P:h-rank(M[P])for P in M}
 assert all(dn[n-1]==-ell-s+sum(lp[P]for P in M if dot(n,P))for n in range(1,8))
 assert sum(dn)==5*ell-3*s-4*l+4*delta
 assert len(CL)>=2*ell-l and len(W)<=3*h-2*ell+l
 assert all(not dot(w,c)for w in W for c in CL)
 if delta==0:
  assert s<=ell-l and sum(dn)>=2*ell-l and len(CL)==2*ell-l
 return ell,l,delta,len(W),sum(dn),s
if __name__=='__main__':
 H=Counter();bad=None
 for T in subs(tuple(1<<i for i in range(6))):
  U=basis(T);q=data(U,2)
  if q is None:continue
  H[q]+=1
  ell,l,delta,w,D,s=q
  if w>6-2*ell and bad is None:bad=(U,q)
 print('all small pure full coefficient',sum(H.values()),'hist',sorted(H.items()))
 assert bad;print('negative omitting l from plane price',bad)
 # explicit nonsaturated row of rank two: D bound may fail.
 L=(tensor(1,1,2)^tensor(2,2,2),);U=null(L,6);q=data(U,2)
 print('rank-two single annihilator, delta nonzero',q)
 assert q[2]>0 and q[5]>q[0]-q[1]
 L3=(tensor(1,1,3)^tensor(2,2,3)^tensor(4,4,3),);q3=data(null(L3,9),3)
 print('negative FS without saturation',q3);assert q3[2]>0 and q3[4]<2*q3[0]-q3[1]
 # broader independent sample: generate U from explicit pure spanning sets
 rng=random.Random(1377);H=Counter()
 for h in (3,4,5,6):
  for i in range(400):
   rights=[tensor(rng.randrange(1,8),rng.randrange(1,1<<h),h)for _ in range(rng.randrange(h,3*h+1))]
   U=basis(rights);q=data(U,h)
   if q:H[h,q[2]==0]+=1
 print('random pure spanning trials',sorted(H.items()))
