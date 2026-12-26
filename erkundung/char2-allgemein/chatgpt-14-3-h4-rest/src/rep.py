import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from globaltest import *
from collections import Counter
root=Path(__file__).resolve().parents[1]
ms=dict(map(json.loads,open(root/'input/rest.jsonl')))
GL=[tuple(XOR(v[j]for j in range(3)if p>>j&1)for p in range(8))for v in itertools.product(range(1,8),repeat=3)if rank(v)==3]
def normmap(A):return (0,)+tuple(next(wedge(A[p],A[q])for p,q in itertools.permutations(range(1,8),2)if wedge(p,q)==n)for n in range(1,8))
def canon(a,s,k,P,W):
 ret=None
 # use P,Q fixed; allow simultaneous color permutation of all data; no packet swap.
 for A in GL:
  if A[1]!=1 or A[2]!=2:continue
  norm=normmap(A);sig=(norm[2+4*a[8]],norm[1+4*a[9]])
  for pi in itertools.permutations(range(3)):
   kk=tuple(sorted((tuple(A[KEYS[j][0][c]]for c in pi),tuple(KEYS[j][1][c]for c in pi))for j in s))
   PP=[]
   for g,t,d,ps in P:
    if ps and ps[0]=='relaxed':PP.append((g,t,d,tuple(ps)))
    else:PP.append((g,t,d,tuple(sorted(tuple(sorted(7*pi.index(v//7)+A[v%7+1]-1 for v in pat))for pat in ps))))
   x=(k,tuple(PP),tuple(a[3][c]for c in pi),tuple(a[4][c]for c in pi),tuple(a[5][c]for c in pi),sig,kk)
   if ret is None or x<ret:ret=x
 return ret
Q={(i,tuple(r[3]),r[2]):P for i,r,j,P in map(json.loads,open(root/'work/quot-rest.jsonl'))}
memo={};out=[]
for idx,r,si,P,ids in map(json.loads,open(root/'work/joint-rest.jsonl')):
 key=(idx,tuple(r[3]),r[2]);P=Q.get(key)
 if P is None:continue
 a=ms[idx];can=canon(a,r[3],r[2],P,r[4])
 if can not in memo:memo[can]=(idx,r,si,P)
 out.append((idx,r,si,P,memo[can][:3]))
print('representatives',len(memo),'branches',len(out), 'kap/k',Counter((17-len(r[3]),r[2])for i,r,j,P in memo.values()))
with open(root/'work/rep-input.jsonl','w')as f:
 for a in memo.values():print(json.dumps(a,separators=(',',':')),file=f)
with open(root/'work/rep-map.jsonl','w')as f:
 for a in out:print(json.dumps(a,separators=(',',':')),file=f)
