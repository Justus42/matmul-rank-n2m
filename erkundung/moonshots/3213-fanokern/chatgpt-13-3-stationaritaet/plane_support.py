# Additional necessary conditions from the single-line projections.
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from count_remaining import candidates
from collections import Counter
from functools import lru_cache
from itertools import product

def rank(xs):
 p={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return len(p)
def norm(p,q):
 return next(n for n in range(1,8) if not ((n&p).bit_count()%2 or (n&q).bit_count()%2))
N={(p,q):norm(p,q) for p,q in product(range(1,8),repeat=2) if p!=q}
PATS={}
@lru_cache(None)
def dual(mems):
 ks=tuple(sum(1<<i for i,v in enumerate(mems) if v>>j&1) for j in range(3))
 return tuple(s for s in range(1,256) if all((s&k).bit_count()%2==0 for k in ks))
@lru_cache(None)
def axispossible(D,clauses):
 # D is R^perp as 8-bit values; moving axes are linear forms on it. Represent all by
 # ambient coordinate pair modulo R; the 32 distinct evaluation bit-tuples are exact.
 forms=tuple(sorted({sum(((s&z).bit_count()%2)<<j for j,s in enumerate(D)) for z in range(256)}))
 assert len(forms)==32
 for a in forms[1:]:
  for b in forms[1:]:
   if a==b:continue
   if all((((a|b) if typ==0 else a if typ==1 else b if typ==2 else a^b)>>j)&1 for j,typ in clauses):return True
 return False

def check(data):
 mems=tuple(v for v,lr in data);D=dual(mems)
 n=[N[lr] for v,lr in data]
 groups={g:sum(1<<i for i,h in enumerate(n) if h==g) for g in set(n)}
 points=set(range(1,8));clauses=[];cnt=0
 for g,mask in groups.items():
  K=[(i,s) for i,s in enumerate(D) if s&mask==s]
  if not K:continue
  cnt+=1
  if rank(s for _,s in K)>2:return 'line subspace dimension >2',0
  points={p for p in points if (p&g).bit_count()%2==1}
  if not points:return 'no common exterior packet point',0
  for j,s in K:
   X=[lr for i,(v,lr) in enumerate(data) if s>>i&1]
   P=[{(p,q,p^q)[c] for p,q in X} for c in range(3)]
   singles=[c+1 for c,ps in enumerate(P) if len(ps)==1]
   if len(singles)>1:return 'singleton (should be filtered)',0
   clauses.append((j,singles[0] if singles else 0))
 if not axispossible(D,tuple(sorted(clauses))):return 'moving-axis constraints fail',0
 return 'remains',len(points)

def main():
 h=Counter();S={False:set(),True:set()};P={False:0,True:0}
 for c,pts,data in candidates():
  why,n=check(data);h[why,n]+=1
  if why=='remains':
   S[True].add((c,pts));P[True]+=1
   if n>=2:S[False].add((c,pts));P[False]+=1
 print('plane-support filter actual assignments:',sorted(h.items()))
 print('remaining distinct/same points:',P,'support/point-type pairs:',{eq:len(x) for eq,x in S.items()},'support counts:',{eq:len({c for c,p in x}) for eq,x in S.items()})
 assert sum(h.values())==587190
if __name__=='__main__':main()
