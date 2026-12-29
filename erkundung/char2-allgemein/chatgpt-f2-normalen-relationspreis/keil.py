from functools import lru_cache
from itertools import product,combinations
import glue
@lru_cache(None)
def masks(P,Q,c1,c2):
 vals=[(a,b) for a,b in product(range(8),repeat=2) if (a or b) and not glue.dot(a,P) and not glue.dot(b,Q)]
 def allow(a,b):
  w1=tuple(0 if c==c1 else a for c in range(3));w2=tuple(0 if c==c2 else b for c in range(3))
  w=[(0,0,0),w1,w2,tuple(x^y for x,y in zip(w1,w2))]
  return sum(1<<i for i,(p,q,t) in enumerate(glue.KEYS) if all(not glue.dot(n,l) for n,l in zip(w[t],(p,q,p^q))))
 ar=[allow(a,b) for a,b in vals]
 # enough to use single or pair of scalar keil vectors with >=2 distinct nonzero normals
 ret={ar[i] for i,(a,b) in enumerate(vals) if len({a,b}-{0})>=2}
 ret|={ar[i]&ar[j] for i,j in combinations(range(len(vals)),2) if len(set(vals[i]+vals[j])-{0})>=2}
 # discard masks contained in another; any full mask lies in one maximal mask
 return tuple(sorted(x for x in ret if not any(x!=y and x&y==x for y in ret)))
