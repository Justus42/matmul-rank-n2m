from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import rank_support as R
import plane_support as P
from count_remaining import candidates
from collections import Counter

def main():
 h=Counter();hh=Counter();S={False:set(),True:set()};A={False:0,True:0};S13={False:set(),True:set()};A13={False:0,True:0};PB=Counter();AP={False:0,True:0};SP={False:set(),True:set()}
 for c,pts,data in candidates():
  val=R.check(data);h[val]+=1
  if val[0]!='remains':continue
  q,n=P.check(data);hh[(q,n,val[1])]+=1
  if q!='remains':continue
  for eq in (False,True):
   if eq or n>=2:
    S[eq].add((c,pts));A[eq]+=1
    if val[1]==13:S13[eq].add((c,pts));A13[eq]+=1
  # Exact pure point/line price from the left cut. P.check already handles
  # the moving-axis constraint; recompute its exterior point set here.
  pi=Counter(p for _,(x,y) in data for p in (x,y,x^y));pi.subtract(pts)
  assert sum(pi.values())==21
  if any(pi[p]>5 for p in range(1,8)):PB['point base']+=1;continue
  pl={g:sum(pi[p] for p in range(1,8) if (p&g).bit_count()%2==0) for g in range(1,8)}
  if max(pl.values())>12:PB['line base']+=1;continue
  mems=tuple(v for v,lr in data);D=P.dual(mems)
  nn=[P.N[lr] for v,lr in data];groups={g:sum(1<<i for i,h in enumerate(nn) if h==g) for g in set(nn)}
  points=set(range(1,8))
  for g,mask in groups.items():
   if any(s&mask==s for s in D):points={p for p in points if (p&g).bit_count()%2==1}
  a=[p for p in points if pi[p]<=1 and all(pl[g]+4<=12 for g in range(1,8) if (p&g).bit_count()%2==0)]
  b=[(p,q) for p in points for q in points if p<q and pi[p]<=3 and pi[q]<=3 and all(pl[g]+2*int((p&g).bit_count()%2==0)+2*int((q&g).bit_count()%2==0)<=12 for g in range(1,8))]
  PB[(len(a),len(b))]+=1
  for eq,ok in [(True,bool(a)),(False,bool(b))]:
   if ok:AP[eq]+=1;SP[eq].add((c,pts))
 print('coefficient-space filter:',sorted(h.items()))
 print('subsequent common-plane filter:',sorted(hh.items()))
 for eq in (False,True):
  print('same points',eq,'assignments',A[eq],'support/type',len(S[eq]),'support counts',len({c for c,p in S[eq]}),'of these eval rank13',A13[eq],len(S13[eq]))
 print('point/line budget counts',sorted(PB.items(),key=lambda x:str(x[0])))
 for eq in (False,True):print('after point/line budgets, same points',eq,'assignments',AP[eq],'support/type',len(SP[eq]),'support counts',len({c for c,p in SP[eq]}))
 assert sum(h.values())==587190
if __name__=='__main__':main()
