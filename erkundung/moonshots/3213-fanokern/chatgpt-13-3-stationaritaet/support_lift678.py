from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import support678 as old
from support777 import comps,masks,rk
from support777_more import PATS
from itertools import product,combinations
from collections import Counter

def solve2(c,pts):
 vv=[v for v in range(1,8) if c[v]]
 lists=[tuple(combinations(old.pairs_at(v,pts),c[v])) for v in vv]
 for choices in product(*lists):
  inv={}
  for v,L in zip(vv,choices):
   for lr in L:inv.setdefault(lr,[]).append(v)
  if any(rk(M)<len(M) for M in inv.values()):continue
  if old.good(tuple(zip(vv,choices))):return True
 return False

def main():
 before=Counter();count=Counter();after=Counter();left=[]
 for c in comps(8,8):
  idx,ks=masks(c);a,b,d=ks
  if rk(ks)!=3 or min(x.bit_count() for x in (a,b,a^b,d))<2:continue
  ok=tuple(i for i,pts in enumerate(PATS) if old.solve(c,pts))
  if not ok:continue
  before['vectors']+=1;before['types']+=len(ok)
  reason='uncovered' if c[0] else ('fixed repeated key' if any(c[v]>=2 and v&4 and v&3 for v in range(1,8)) else '')
  if reason:count[reason,'vectors']+=1;count[reason,'types']+=len(ok);continue
  new=tuple(i for i in ok if solve2(c,PATS[i]))
  if not new:count['no assignment','vectors']+=1
  count['no assignment','types']+=len(ok)-len(new)
  if new:after['vectors']+=1;after['types']+=len(new);left.append((c,new))
 print('r678 (old conservative) before',dict(before))
 print('removed',sorted(count.items()))
 print('remaining',dict(after))
 print('old test stats',dict(old.ST))
 assert before['vectors']==1403
if __name__=='__main__':main()
