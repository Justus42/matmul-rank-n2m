from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support777_exact import *

def solve2(count,pts):
 vv=[v for v in range(1,8) if count[v]]
 # A repeated left key within one membership type supplies an isolating pair.
 # Thus choose exactly count[v] distinct keys in the type, and keep only keys
 # for which all membership vectors are linearly independent.
 lists=[tuple(combinations(pairs_at(v,pts),count[v])) for v in vv]
 for choices in product(*lists):
  inv={}
  for v,L in zip(vv,choices):
   for lr in L:inv.setdefault(lr,[]).append(v)
  if any(rk(M)<len(M) for M in inv.values()):continue
  if good(tuple(zip(vv,choices))):return True
 return False

def main():
 h=Counter();hh=Counter()
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or rk(ks)!=3 or test(c):continue
  if c[0] or any(c[v]>=2 for v in range(1,8) if v.bit_count()>=2):continue
  ok=tuple(i for i,pts in enumerate(PATS) if test2(c,pts) and solve(c,pts))
  if not ok:continue
  new=tuple(i for i in ok if solve2(c,PATS[i]))
  h[(len(ok),len(new))]+=1
  for i in new:hh[i]+=1
 print('remaining after no isolating coefficient functional:',sum(v for (o,n),v in h.items() if n),'of',sum(h.values()),'count vectors')
 print('remaining count/type pairs:',sum(hh.values()),'of',sum(o*v for (o,n),v in h.items()))
 print('point types:',sorted(hh.items()))
 print('distribution',sorted(h.items()))
if __name__=='__main__':main()
