"""Projected rank-three diagonal transport pencil, exact binary polynomial test."""
from itertools import product
from collections import Counter
import json
from pathlib import Path
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
 return z
def basis(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return d
def red(x,d):
 for k in sorted(d,reverse=True):
  if x>>k&1:x^=d[k]
 return x
def rank(xs):return len(basis(xs))
def rightprod(a,b):
 # rho coefficient pair; B coordinates reversed
 b=(b>>3)|((b&7)<<3)
 return sum(b<<(6*i) for i in range(6) if a>>i&1)
def targets():
 return [(1<<(6*i+j))^(1<<(6*(i+3)+3+j)) for i in range(3) for j in range(3)]
def cofactors(a,b,c):
 L=[((a>>i)&1)|(((a>>(3+i))&1)<<1) for i in range(3)]
 R=[((b>>i)&1)|(((b>>(3+i))&1)<<1) for i in range(3)]
 return all(mul(L[i],mul(c[j],R[j]))==mul(L[j],mul(c[i],R[i])) for i,j in [(0,1),(0,2),(1,2)])
# c_i are homogeneous degree <=4 in two variables, each product of binary
# line factors z0,z1,z0+z1; affine representation at z0=1 is bit polynomial.
# fixed normalization: gcd of all three homogeneous forms is 1, all nonzero.
def poly(a):
 q=1
 for _ in range(a[1]):q=mul(q,2)
 for _ in range(a[2]):q=mul(q,3)
 return q
def forms(d):
 return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
def gf4(x):
 out=0
 while x:
  k=x.bit_length()-1
  if k<2:return out^x
  x^=7<<(k-2)
 return out
def test(C):
 c=tuple(poly(x) for x in C)
 pairs=[(a,b) for a in range(1,64) for b in range(1,64) if cofactors(a,b,c)]
 z=targets();S=basis(rightprod(a,b) for a,b in pairs)
 full=all(not red(x,S) for x in z)
 if not full:return False,False,len(pairs),len(S)+9-rank(list(S.values())+z)
 # test kernel at F4: coefficients of W_D(omega) vanish.
 ker=[]
 for h in range(64):
  ok=True
  for a,b in pairs:
   L=[((a>>i)&1)^(((a>>(3+i))&1)*2) for i in range(3)]
   R=[gf4(mul((h>>(2*i))&3,((b>>i)&1)^(((b>>(3+i))&1)*2))) for i in range(3)]
   if any(gf4(mul(L[i],R[j]))!=gf4(mul(L[j],R[i])) for i,j in [(0,1),(0,2),(1,2)]):ok=False;break
  if ok:ker.append(h)
 return True,len(ker)==4,len(pairs),len(ker)
out=[];hist=Counter()
for d in range(5):
 for C in product(forms(d),repeat=3):
  if any(min(a[i] for a in C)>0 for i in range(3)):continue
  # all equal would make all D_i transport separately; computed anyway
  full,one,np,z=test(C)
  hist[(d,full,one)]+=1
  if full and one:out.append(dict(exponents=C,pairs=np))
print('diagonal3 hist',sorted(hist.items()))
print('diagonal3 survivors',len(out))
Path('diag3-rest.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in out))
