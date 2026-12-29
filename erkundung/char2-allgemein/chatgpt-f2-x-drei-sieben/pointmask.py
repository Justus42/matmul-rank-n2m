"""Small capacity obstruction for two point carriers. No profile enumeration."""
from core import *
from collections import Counter
FR=list((p,q) for p in range(1,8) for q in range(1,8) if p!=q)
def Y(P,c):return ((0,P),(P,0),(P,P))[c]
def masks(P,c,b1,b2):
 p,q=Y(1,0);r,s=Y(2,c)
 Y1=path(p,q,b1&1,b1>>1,1);Y2=path(r,s,b2&1,b2>>1,1)
 B=(P,P<<3,P<<6);M=[]
 for i,(p,q)in enumerate(FR):
  for t,k in enumerate((Y1,Y2,Y1^Y2),1):
   if any(rem(path(p,q,x,y,1)^k,basis(B))==0 for x,y in product(range(2),repeat=2)):
    M.append((p,q,t))
 return frozenset(M)
def cap(K):return sum(min(2,sum((x,y)==(p,q)for x,y,t in K))for p,q in FR)
def independent(P,c,b1,b2):
 # pointwise, without Gaussian elimination: compare all visible colour points
 # modulo span of a new carrier point in each colour
 p,q=Y(1,0);r,s=Y(2,c)
 def triple(p,q,b):return (p if b&1 else 0,q if b>>1 else 0,(p^q)if ((b&1)^(b>>1)) else 0)
 y1=triple(p,q,b1);y2=triple(r,s,b2);out=set()
 for p,q in FR:
  for t,k in enumerate((y1,y2,tuple(a^b for a,b in zip(y1,y2))),1):
   for b in range(4):
    v=triple(p,q,b)
    if all((a^b)in (0,P)for a,b in zip(v,k)):out.add((p,q,t))
 return frozenset(out)
if __name__=='__main__':
 H=Counter();H0=Counter();w=None;bad=None
 for c,b1,b2,b3,b4 in product(range(2),range(1,4),range(1,4),range(1,4),range(1,4)):
  K=masks(4,c,b1,b2);L=masks(7,c,b3,b4)
  assert K==independent(4,c,b1,b2)and L==independent(7,c,b3,b4)
  s=cap(K&L);H[c,s]+=1
  if w is None or s>w[0]:w=(s,c,b1,b2,b3,b4,sorted(K&L))
  s0=cap(K|L);H0[s0]+=1
  if s0>=5 and bad is None:bad=(c,b1,b2,b3,b4,s0,sorted(K|L))
 print('POINT2 exact mask capacity',sorted(H.items()),'max witness',w)
 print('negative separated masks (union)',sorted(H0.items()),'witness',bad)
 assert w[0]<5 and bad
