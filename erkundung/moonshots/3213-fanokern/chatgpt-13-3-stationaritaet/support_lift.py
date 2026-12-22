# Explicit import for PYTHONSAFEPATH.
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support777_exact import *

def main():
 h=Counter();hh=Counter()
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or rk(ks)!=3 or test(c):continue
  ok=tuple(i for i,pts in enumerate(PATS) if test2(c,pts) and solve(c,pts))
  if not ok:continue
  reason='uncovered' if c[0] else ('fixed repeated key' if any(c[v]>=2 for v in range(1,8) if v.bit_count()>=2) else 'remains')
  h[reason]+=1;hh[reason]+=len(ok)
 print('support-count vectors:',sorted(h.items()))
 print('support/point-type pairs:',sorted(hh.items()))
 assert sum(h.values())==1229 and sum(hh.values())==2168
if __name__=='__main__':main()
