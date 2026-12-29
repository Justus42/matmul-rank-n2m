"""Finite statements used by the report.  All point and normal coordinates are nonzero F2^3."""
from itertools import product
from collections import Counter
import closure as c
import pureglue as pure

def universal(core=None,plane=False):
 H=Counter();C=Counter();witness=[]
 mask=sum(1<<i for i,(p,q,t) in enumerate(c.KEYS) if p<4 and q<4) if plane else c.ALL
 bound=4 if plane else 6
 for P,Q in [(1,1),(1,2)]:
  hi=[c.dot(n,P)+c.dot(n,Q) for n in c.P]
  for d in product(*(range(h+1) for h in hi)):
   if sum(d)<=bound:continue
   for c1,c2 in product(range(3),repeat=2):
    H[P==Q,sum(d),'all']+=1
    r=c.solve(d,P,Q,c1,c2,C,initial=mask,maxcore=core)
    if r:
     H[P==Q,sum(d),'pass']+=1
     if len(witness)<2:witness.append((d,P,Q,c1,c2,r[0],r[1][:2]))
 for eq in (True,False):print('equal',eq,[(s,H[eq,s,'all'],H[eq,s,'pass'])for s in range(bound+1,9)])
 print('core',core,'plane',plane,'stats',dict(sorted(C.items())))
 print('witness',witness)

def pure_test():
 H=Counter();C=Counter()
 for P,Q in [(1,1),(1,2)]:
  for Z in pure.P:
   lo=[int(not pure.dot(n,Z)) for n in pure.P];hi=[pure.dot(n,P)+pure.dot(n,Q) for n in pure.P]
   for d in product(*(range(l,h+1) for l,h in zip(lo,hi))):
    if sum(d) not in (5,6):continue
    for c1,c2,slotc in product(range(3),repeat=3):
     H[sum(d),'all']+=1
     if pure.solve(d,Z,P,Q,c1,c2,stats=C,slotc=slotc)[0]:H[sum(d),'pass']+=1
 print('pure zero',[(s,H[s,'all'],H[s,'pass'])for s in (5,6)],dict(sorted(C.items())))

if __name__=="__main__":
 import sys
 mode=sys.argv[1]
 if mode=='universal':universal()
 elif mode=='core2':universal(core=2)
 elif mode=='plane':universal(plane=True)
 elif mode=='pure':pure_test()
 else:raise SystemExit(2)
