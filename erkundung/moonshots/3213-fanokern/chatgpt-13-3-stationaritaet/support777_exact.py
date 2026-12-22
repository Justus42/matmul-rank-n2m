from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support777_more import *
from functools import lru_cache

@lru_cache(None)
def options(v,count,pts):
 L=pairs_at(v,pts)
 return tuple(z for i in range(1,min(count,len(L))+1) for z in combinations(L,i))
def good(pats):
 for s in range(1,8):
  groups={}
  cover=0
  for v,L in pats:
   if v&s:
    cover|=1<<v
    for lr in L:groups.setdefault((lr,v&s),set()).add(v)
  t=0
  for c in range(3):
   if any(v>>c&1 and not v&s for v,L in pats):continue
   if all(len({(v>>c)&1 for v in group})==1 for group in groups.values()):t+=1
  if len(groups)<t+1:return False
 return True
def solve(count,pts):
 vv=[v for v in range(1,8) if count[v]]
 for choices in product(*(options(v,count[v],pts) for v in vv)):
  if good(tuple(zip(vv,choices))):return True
 return False
def main():
 h=Counter();hh=Counter()
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or rk(ks)!=3:continue
  if test(c):continue
  ok=tuple(i for i,pts in enumerate(PATS) if test2(c,pts) and solve(c,pts))
  h[len(ok)]+=1
  for i in ok:hh[i]+=1
 print('full actual-left support test: counts by number of point types', sorted(h.items()))
 print('surviving support/point-type pairs',sorted(hh.items()))
 print('remaining support-count vectors',sum(v for k,v in h.items() if k))
if __name__=='__main__':main()

