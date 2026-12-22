from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support_lift2 import *
from collections import Counter

def candidates():
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or rk(ks)!=3 or test(c):continue
  if c[0] or any(c[v]>=2 for v in range(1,8) if v.bit_count()>=2):continue
  for i,pts in enumerate(PATS):
   if not test2(c,pts) or not solve2(c,pts):continue
   vv=[v for v in range(1,8) if c[v]]
   lists=[tuple(combinations(pairs_at(v,pts),c[v])) for v in vv]
   for choices in product(*lists):
    inv={}
    for v,L in zip(vv,choices):
     for lr in L:inv.setdefault(lr,[]).append(v)
    if any(rk(M)<len(M) for M in inv.values()):continue
    if good(tuple(zip(vv,choices))):yield c,pts,tuple((v,lr) for v,L in zip(vv,choices) for lr in L)

def main():
 h=Counter();seen=set()
 for c,pts,data in candidates():
  h[pts]+=1;seen.add((c,pts))
 print('actual-left configurations',sum(h.values()),sorted(h.items()),'support/type',len(seen))
if __name__=='__main__':main()
