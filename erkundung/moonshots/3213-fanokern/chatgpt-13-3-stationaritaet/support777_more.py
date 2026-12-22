from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from support777 import *
PATS=[(1,1,1),(1,1,2),(1,2,1),(2,1,1),(1,2,3),(1,2,4)]
def pairs_at(v,pts):
 return [(p,q) for p,q in product(range(1,8),repeat=2) if p!=q and all(not(v>>c&1) or (p,q,p^q)[c]==pts[c] for c in range(3))]
def partitions(items):
 if not items:yield ();return
 a=items[0]
 for pp in partitions(items[1:]):
  yield (a,)+pp
  for i,b in enumerate(pp):yield pp[:i]+(a|b,)+pp[i+1:]
def test2(count,pts):
 idx,ks=masks(count)
 fixed={}
 for p in range(1,8):
  if count[p]:
   L=pairs_at(p,pts)
   if not L:return False
   if len(L)==1:fixed[p]=L[0]
 for s in range(1,8):
  cover=0
  for i in range(3):
   if s>>i&1:cover|=ks[i]
  d={};free=[]
  for p in range(1,8):
   w=sum(1<<i for i,v in enumerate(idx) if p==v and cover>>i&1)
   if not w:continue
   if p in fixed:d.setdefault(fixed[p],[]).append(w)
   else:free += [1<<i for i in range(8) if w>>i&1]
  for pp in product(*(list(partitions(g)) for g in d.values())):
   g=free+[x for p in pp for x in p]
   t=sum(rk(g+[r])==len(g) for r in ks)
   if len(g)<t+1:return False
 return True
def main():
 h=Counter();hh=Counter()
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or rk(ks)!=3:continue
  if test(c):continue
  ok=tuple(i for i,pts in enumerate(PATS) if test2(c,pts))
  h[len(ok)]+=1
  for i in ok:hh[i]+=1
 print('independent initial 3105, admissible point-type counts', sorted(h.items()))
 print('surviving support/point-type pairs',sorted(hh.items()))
 print('support-count vectors remaining',sum(v for k,v in h.items() if k))
if __name__=='__main__':main()

