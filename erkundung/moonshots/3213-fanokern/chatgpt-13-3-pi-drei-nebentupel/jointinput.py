from pathlib import Path
import sys
import json
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from carrier import canon,generic_rank3
from normal import components
src=Path(sys.argv[1]);out=Path(sys.argv[2])
D=defaultdict(set)
for i,l in enumerate(open(src)):
 v=json.loads(l)
 assert v[12] and not v[11]
 K=v[8]; cert=v[-1]
 assert len(K)==2 and cert and len(cert)==4 and v[0]==v[1]
 assert v[2][:3]==[1,[2,2,0],[2,2,0]]
 s,T=components(0,K[1]);Z0=tuple(cert[-1])
 assert s and T[0] and s!=T[0]
 cur={Z0}
 while cur:
  nex=set()
  for Z in cur:
   if len(Z) in (3,4) and generic_rank3(Z):D[s,T[0],Z].add(i)
   if len(Z)<4:
    for x in range(1,64):
     B=canon(Z+(x,))
     if len(B)>len(Z):nex.add(B)
  cur=nex
with open(out,'w') as f:
 for (s,t,Z),ids in sorted(D.items()):
  f.write(' '.join(map(str,[s,t,len(Z),*Z,len(ids),*sorted(ids)]))+'\n')
print('joint cases',len(D),'by rank', {d:sum(len(Z)==d for s,t,Z in D) for d in (3,4)})
