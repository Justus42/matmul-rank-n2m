from check import *
from pathlib import Path
import json,itertools
from model import rank as brank
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def test(T,m,tag):
 assert brent(T,m);D=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  D.extend([ten(x,p,3),ten(y,q,3),ten(x^y,p^q,3)])
 D=basis(D)
 # module with m outer variables, 3 generators. Verify squares + compute exterior Hilbert dims up to degree4.
 mon=list(itertools.combinations_with_replacement(range(m),2));ix={z:i for i,z in enumerate(mon)}
 B=basis(sum(((d>>(i*3))&7)<<(3*ix[tuple(sorted((i,j)))])for i in range(m))for d in D for j in range(m))
 assert all(not red(1<<(3*ix[(i,i)]+j),B)for i in range(m)for j in range(3))
 h2=3*len(mon)-len(B)
 print(tag,'transpose m,generators,deg1,deg2',m,3,3*m-len(D),h2)
 # exterior up to degree3 (already squares vanish)
 mons=list(itertools.combinations(range(m),3));ix={z:i for i,z in enumerate(mons)}
 B3=basis(sum(((d>>(i*3))&7)<<(3*ix[tuple(sorted(z+(i,)))])for i in range(m)if i not in z)for d in D for z in itertools.combinations(range(m),2))
 print('transpose exterior degree3',3*len(mons)-len(B3))
test(T,16,'actual79')
TT,m=moving();test(TT,m,'nonminimal121')
i=next(i for i,(a,b,c) in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3))))
test(T+[T[i],T[i]],16,'duplicate81')
from framebase import gadget
test(gadget(T,16),16,'gadget86')
from transpose_lift9 import build,M
X=build(M,6);assert X is not None
test(X,6,'exotic46')
from colour_rigidity import alg_data
assert alg_data(X,6)[0]==0
