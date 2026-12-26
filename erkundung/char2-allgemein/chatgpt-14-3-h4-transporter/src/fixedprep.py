import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from globaltest import *
from fixedgraphs import localbasis
from collections import Counter
root=Path(__file__).resolve().parents[1]
ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
rows=list(map(json.loads,open(root/'work/plane-rest.jsonl')))
out=[];N=0;counts=Counter()
with open(root/'work/fixed.in','w')as f:
 for idx,r,si,P,Us in rows:
  for UB0 in Us:
   UB=tuple(UB0)
   a=ms[idx];k=r[2];assert k==1;s=tuple(r[3]);W=tuple(tuple(v)for v in r[4]);B=tuple(a[3]);w=tuple(a[4])
   ids=[]
   ls=tuple(relation_patterns(a,s,c)for c in range(3));ga=(1,2,3);gb=(0,0,0)
   rb=tuple(rbar_table(a[0],a[1],a[5][c])for c in range(3))
   Gs=[localbasis(ls[c],coeff(a,ga,gb,c),5,B[c]-w[c],B[c],k,rb[c],2,False,UB)for c in range(3)]
   for G in itertools.product(*Gs):
    if not pure_overlap(tuple(z[:4]for z in G),5,k):counts['pure']+=1;continue
    rr=basis(x&32767 for _,_,R,_,_ in G for x in R)
    if len(rr)>14-k:counts['width']+=1;continue
    lowtw=kernelimg((part(x,5,2,False),part(x,5,2,True))for x in rr)
    if len(lowtw)>5-k or any(rank(reducev(x,lowtw)for x in B0)<1+k for B0 in W):counts['twist']+=1;continue
    N+=1;ids.append(N)
    print(N,k,len(s),*B,*w,file=f)
    print(*UB,file=f)
    print(*[x if x is not None else -1 for C in rb for P0 in C for x in P0],file=f)
    print(len(W),*[x for B0 in W for x in (len(B0),*B0)],file=f)
    BR=[(c,R)for c,Gc in enumerate(G)for R in Gc[4]]
    # encode only affine relation baserows; all seven slots incl zero right
    print(len(BR),file=f)
    for c,R in BR:print(c,*(x for z in R for x in z),file=f)
    for j in s:
     l,ts=KEYS[j];tw=three_twists(a[0],a[1],a[7],a[8],a[9],j,ga,gb,5)
     print(j,l[0],l[1],ts[0],ts[1],*tw,file=f)
    patterns=[]
    for g,t,d,pats in P:
     if pats and pats[0]=='relaxed':patterns.append((g,t,-1,pats[1],pats[2]))
     else:patterns.extend((g,t,len(v),*v)for v in pats)
    print(len(patterns),file=f)
    for v in patterns:print(*v,file=f)
   out.append((idx,r,si,P,UB,ids))
print('rawprep reps',len(rows),'graphs',N,'reject',dict(counts))
with open(root/'work/fixed-map.jsonl','w')as f:
 for a in out:print(json.dumps(a,separators=(',',':')),file=f)
