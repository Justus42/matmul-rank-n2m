from itertools import product
from mu import basis,red,dot,cross
from sat8 import models,rref,ker
from field import fbas
def subspaces(n):
 curr={()};all=set(curr)
 for d in range(1,n+1):
  curr={rref(s+(x,)) for s in curr for x in range(1,1<<n) if red(x,basis(s))}
  all|=curr
 return all
ss=subspaces(6)
assert len(ss)==2825
D=set()
for M in ss:
 if not 1<=len(M)<=5:continue
 if any(all(((m&7) if a&1 else 0)^((m>>3) if a&2 else 0)==0 for m in M) for a in (1,2,3)):continue
 # generic row rank, alpha degree 7 > minor degree 3
 rr=[[(m>>j&1)|((m>>(3+j)&1)<<1) for m in M] for j in range(3)]
 if len(fbas(rr))!=3:continue
 S=sum(len(basis(dot(p,m&7)|(dot(p,m>>3)<<1) for m in M)) for p in range(1,8))
 if 30+len(M)-S>=23:D.add(M)
D0={M for M,t in models()}
assert D==D0
print('sat8 normal forms independent enumeration',len(ss)-2,len(D))
def pure_rank(a,b,al,be):
 # tuple 17 coordinates, F_i and phi1,phi2
 R=[(1<<(4*i))|((al>>i&1)<<15)|((be>>i&1)<<16) for i in range(3)]
 out=[]
 for p in range(1,8):
  X=ker(R+[1<<15 for _ in [0] if a!=p]+[1<<16 for _ in [0] if b!=p]+[n<<(3*i) for i in range(5) for n in range(1,8) if not dot(n,p)],17)
  for x in X:out.append(sum(x<<(17*j) for j in range(3) if p>>j&1))
 return len(basis(out))
print('D2 pure ranks',[(a,b,al,be,pure_rank(a,b,al,be)) for a,b,al,be in [(7,7,0,0)]+[(3,5,al,be) for al,be in product((0,4),(0,2))]+[(3,7,al,0) for al in (0,4)]])
