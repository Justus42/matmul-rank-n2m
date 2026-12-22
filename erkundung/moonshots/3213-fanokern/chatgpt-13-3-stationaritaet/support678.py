from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support777 import *
from support777_more import PATS
from functools import lru_cache

def pairs_at(v,pts):
 # memberships a,b comprise two relations in colour0, c one in colour1
 return tuple((p,q) for p,q in product(range(1,8),repeat=2) if p!=q and
              (not v&1 or p==pts[0]) and (not v&2 or p==pts[1]) and (not v&4 or q==pts[2]))
@lru_cache(None)
def options(v,count,pts):
 L=pairs_at(v,pts)
 return tuple(z for i in range(1,min(count,len(L))+1) for z in combinations(L,i))
# four actual relation indicator functions on membership pattern v
def mem(v):return (v&3)|(((((v&1)>0)^((v&2)>0)))<<2)|((v&4)<<1)
def good(pats):
 for s in range(1,16):
  groups={}
  for v,L in pats:
   if mem(v)&s:
    for lr in L:groups.setdefault((lr,mem(v)&s),set()).add(v)
  contained=[]
  for c in range(4):
   if any(mem(v)>>c&1 and not mem(v)&s for v,L in pats):continue
   if all(len({(mem(v)>>c)&1 for v in group})==1 for group in groups.values()):contained.append(c)
  t=rk([1,2,3][c] for c in contained if c<3)+(3 in contained)
  if len(groups)<t+1:return False
 return True
ST=Counter()
def solve(count,pts):
 vv=[v for v in range(1,8) if count[v]]
 if pts[0]!=pts[1] and any(count[v] for v in vv if v&3==3):return False
 LL={v:pairs_at(v,pts) for v in vv}
 if any(not v for v in LL.values()):return False
 # For slots with an undetermined left pair, retain individually using
 # artificial distinct tags; determined left pairs may be aggregated.
 P0=[]
 for v in vv:
  if len(LL[v])==1:P0.append((v,LL[v]))
  else:P0.append((v,tuple(('free',v,i) for i in range(count[v]))))
 if not good(tuple(P0)):
  ST['coarse rejection']+=1
  return False
 oo=[options(v,count[v],pts) for v in vv]
 n=1
 for z in oo:n*=len(z)
 if n>1000:
  ST['retained without actual-left test']+=1;return True
 ST['actual-left test']+=1
 for choices in product(*oo):
  if good(tuple(zip(vv,choices))):return True
 return False
def main():
 h=Counter();hh=Counter();base=Counter()
 # GL3 orbit list: p_a,p_b,q; no collinear distinction omitted
 for c in comps(8,8):
  idx,ks=masks(c)
  a,b,d=ks
  if rk((a,b))!=2 or min(x.bit_count() for x in (a,b,a^b,d))<2:continue
  if rk(ks)!=3:base['dependent']+=1;continue
  base['independent']+=1
  ok=tuple(i for i,pts in enumerate(PATS) if solve(c,pts))
  h[len(ok)]+=1
  for i in ok:hh[i]+=1
 print('input support count vectors',sorted(base.items()))
 print('surviving support/point-type pairs',sorted(hh.items()))
 print('counts by number of point types',sorted(h.items()))
 print('remaining support-count vectors',sum(v for k,v in h.items() if k))
 print('test counts',sorted(ST.items()))
if __name__=='__main__':main()

