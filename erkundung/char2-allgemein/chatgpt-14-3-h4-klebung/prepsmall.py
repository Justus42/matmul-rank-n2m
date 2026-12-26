import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eta import *
D=list(map(json.loads,open('input/plane-rest.jsonl')))
G=list(map(json.loads,open('graphs.jsonl')))
ids={r[0] for r in map(json.loads,open('input/rest-keptgraphs.jsonl')) if r[0] in (793,794,809,810)}
rows={i:(nat,br,keys) for i,nat,br,keys in []}
t=iter(map(int,open('smallkeys.txt').read().split()))
for _ in range(len(ids)):
 assert next(t)==1
 i=next(t);nat=[next(t) for _ in range(6)]
 B=[(next(t),[[next(t) for _ in range(3)] for j in range(7)]) for _ in range(next(t))]
 K=[[next(t) for _ in range(8)] for _ in range(next(t))]
 rows[i]=(nat,B,K)
# match scalar representative by actual key list and eta bits, using fixed-map.
# eta per graph computed directly from H values, since Epreimage of extra slot.
def gamma(x):
 return sum(((x>>(5*j+1))&1)<<j for j in range(3))
def etabit(x):
 return sum((((x>>(5*j))&3).bit_count()%2)<<j for j in range(3))
for i,(nat,B,K) in rows.items():
 e=0
 for j,x in enumerate(nat):
  z=etabit(x);assert z in (0,4)
  e|=(z!=0)<<j
 kk=[]
 for j,(_,p,q,t0,t1,x,y,z) in enumerate(K):
  a=[v for v in (0,1) if etabit(x)^(p*v) in (0,4) and etabit(y)^(q*v) in (0,4)]
  assert len(a)==1
  e|=(etabit(x)^(p*a[0])!=0)<<(6+2*j)
  e|=(etabit(y)^(q*a[0])!=0)<<(7+2*j)
  kk+=[p,q,t0,t1,gamma(x),gamma(y)]
 print(i,e,*map(gamma,nat),*kk,len(B),*(z for c,R in B for z in [c,*(a for p,x,t in R for a in (p,gamma(x),etabit(x),t))]))
