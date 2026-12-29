"""Small direct checks: no dependency on the C++ eliminator."""
from itertools import product
from functools import reduce
from operator import xor
def span(vs):
 R={0}
 for v in vs:R|={x^v for x in R}
 return R
def rk(vs):
 # independent implementation: pivot list reducing by numeric minimum.
 B=[]
 for x in vs:
  for b in B:x=min(x,x^b)
  if x:B.append(x);B.sort(reverse=True)
 return len(B)
def ten(p,x,d):
 return sum(x<<(d*i) for i in range(3) if p>>i&1)
def dot(a,b):return (a&b).bit_count()%2
def chk(T,MS,r):
 m=len(T);lc=[];sy=[];need=sum(1<<(63+p-1) for p in range(1,8) if not (MS>>p&1))
 for c in range(3):
  C=[]
  for p in range(1,8):
   cols=[((v^((p&~((1<<r)-1)) if s else 0)) if c==0 else v) if p==(a if c==0 else b if c==1 else a^b) else 0 for a,b,v,s in T]
   C += [sum(1<<i for i,v in enumerate(cols) if v>>j&1) for j in range(3)]
  lc.append(C)
 for p,q,v,s in T:
  v0=v^(p&~((1<<r)-1) if s else 0)
  sy.append((v0<<(3*(p-1)))^(v<<(21+3*(q-1)))^(v<<(42+3*((p^q)-1)))^(s<<(63+p-1)))
 assert need in span(sy)
 K=[w for w in lc[0]]+[w<<m for w in lc[1]]+[w^(w<<m) for w in lc[2]]
 for f in range(1,8):
  if any(dot(f,p) for p in range(1,8) if MS>>p&1):continue
  K.append(sum(1<<i for i,(p,q,v,s) in enumerate(T) if s and dot(f,p)))
 B=[ten(p,1<<i,2*m) for i,(p,q,v,s) in enumerate(T)]
 B += [ten(q,1<<(m+i),2*m) for i,(p,q,v,s) in enumerate(T)]
 B += [ten(p^q,(1<<i)|(1<<(m+i)),2*m) for i,(p,q,v,s) in enumerate(T)]
 A=[ten(1<<j,k,2*m) for k in K for j in range(3)]
 cross=[ten(q,1<<i,2*m) for i,(p,q,v,s) in enumerate(T)]
 k4=rk(A+B+cross)-rk(A+B)
 d=[]
 for n in range(1,8):
  mask=sum((1<<i)|(1<<(m+i)) for i,(p,q,v,s) in enumerate(T) if not dot(n,p) and not dot(n,q))
  d.append(mask.bit_count()-rk(k&mask for k in K))
 cost=sum(rk(C) for C in lc);t=rk(p for p in range(1,8) if MS>>p&1)
 loss=3*cost+7*(r-t)-(2*m-sum(d))
 return m,cost,k4,tuple(d),loss
for d in (0,8):
 w=[p^d for p in range(1,8)]
 print('affine',d,'right rank',len(span(w)).bit_length()-1,'tensor rank',len(span(ten(p,x,4) for p,x in enumerate(w,1))).bit_length()-1)
T1=[(6,5,4,1),(7,5,4,1),(5,6,4,1),(4,6,4,1),(4,7,4,1),(5,7,4,1)]
T2=[(6,3,6,1),(5,3,4,1),(3,6,2,1),(2,6,2,1),(4,2,4,1),(7,3,2,0),(7,2,2,0),(6,2,6,1),(7,2,4,1),(7,3,4,1)]
a=chk(T1,14,2);b=chk(T2,2,1)
print('r2 six relaxed',a);print('r1 false K4',b)
assert a[2]==6 and a[-1]>=5 and b[2]<10
# Incidence inverse: exhaustive small count tuples, plus a perturbed count.
for slots in product(range(3),repeat=7):
 c=[sum(x for p,x in enumerate(slots,1) if dot(n,p)) for n in range(1,8)]
 back=[sum(c[n-1] for n in range(1,8) if dot(n,p))//2 -sum(slots) for p in range(1,8)]
 assert back==list(slots)
print('incidence inverse',3**7,'integer tuples')
