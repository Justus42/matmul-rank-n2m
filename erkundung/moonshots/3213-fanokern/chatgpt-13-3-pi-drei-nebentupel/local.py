from functools import lru_cache
from itertools import product,combinations_with_replacement
from collections import defaultdict
def tensor(p,q):return sum(q<<(2*i) for i in range(3) if p>>i&1)
def span2(p,q):return {0,p,q,p^q}
def bits(n):return [i for i in range(n.bit_length()) if n>>i&1]
@lru_cache(None)
def masks_for(P,Q,B,W,d,n1,n2):
 h=1+(d==2); gap=B-W
 # Direct in the label quotient: there can be no further nonzero simple labels than the projected ones.
 if (n1!=0)+(n2!=0)==h and (h==1 or n1!=n2) and (d!=1 or P==Q):
  out=[]
  for l in range(1<<h):
   x=(tensor(P,n1) if l&1 else 0)^(tensor(Q,n2) if l&2 else 0)
   out.append(sum(1<<r for r in range(1,8) if any(tensor(r,n)==x for n in range(4))))
  return ((tuple(out),None),)
 if gap>1:
  return None # handled explicitly as a relaxation by the caller
 # Exact DP for gap=0,1. Order of extra pure left points irrelevant.
 result={}
 for extras in combinations_with_replacement(range(1,8),gap):
  pts=extras+(P,)+((Q,) if h==2 else ())
  N=1<<(gap+h)
  G=[(tensor(P,n1) if a>>gap&1 else 0)^(tensor(Q,n2) if h==2 and a>>(gap+1)&1 else 0) for a in range(N)]
  # Store only possible representatives for nonzero labels, plus dependence candidates.
  imask=0; idep=0
  for a in range(1,N):
   if not G[a]:idep|=1<<a
   if a>>gap:
    for R in range(1,8):
     if any(tensor(R,n)==G[a] for n in range(4)):imask|=1<<(8*a+R)
  roles={}
  for p,coeff in product(range(1,8),range(N)):
   m=imask; k=idep
   for a in range(1,N):
    F=0
    for i,pt in enumerate(pts):
     if (a&coeff)>>i&1:F^=pt
    if F not in (0,p):k&=~(1<<a)
    if a>>gap:
     for R in range(1,8):
      if F not in span2(R,p):m&=~(1<<(8*a+R))
   roles.setdefault((m,k),(p,coeff))
  # Intersection states. Zero coeff role is identity, padding to W valid.
  dp={(imask,idep):()}
  for j in range(W):
   new=dict(dp)
   for (m,k),v in dp.items():
    for (a,b),role in roles.items():
     if (m&a,k&b) not in new:new[m&a,k&b]=v+(role,)
   if len(new)==len(dp):break
   dp=new
  for (m,k),v in dp.items():
   if k:continue
   masks=[254]
   for l in range(1,1<<h):
    x=0
    for a in range(l<<gap,(l+1)<<gap):x|=(m>>(8*a))&254
    masks.append(x)
   if d==1 and not(masks[1]>>Q&1):continue
   # retain exact witness padded by (1,0) per independent pure basis coordinate.
   result.setdefault(tuple(masks),(extras,v+((1,0),)*(W-len(v))))
 return tuple(result.items())
