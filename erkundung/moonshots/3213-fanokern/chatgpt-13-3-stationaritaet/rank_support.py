# Combined coefficient-space ranks for the retained (7,7,7) assignments.
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from count_remaining import candidates
from collections import Counter
from functools import lru_cache
from itertools import product

def basis(cols):
 p={}
 for x in cols:
  while x:
   k=x.bit_length()-1
   if k in p:x^=p[k]
   else:p[k]=x;break
 return sorted(p.values(),reverse=True)
def rk(xs):return len(basis(xs))
def ten(p,x,n=8):return ((x if p&1 else 0)^((x<<n) if p&2 else 0)^((x<<(2*n)) if p&4 else 0))
def wedge(p,x):return sum((((p>>i & 1)*(x>>j & 1))^((p>>j & 1)*(x>>i & 1)))<<k for k,(i,j) in enumerate(((0,1),(0,2),(1,2))))
@lru_cache(None)
def coef(mems):
 R=basis(sum(1<<i for i,v in enumerate(mems) if v>>j&1) for j in range(3))
 out=[]
 for i in range(8):
  x=1<<i
  for a in R:x=min(x,x^a)
  out.append(x)
 assert rk(out)==5
 return out

def check(data):
 cs=coef(tuple(v for v,lr in data));P=[lr for v,lr in data]
 L=[ten(p,c) for (a,b),c in zip(P,cs) for p in (a,b)]
 k=rk(L)
 if k not in (12,13):return 'coefficient evaluation rank',k,0,0
 W=[rk(ten((p,q,p^q)[d],c) for (p,q),c in zip(P,cs)) for d in range(3)]
 if any(w>7 or w<7-(13-k) for w in W):return 'right color rank',k,0,0
 B=rk(ten(p,ten(p,c),24) for (a,b),c in zip(P,cs) for p in (a,b,a^b))
 if B>21 or B<21-(13-k):return 'pure image rank via f1',k,0,B
 # Psi: apply wedge to outer and the first A-coordinate of each right vector.
 out=rk(ten(wedge(p,q),c) for (a,b),c in zip(P,cs) for p in (1,2,4) for q in (a,b))
 iner=rk(ten(wedge(p,q),c) for (p,q),c in zip(P,cs))
 if out-iner>8:return 'eight active normal slots',k,out,iner
 return 'remains',k,out,iner

def main():
 h=Counter();S=set();C=Counter()
 for c,pts,data in candidates():
  K=check(data);h[K]+=1
  if K[0]=='remains':S.add((c,pts));C[K[1]]+=1
 print('coefficient-space filter, actual assignments:',sorted(h.items()))
 print('remaining assignments by evaluation rank',sorted(C.items()),'support/type',len(S),'support counts',len({c for c,p in S}))
 assert sum(h.values())==587190
if __name__=='__main__':main()
