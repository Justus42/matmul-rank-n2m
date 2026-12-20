from local import *
from pathlib import Path
Z=set()
for p in (f"s{i}.json" for i in range(6)):
 S=read(p)
 for l,d in read_cuts(p)["best"]:
  Q=induced(S,l,d)
  for R in [settle(Q),settle(comp(Q,0)),settle(comp(Q,1)),settle(comp(Q,2))]:
   assert len(R)==75
   Z.add(tuple(sorted(R)))
with open("starts.txt","w") as f:
 print(len(Z),file=f)
 for S in sorted(Z):
  for t in S:print(*t,file=f)
