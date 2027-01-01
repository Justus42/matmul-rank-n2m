# Finite-field structural check of special split in F13. Exhaustive over admissible
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
# four-caps of chosen class and triangles after the foreign-point necessities.
from finite_caps import check,cap
from points import Field
from itertools import combinations,product
from collections import Counter,defaultdict
F=Field(13);P,N,H,M,Ksplit=check(F);L=[F.normal(n) for n in N];pids={p:i for i,p in enumerate(P)};LineSets={l:{p for p in P if not F.dot(p,l)} for l in P};H=[F.normal(h) for h in H];h=H[0]
meet={frozenset([a,b]):F.normal(F.cross(a,b)) for a,b in combinations(P,2)}
def I(a,b):return meet[frozenset([a,b])]
C=Counter();mins={};tri_good=[]
for tri in sorted({tuple(sorted((L[i],L[j],b))) for i,j in combinations(range(2,8),2) for b in P if b not in L}):
 corners={I(a,b) for a,b in combinations(tri,2)}
 if len(corners)!=3:continue
 co={i for i,l in enumerate(L) if l in tri};foreign=co-{0,1}
 # first-stage necessity for foreign lines not in triangle
 req={i:{I(L[i],a) for a in tri} for i in range(2,8) if i not in foreign}
 if any(len(v)!=3 for v in req.values()):continue
 mark=defaultdict(set)
 for i,v in req.items():
  for p in v:mark[p].add(H[i])
 # C/C' coincident is excluded structurally, tested separately below.
 tri_good.append((tri,corners,co,foreign,mark))
print('triangles after foreign distinct intersections',len(tri_good))
for K in Ksplit:
 for tri,corners,co,foreign,mark in tri_good:
  # conflict at any nondefective 1D noncorner
  if any(len(hs)>1 and p not in K and p not in corners for p,hs in mark.items()):continue
  # check exact geometric exclusions for coincidences
  assert not co.intersection({0,1}), (K,tri,co)
  assert len(foreign)==2
  sbase=[p for p in P if len(M[p])==3 and not (M[p]&{0,1})]
  assert all(any(p in K and i in M[p] for p in sbase) for i in foreign)
  assert all(sum(i in M[p] for i in foreign)<=1 for p in sbase)
  opts=[]
  for i in [0,1]:
   cand={I(L[i],a) for a in tri}|(K&LineSets[L[i]])
   cand={p for p in cand if p in K or p in corners or not mark.get(p) or mark[p]=={h}}
   opts.append(list(combinations(cand,3)))
  if not all(opts):C['ordinary capacity']+=1;continue
  for U,V in product(*opts):
   labels={p:set(hs) for p,hs in mark.items()}
   for p in K|set(U)|set(V):labels.setdefault(p,set()).add(h)
   inside=set().union(*(LineSets[L[i]] for i in foreign)) if foreign else set()
   outside=sum(F.rank(list(hs)) for p,hs in labels.items() if p not in inside)+len(corners-inside)
   if len(foreign)==0:lower=outside
   elif len(foreign)==1:lower=outside+9
   else:
    i,j=sorted(foreign);lower=outside+(16 if H[i]==H[j] else 15)
   k=len(foreign);C[f'{k} coincidences']+=1;mins[k]=min(mins.get(k,999),lower)
   if lower<=19:
    assert k==0
    assert K<=set().union(*(LineSets[a] for a in tri));assert all(p in labels for p in P if len(M[p])==2)
    assert lower==19;C['pole equality']+=1
print('special split price stages',sorted(C.items()),'minima',sorted(mins.items()))
