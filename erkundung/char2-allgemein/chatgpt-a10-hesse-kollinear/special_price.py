# Direct finite geometry cross-check for the special supporting line x=0.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from points import Field
from finite_caps import data
from itertools import combinations
from collections import Counter
for F in [Field(2,True),Field(7)]:
 P,N,H,M=data(F);L=[F.normal(n) for n in N];H=[F.normal(h) for h in H];hc=H[0];C=(1,0,0)
 On={p for p in P if not F.dot(p,C)};Ksets=[set(x) for x in combinations(On,4)]
 meet={frozenset([a,b]):F.normal(F.cross(a,b)) for a,b in combinations(P,2)}
 def I(a,b):return meet[frozenset([a,b])]
 Co=Counter();mins={}
 for tri in combinations(P,3):
  cor={I(a,b) for a,b in combinations(tri,2)}
  if len(cor)!=3:continue
  foreign={i for i in range(2,8) if L[i] in tri};nc=len(foreign)
  req={i:{I(L[i],a) for a in tri} for i in range(2,8) if i not in foreign}
  if any(len(s)!=3 for s in req.values()):continue
  labels={p:{H[i] for i,s in req.items() if p in s} for p in set().union(*req.values())}
  if any(p not in On and len(h)>1 for p,h in labels.items()):continue
  assert nc<=2 and all(L[i] not in tri for i in (0,1))
  # U,V each needs two pure off-C marks not conflicting with foreign marks.
  opts=[]
  for i in (0,1):
   cand={I(L[i],a) for a in tri}-On
   cand={p for p in cand if p not in labels or labels[p]=={hc}}
   opts.append(list(combinations(cand,2)))
  if not all(opts):continue
  for K in Ksets:
   # count proof lower directly, not optimization of actual mark choices
   b=sum(p in labels and len(M[p])==3 for p in On)
   c=len(cor&On)
   if nc==0:
    if C in tri:low=(18-3*b-3)+(3+b)+3+3+1 # conservatively only 3 nonpure K, pure side 3
    else:low=(18-3*b-3)+(len(K)+b)+3+(3-c)
   elif nc==1:
    E=L[next(iter(foreign))];r=I(E,C);other=next(p for p in On if len(M[p])==3 and p!=r)
    hit=int(other in labels);corner_out=int(any(F.dot(p,E)!=0 and p not in On for p in cor))
    low=6+(10-3*hit-2)+3+len(K)+hit+corner_out
   else:
    e,f=sorted(foreign);same=H[e]==H[f];low=(10+2+3 if same else 9+3+2)+len(K)+2
   assert low>=20,(F.q,K,tri,nc,b,c,low)
   Co[nc]+=1;mins[nc]=min(mins.get(nc,99),low)
 print('F',F.q,'special line configurations',sorted(Co.items()),'lower minima',sorted(mins.items()))
