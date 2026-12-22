# independent necessary class-quotient test for the two visible colours
from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json
from pathlib import Path
P=Path(__file__).resolve().parent
models=[json.loads(l) for l in (P/'models.jsonl').read_text().splitlines()]
def bas(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def rank(xs):return len(bas(xs))
def mod(p,L):
 if p>>(L.bit_length()-1)&1:p^=L
 q=0;jj=0
 for j in range(3):
  if j==L.bit_length()-1:continue
  if p>>j&1:q|=1<<jj
  jj+=1
 return q
@lru_cache(None)
def visible(i,c,KK,flag,U,r_c):
 v=models[i];roles,t,reps=v[15][c];assert t==0
 car={}
 for u,rep in reps:
  if rep.bit_count()==1:
   j=rep.bit_length()-1
   L,bits=roles[j];assert L==u
   car[L]=bits
 assert len(car) in (1,2)
 # High capacity models feature only ordinary point-specific slots at P,Q,
 # and the forced slots (U,3) or (V,1),(W,2).
 assert sorted(roles)==sorted([[p,0] for p in range(1,8)]+[[1,1],[2,2]]+[[L,bits] for L,bits in car.items()])
 nr=8-r_c
 if nr<flag:return ()
 # ranges on the number of new pure rights: an active row at L contributes one
 # free tensor at L, and at forced L one fixed extra right direction is possible.
 pt={p:[] for p in range(1,8)}
 for p,q,k,x,y in KK:
  L=(p,q)[c];cross=(q,p)[c];pt[L].append(mod(cross,L))
 rang=[]
 for p,ls in pt.items():
  maxd=min(len(ls)//2,len(ls)-max(Counter(ls).values(),default=0))+(p in car)
  rang.append(range((1 if flag and p==U else 0),maxd+1))
 out=[]
 for dd in product(*rang):
  if sum(dd)!=nr:continue
  d=[0]+list(dd);off=[0]*8;cur=0
  for p in range(1,8):off[p]=cur;cur+=2*d[p]
  for nz in product(*[(1,) if flag and L==U else (0,1) if d[L] else (0,) for L in car]):
   nn=dict(zip(car,nz))
   # if carrier projects to zero, no extra free dimension at that point.
   if any(d[L]>min(len(pt[L])//2,len(pt[L])-max(Counter(pt[L]).values(),default=0))+nn[L] for L in car):continue
   cand=[]
   for p,q,k,x,y in KK:
    R=(p,q)[c];cross=(q,p)[c];ac=k>>c&1;other=k>>(1-c)&1;b=k>>2
    fixed=0;ok=True
    for L,role in car.items():
     g=(1 if ac and role&1 else 0)^(2 if b and role&2 else 0)
     coeff=0
     if R!=L:
      if g not in (0,L,R,R^L):ok=False;break
      coeff=int(g in (R,R^L))
     else:
      if g not in (0,R):ok=False;break
     direction=(cross if coeff else 0)^(1 if other and role&1 else 0)^(2 if b and role&2 else 0)
     if nn[L]:fixed^=mod(direction,L)<<off[L]
    if not ok:break
    z=(x,y)[c]
    # At R=U, the free pure part has chi exactly equal to the endpoint bit:
    # all other pure point contributions have chi=0.
    cand.append([fixed^sum(mod(cross,R)<<(off[R]+2*j) for j in range(d[R]) if u>>j&1)
                 for u in range(1<<d[R]) if not(flag and R==U) or (u&1)==z])
   if not ok or not all(cand):continue
   if rank(x for a in cand for x in a)<cur:continue
   # Rado necessary subset rank upper bound for one choice per key.
   # It also bounds the rank of the full target if there are extra rows.
   groups=[list(bas(a).values()) for a in cand]
   n=len(KK)
   yes=True
   for mask in range(1<<n):
    if n-mask.bit_count()>=cur:continue
    if rank(x for j,a in enumerate(groups) if mask>>j&1 for x in a)+n-mask.bit_count()<cur:
     yes=False;break
   if yes:out.append((tuple(d),tuple(sorted(nn.items()))))
 return tuple(out)
