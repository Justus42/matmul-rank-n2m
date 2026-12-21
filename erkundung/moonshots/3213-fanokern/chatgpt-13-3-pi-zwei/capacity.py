#!/usr/bin/env python3
"""Conservative point-capacity screen, only the seven k=10 lines."""
from itertools import product
from ast import literal_eval
import re,sys,json
from functools import lru_cache
from collections import Counter
masks=(0,3,5,6,7)
rank={0:0,3:1,5:1,6:1,7:2}
Y=[t for t in product(range(4),repeat=3) if sum(t)<=3]
@lru_cache(None)
def poss(beta,w,ymx,n):
 for trans in product(masks,repeat=3):
   G=[max(0,16+b-3*x-3*rank[t]) for b,x,t in zip(beta,w,trans)]
   if sum(G)>ymx:continue
   for nz in product(*[[t for t in masks if p&t==p] for p in trans]):
    if (nz[0]|nz[1]|nz[2])!=7 or sum(rank[t] for t in nz)<3:continue
    omega=0; ys=[0,0,0];used=0
    for j in (1,2,4):
      d=[c for c in range(3) if nz[c]&j]
      if len(d)<2:continue
      used+=1
      cap=[(1 if trans[c]&j else 2 if beta[c]==w[c] else 3 if beta[c]==w[c]+1 else 7) for c in d]
      cap.sort()
      omega+=min(42,cap[0]*cap[1])
      if len(d)==2:ys[3-sum(d)]+=cap[0]
    if used<2 or omega<n-ymx:continue
    if any(n-sum(y)<=omega and sum(y)<=ymx and all(z<=v<=x for z,v,x in zip(G,y,ys)) for y in Y):return True
 return False

def parts(n):
    for a in range(n+1):
      for b in range(n+1-a):
        yield (a,b,n-a-b)
H=Counter()
out=open(sys.argv[2],'w')
for l in open(sys.argv[1]):
 k,j=map(int,l.split()[:2])
 r,e,b,ws=literal_eval('('+re.sub(r'\) \(', '), (', re.sub(r'\) (\d) \(',r'), \1, (',l.split(' ',2)[2].strip()))+')')
 ymx=0 if any(e) else 3
 keep=[]
 for w in ws:
   F=[]
   for more in parts(23-sum(r)):
    beta=tuple(x+y for x,y in zip(r,more))
    for ww in product(*(range(v,v+c+1) for v,c in zip(w,more))):
      if sum(ww)<13 or any(x>13 for x in ww):continue
      if poss(beta,ww,ymx,18-k):F.append((beta,ww))
   if F:keep.append((w,F))
 if keep:
   H[k,j]+=1
   print(json.dumps([k,j,r,e,b,keep],separators=(',',':')),file=out)
 if k>=9:
   print(k,j,r,e,b,len(ws),'->',len(keep),[x[0] for x in keep])
print('Reste',sorted(H.items()))
