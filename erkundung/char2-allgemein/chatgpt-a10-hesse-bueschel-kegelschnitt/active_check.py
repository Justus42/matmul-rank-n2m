# Direct weighted-defect rank test at real Hesse ordinary lines, independent
# from the proof via the two virtual conic points. F7 and F13 random/exact examples.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product
from random import Random
from collections import Counter
from points import Field
from finite_caps import data,cap
from cap5 import qrows
from conic_moments import null
rng=Random(519)
for p in (7,13):
 F=Field(p);P,N,H,M=data(F);B=[q for q in P if len(M[q])==3];R=[q for q in P if q not in B];Q={q:qrows(F,q) for q in P};H=[F.normal(h) for h in H]
 sq=lambda P:[P[i]*P[j]%p for i in range(3) for j in range(i,3)]
 tables=[]
 for l in range(8):
  S=[sq(q) for q in B if l in M[q]];assert len(S)==3
  tables.append({tuple(sum(c[i]*S[i][j] for i in range(3))%p for j in range(6)):c for c in product(range(p),repeat=3)})
 count=Counter();trials=0
 # Include examples giving rank 2 & actual missed line.
 examples=[((1,0,3),(1,0,5),(1,3,0),(1,1,0),(1,2,6)),((1,0,3),(1,0,5),(1,3,0),(1,6,0),(1,1,4))] if p==7 else []
 while trials<400:
  if examples:T=examples.pop()
  else:
   b=rng.choice([0,1,2,3,4]);T=tuple(rng.sample(B,b)+rng.sample(R,5-b))
  if not cap(F,T):continue
  rows=[];ids=[]
  for i,q in enumerate(T):
   j=next(j for j,x in enumerate(q) if x);inv=pow(q[j],-1,p)
   for u in Q[q]:rows.append(u);ids.append((i,inv*u[2*j]%p,inv*u[2*j+1]%p))
  ker=null(list(map(list,zip(*rows))),len(rows),p)
  if not ker:continue
  trials+=1;r=len(ker);assert r<=2
  for l in range(8):
   if any(l in M[q] for q in T):continue
   cols=[]
   for v in ker:
    w=[0]*6
    for a,(i,h1,h2) in zip(v,ids):
     q=T[i];den=F.dot(N[l],q);sc=a*(H[l][0]*h2-H[l][1]*h1)*pow(den,-1,p)%p
     w=[(x+sc*y)%p for x,y in zip(w,sq(q))]
    cols.append(tables[l][tuple(w)])
   for a in product(range(p),repeat=r):
    if not any(a):continue
    v=[sum(x*y[j] for x,y in zip(a,cols))%p for j in range(3)];assert sum(x!=0 for x in v)>=2,(T,l,a,v)
    count['nonzero at least 2']+=1
   if r==2:assert all(any(v[j] for v in cols) for j in range(3));count['all 3 coordinate functionals']+=1
 print('F',p,'caps with relation',trials,'weighted active-line tests',dict(count))
