# Direct finite-field test of the common corner kernel locus. All scalars
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
# included in vectors; sample independent frames with fixed seed. The proof
# in the report is characteristic-uniform and does not rely on samples.
from random import Random
from itertools import product
from collections import Counter
from points import Field

def kernel_grid(F,V):
 # index pairs: i0 corners j1,j2; i1 j0,j2; i2 j0,j1
 a,b,c,d,e,f=V
 def subsc(x,U,y,V):return tuple(F.sub(F.mul(x,u),F.mul(y,v)) for u,v in zip(U,V))
 out=[]
 for y,z in product(range(1,F.q),repeat=2):
  u=subsc(y,a,1,c);v=subsc(z,b,1,e);w=subsc(z,d,y,f)
  if not any(F.cross(u,v)) and not any(F.cross(u,w)) and not any(F.cross(v,w)):out.append((y,z))
 return out

def check(F):
 rng=Random(71);conic=[(1,x,F.mul(x,x)) for x in range(F.q)]+[(0,0,1)]
 count=Counter();mx=0;examples={}
 for _ in range(2500):
  dirs=sum([rng.sample(conic,2) for _ in range(3)],[]);v=[tuple(F.mul(rng_s,x) for x in u) for rng_s,u in zip([rng.randrange(1,F.q) for _ in range(6)],dirs)]
  k=sum(dirs[i]!=dirs[j] for i,j in [(0,2),(1,4),(3,5)])
  R=kernel_grid(F,v);count[(k,len(R))]+=1;mx=max(mx,len(R));examples.setdefault(len(R),(v,R))
  assert len(R)<=({0:3,1:1,2:2,3:3}[k])
 # construct equality 3: all mismatch, alternating two square directions,
 # scaling 1 gives cube roots of unity in the ratios.
 U=(1,0,0);V=(0,0,1);a=[U,V,V,U,U,V];R=kernel_grid(F,a);assert len(R)==3
 print('F',F.q,'samples',sum(count.values()),'maximum',mx,'cycle sharp',R)
 # Counterprobe: arbitrary nonconic vectors, still two independent per side.
 # Fix known planar vectors and search until the <=3 conclusion fails.
 if F.q==7:
  PL=[(1,x,0) for x in range(F.q)]+[(0,1,0)]
  for _ in range(1000):
   dirs=sum([rng.sample(PL,2) for _ in range(3)],[]);vs=[tuple(F.mul(s,x) for x in u) for s,u in zip([rng.randrange(1,F.q) for _ in range(6)],dirs)];R=kernel_grid(F,vs)
   if len(R)>3:
    print('counterprobe nonconic',vs,'locus',R);break
  else:raise AssertionError('no nonconic counterprobe')
for F in [Field(2,True),Field(7),Field(13)]:check(F)
