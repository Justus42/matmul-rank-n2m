# Independent point-fiber ranks on actual finite projective lines.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from points import Field
from itertools import product,combinations
from collections import Counter,defaultdict

def basis(F,rows):
 B=[];r=0
 for v in rows:
  rr=F.rank(B+[v]);
  if rr>r:B.append(v);r=rr
 return B

def info(F):
 P=F.pts();mu=[t for t in range(F.q) if F.mul(F.mul(t,t),t)==1]
 true=[(0,1,0),(0,0,1)]+[(1,u,v) for u,v in product(mu,repeat=2) if u!=v]
 special=[(1,0,0)]+[(1,u,u) for u in mu]
 true=set(F.normal(n) for n in true);special=set(F.normal(n) for n in special)
 star=(0,1,F.neg(1));B={p for p in P if sum(not F.dot(n,p) for n in true)==3}|{star}
 fib={};qrows={};vrows={}
 for p in P:
  x,y,z=p;X0=y;X1=x;X2=F.add(y,z)
  f1=F.sum([F.scale(3,F.mul(X0,X0)),F.scale(-3,F.mul(X0,X2)),F.mul(X2,X2)])
  f21=F.neg(F.mul(X1,X1));f22=F.sub(F.mul(X0,X0),F.mul(X0,X2))
  ker=[u for u in product(range(F.q),repeat=3) if F.mul(f1,u[0])==F.mul(X1,u[2]) and F.add(F.mul(f21,u[0]),F.mul(f22,u[1]))==F.mul(X2,u[2])]
  fb=basis(F,ker);fib[p]=fb
  qrows[p]=[[F.mul(s,h) for s in p for h in u[:2]]+[u[2]] for u in fb]
  vrows[p]=[[F.mul(s,t) for s in p for t in q] for q in qrows[p]]
 hist=Counter();counts=Counter();weak=Counter()
 for n in P:
  L=[p for p in P if not F.dot(p,n)];e=len(B&set(L));sp=star in L
  if n in true:typ='ordinary';d=0;assert e==3 and not sp
  elif n in special:typ='special';d=1;assert e==3 and sp
  else:
   assert e<=1
   typ='other P*' if sp else ('other B' if e else 'other zero');d=3 if sp or not e else 2
  hist[typ]+=1
  # For the two moment constraints, full independence on all subsets up to thresholds.
  for s in range(1,min(d+3,len(L)+1)):
   for T in combinations(L,s):
    q=sum([qrows[p] for p in T],[]);assert F.rank(q)==len(q),(F.q,n,T,'q',typ)
    counts['q']+=1
  for s in range(1,min(d+4,len(L)+1)):
   for T in combinations(L,s):
    v=sum([vrows[p] for p in T],[]);assert F.rank(v)==len(v),(F.q,n,T,'v',typ)
    counts['v']+=1
  # Exact minimum on small q, including the first admissible support.
  if d+3<=len(L):
   can=False
   for T in combinations(L,d+3):
    q=sum([qrows[p] for p in T],[])
    if F.rank(q)<len(q):can=True;break
   assert can
  if d+4<=len(L):
   can=False
   for T in combinations(L,d+4):
    v=sum([vrows[p] for p in T],[])
    if F.rank(v)<len(v):can=True;break
   assert can
  # Counterprobe: deleting the G coordinates admits a smaller relation on special lines.
  if typ=='special':
   for T in combinations([p for p in L if p!=star],3):
    v=sum([qrows[p] for p in T],[])
    if F.rank([r[:-1] for r in v])<len(v) and F.rank(v)==len(v):weak['q, three points, drop G']+=1
 print('F',F.q,'lines',sorted(hist.items()),'independent subset checks',sorted(counts.items()),'counterprobe',dict(weak))
 assert weak
for F in (Field(2,True),Field(7)):
 info(F)
