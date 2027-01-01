import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from points import Field
from finite_caps import data,g,cap
from itertools import combinations,product
from collections import Counter

def basis(F,rows):
 B=[];r=0
 for v in rows:
  rr=F.rank(B+[v]);
  if rr>r:B.append(v);r=rr
 return B

def qrows(F,p):
 x,y,z=p;X0=y;X1=x;X2=F.add(y,z)
 f1=F.sum([F.scale(3,F.mul(X0,X0)),F.scale(-3,F.mul(X0,X2)),F.mul(X2,X2)])
 f21=F.neg(F.mul(X1,X1));f22=F.sub(F.mul(X0,X0),F.mul(X0,X2))
 if not (X1 or X2):return [[0]*6+[1]]
 # use only normalized h candidates: at ordinary points kernel line or plane;
 # testing q-rank gives an independent calculation of all relation dimensions.
 rows=[]
 for h in [(1,t) for t in range(F.q)]+[(0,1)]:
  t=g(F,p,h)
  if t is not None:rows.append([F.mul(a,b) for a in p for b in h]+[t])
 return basis(F,rows)

def check(F,full=False):
 P,N,H,M=data(F);B=[p for p in P if len(M[p])==3];star=(0,1,F.neg(1));D=[p for p in P if len(M[p])==2];Q={p:qrows(F,p) for p in P};R=[p for p in P if p not in B];
 B9=B+[star];assert not any(cap(F,T) for T in combinations(B9,5))
 def rs(T):
  rows=sum([Q[p] for p in T],[]);return len(rows)-F.rank(rows)
 ct=Counter();r2=Counter();inc=Counter();examples={}
 # Complete only the potentially rank-two strata by theorem; full on F4 optional.
 for b in ([0,1,2,3,4] if full else [3,4]):
  for U in combinations(B,b):
   if not cap(F,U):continue
   for V in combinations(R,5-b):
    T=U+V
    if not cap(F,T):continue
    r=rs(T);ct[(b,r)]+=1;assert r<=2
    if r==2:
     assert b>=3 and star not in T
     # Check local projected support for the kernel (rank of relation projection via deleting fiber).
     local=[r-rs(tuple(q for q in T if q!=p)) for p in T]
     assert sum(x==2 for x in local)>=3, (T,local)
     # active true line can only avoid K. Register complements and true incidences.
     misses=tuple(i for i in range(8) if all(i not in M[p] for p in T))
     inc[(b,len(misses),len(set().union(*(M[p] for p in U))),sum(len(M[p]) for p in V),tuple(sorted(local)))]+=1
     if len(misses):examples.setdefault((b,len(misses)),T)
 print('F',F.q,'cap5 relation dimensions',sorted(ct.items()),'rank2',sorted(inc.items()),'examples',examples)
if __name__=="__main__":
 for F in (Field(2,True),Field(7)):
  check(F,F.q==4)
