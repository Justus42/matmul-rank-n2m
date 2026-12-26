import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import KEYS,rank
from collections import defaultdict,Counter
root=Path(__file__).resolve().parents[1]
ms=dict(map(json.loads,open(root/'input/rest.jsonl')))
rows=[]
for i,rs in map(json.loads,open(root/'input/rest-branches.jsonl')):
 for r in rs:
  assert r[0:2]==[5,'one']; rows.append((i,r))
assert len(rows)==8336 and len(ms)==196
GL=[]
for a,b,c in itertools.product(range(1,8),repeat=3):
 if rank((a,b,c))!=3:continue
 g=tuple((a if p&1 else 0)^(b if p&2 else 0)^(c if p&4 else 0)for p in range(8))
 if g[1]==1 and g[2]==2:GL.append(g)
# only transforms fixing native points P=1 Q=2; freely permute colors because full packets
def canon(S):
 return min(tuple(sorted((tuple(g[KEYS[j][0][c]]for c in pi),tuple(KEYS[j][1][c]for c in pi))for j in S))for g in GL for pi in itertools.permutations(range(3)))
keys={}
out=[]
for i,r in rows:
 a=ms[i];assert a[:2]==[1,2]
 C=tuple(KEYS[j]for j in r[3])
 j=keys.setdefault(C,len(keys));out.append((i,r,j))
with open(root/'work/scalar.in','w')as f:
 for S,j in keys.items():
  print(j,len(S),*(v for l,t in S for v in (l[0],l[1],t[0],t[1])),file=f)
with open(root/'work/orbits.jsonl','w')as f:
 for a in out:print(json.dumps(a,separators=(',',':')),file=f)
print('scalar orbits',len(keys),'rows',len(rows))
