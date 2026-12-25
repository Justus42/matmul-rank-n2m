import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from masks import *
from itertools import combinations
def span(vv):
 s={0}
 for v in vv:s|={x^v for x in s}
 return frozenset(s)
def parity(x):return x.bit_count()&1
def path(a,b):
 p,q=a&7,a>>3;x,y=b&1,b>>1
 return (p*x)^((q*y)<<3)^(((p^q)*(x^y))<<6)
def one():
 yz=[p*(b&1)|((p*(b>>1))<<3) for p in range(1,8) for b in range(1,4)]
 spaces=set()
 for yy in combinations(yz,6):
  if rank(yy)!=6:continue
  aa=[next(a for a in range(1,64) if sum(parity(a&v)<<i for i,v in enumerate(yy))==1<<k) for k in range(6)]
  V=span(path(a,2 if not(v>>3) else 1 if not(v&7) else 3) for a,v in zip(aa,yy))
  assert len(V)==8
  spaces.add(V)
 assert len(spaces)==339
 n=0
 for V in spaces:
  for p in range(1,8):
   for x,y,z in product(range(2),repeat=3):
    a=p*x;b=(p*y)<<3;c=(p*z)<<6
    v={a^b,a^c,b^c}
    if 0 not in v:
     n+=1;assert not v<=V
 print('width one',len(spaces),n,'packet checks')
def pure_kernel():
 # all pure K-valued point relations under f1; no duplicate nonzero k
 n=0
 for ps in product(range(8),repeat=3):
  v=[tensor(p,k) for k,p in enumerate(ps,1) if p]
  # distinct points in a single relation (one grouped right per point)
  if len(set(p for p in ps if p))!=len(v):continue
  if v:assert xor(v)!=0
  n+=1
 print('no K-valued pure point relation',n)
 # generalized Griesmer price
 for H in range(3):
  allowed=[k for k in range(15) if sum((9+(1<<j)-1)//(1<<j) for j in range(max(0,k-10-H)))<=k]
  print('high directions',H,'max kappa',max(allowed))
 assert max(k for k in range(15) if sum((9+(1<<j)-1)//(1<<j) for j in range(max(0,k-10)))<=k)==11

def controls():
 # Duplicate k at three distinct points creates pure relation, showing f1 needed.
 assert xor(tensor(p,1) for p in (1,2,3))==0
 print('NEG duplicate pure K right at three points: zero sum')
 # Wrong 3h<=14 inequality if dimension budget is 15, with two F-proportional coefficient values.
 # The abstract example is A⊗M_f full, M_f spans dimension5 but F-dim4.
 # Use vectors in 4 copies of F₂[z], with fifth z*e0.
 U=[tensor(p,v,5) for p in (1,2,4) for v in (1,2,4,8,16)]
 assert rank(U)==15
 print('NEG dimension 15 permits 5 binary coefficient directions')
if __name__=='__main__':one();pure_kernel();controls()
