from functools import lru_cache
from itertools import product
import glue
@lru_cache(None)
def subspaces(B):
 # element a|(b<<3); all subspaces of allowable scalar pair space
 Q={frozenset([0])};front=list(Q)
 for T in front:
  for v in B:
   if v not in T:
    S=frozenset(T|{x^v for x in T})
    if S not in Q:Q.add(S);front.append(S)
 return tuple(sorted(Q,key=lambda S:tuple(sorted(S))))
@lru_cache(None)
def masks(P,Q,c1,c2,strict=True):
 B=tuple(a|(b<<3) for a,b in product(range(8),repeat=2) if not glue.dot(a,P) and not glue.dot(b,Q))
 ret=set()
 for S in subspaces(B):
  if len(S)==1:continue
  # exact weighted scalar masks; each reference has a nonzero keil in strict branch
  if strict and (not any(x&7 for x in S) or not any(x>>3 for x in S)):continue
  W=[]
  for x in S:
   a,b=x&7,x>>3
   w1=tuple(0 if c==c1 else a for c in range(3));w2=tuple(0 if c==c2 else b for c in range(3))
   W.append(((0,0,0),w1,w2,tuple(i^j for i,j in zip(w1,w2))))
  ns={n for w in W for d in (1,2) for n in w[d]}-{0}
  if len(ns)<2:continue
  nz=[any(any(w[d]) for w in W) for d in range(4)]
  ma=0;pts=[p for p,t in [(P,1),(Q,2)] if nz[t]]
  for i,(p,q,t) in enumerate(glue.KEYS):
   if all(not glue.dot(n,l) for w in W for n,l in zip(w[t],(p,q,p^q))):
    ma|=1<<i
    if nz[t]:pts.extend((p,q))
  if strict and glue.rank(pts)<=2:continue
  ret.add(ma)
 return tuple(sorted(x for x in ret if not any(x!=y and x&y==x for y in ret)))
if __name__=='__main__':
 import joint
 for P,Q in [(1,1),(1,2)]:
  for c1,c2 in [(0,0),(0,1)]:
   ms=masks(P,Q,c1,c2)
   print(P,Q,c1,c2,len(ms),sorted(set(joint.cap(m) for m in ms)))
