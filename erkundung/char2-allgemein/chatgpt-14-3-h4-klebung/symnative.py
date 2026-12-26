import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eta import *
ms=dict(map(json.loads,open('input/in-old.jsonl')))
lookup={}
for i,r,j,P,UB,ids in map(json.loads,open('input/fixed-map.jsonl')):
 for id in ids:lookup[id]=(i,r)
G={}
for id,k,n,b,w,BR,keys,pats in map(json.loads,open('graphs.jsonl')):
 if id not in (890,898,904,907,908,909):continue
 i,r=lookup[id];a=ms[i]
 C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3));nat=[]
 for e,p in ((1,1),(2,2)):
  for c in range(3):
   q,K=solve(sv(C[c],e,5),[wd(p,x,5)for x in U])
   nat.append(image(U,q))

 key=(tuple(nat),tuple((c,tuple(map(tuple,row)))for c,row in BR),tuple(map(tuple,keys)))
 G.setdefault(key,[]).append(id)
with open('symkeys.txt','w')as f:
 for (nat,BR,keys),ids in G.items():
  print(len(ids),*ids,*nat,len(BR),*(x for c,row in BR for x in (c,*(y for z in row for y in z))),len(keys),*(x for row in keys for x in row),file=f)
print('distinct label-key graphs',len(G), 'groups sizes',[len(v)for v in G.values()])
