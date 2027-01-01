# Exact residual-gluing check for spanning five-point supports on two lines.
# Direct finite P^2 point relations, not using the conic machinery.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product,combinations
from collections import Counter
from random import Random
from points import Field
from finite_caps import g
from cap5 import qrows
# import null only, conic_moments guarded below
from conic_moments import null,polyprod,ev,interp,mul,trim
p=7;F=Field(p);rng=Random(81);Ps=F.pts();cnt=Counter();samples=0
# C1,C2 intersect at R; choose finite affine representatives P=R+t B_i in
# a chart not through R or selected points, using a generic normalization.
# Test in a random affine triangle, skip any point with accidental zero t.
for attempt in range(5000):
 R=tuple(rng.randrange(p) for _ in range(3));B1=tuple(rng.randrange(p) for _ in range(3));B2=tuple(rng.randrange(p) for _ in range(3));basis=[R,B1,B2]
 if F.rank(basis)!=3:continue
 ts=[rng.sample(range(1,p),3),rng.sample(range(1,p),2)];bs=[B1,B2];T=[tuple((a+t*b)%p for a,b in zip(R,B)) for tt,B in zip(ts,bs) for t in tt]
 # projected point fibers in actual affine lifts (not normalized to first coordinate).
 fibers=[];dirs=[]
 for i,P in enumerate(T):
  x,y,z=P
  if x==0 and (y+z)%p==0:hs=[(0,0,1)]
  else:
   hs=[(a,b,g(F,P,(a,b))) for a,b in [(1,t) for t in range(p)]+[(0,1)] if g(F,P,(a,b)) is not None];B=[]
   for h in hs:
    if F.rank(B+[h])>len(B):B.append(h)
   hs=B
  for a,b,c in hs:fibers.append([x*y%p for x in P for y in (a,b)]+[c]);dirs.append((i,a,b,c))
 ker=null(list(map(list,zip(*fibers))),len(fibers),p)
 if not ker:continue
 samples+=1;es=[]
 def resid(P,H):
  x,y,z=P;a,b,G=H
  return (((y*y-y*z+z*z)*a-x*G)%p,(-x*x*a-y*z*b-(y+z)*G)%p)
 for r in ker:
  h=[[0,0,0] for _ in range(5)]
  for c,(i,*vec) in zip(r,dirs):h[i]=[(a+c*b)%p for a,b in zip(h[i],vec)]
  idx=0;err=[]
  for tt,B in zip(ts,bs):
   hh=h[idx:idx+len(tt)];idx+=len(tt);v=[-sum(a[j] for a in hh)%p for j in range(3)]
   assert all(sum(t*a[j] for t,a in zip(tt,hh))%p==0 for j in [0,1]);e=resid(R,v);err.append(e)
   # every finite nonpole t has residual e/t, directly by rational evaluation
   for t in range(1,p):
    if t in tt:continue
    vals=[(sum(a[j]*pow(t-s,-1,p) for s,a in zip(tt,hh))+v[j]*pow(t,-1,p))%p for j in range(3)]
    P=tuple((a+t*b)%p for a,b in zip(R,B));assert resid(P,vals)==tuple(x*pow(t,-1,p)%p for x in e)
  assert tuple((a+b)%p for a,b in zip(*err))==(0,0);es.append(err[0])
 cnt[(len(ker),F.rank(es))]+=1
 if samples>=300:break
assert samples>=50
print('two-line residual exact samples',samples,'(relation rank,error rank)',sorted(cnt.items()))
