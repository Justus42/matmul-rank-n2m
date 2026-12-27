"""Binary core models of nonliftable cubic marks (nonbinary tangent not included)."""
from itertools import product
from collections import Counter
import json
from pathlib import Path
def basis(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 for k in sorted(d):
  for j in sorted(d):
   if j>k and d[j]>>k&1:d[j]^=d[k]
 return tuple(d[k] for k in sorted(d))
def rank(xs):return len(basis(xs))
def ker(rows,n):
 d={x.bit_length()-1:x for x in basis(rows)}
 return [ (1<<j)^sum(((1<<j&x).bit_count()%2)<<k for k,x in d.items()) for j in range(n) if j not in d]
def span(bs):
 out=[0]
 for b in bs:out += [x^b for x in out]
 return out
def dot(x,y):return (x&y).bit_count()%2
def tp(p,y,n):return sum(y<<(n*i) for i in range(3) if p>>i&1)
def ev(m,p):return int(all(not e or p>>i&1 for i,e in enumerate(m)))
M=[(a,b,3-a-b) for a in range(4) for b in range(4-a)]
def grad(g,p):
 out=0
 for k in range(3):
  b=0
  for j,m in enumerate(M):
   if (g>>j&1) and m[k]%2:
    v=list(m);v[k]-=1;b^=ev(v,p)
  out|=b<<k
 return out
mi=[]
for i,j in [(1,2),(0,2),(0,1)]:
 a=[0]*3;b=[0]*3;a[i]=2;a[j]=1;b[i]=1;b[j]=2
 mi.append((1<<M.index(tuple(a)))^(1<<M.index(tuple(b))))
def df(f,p):return grad(mi[0],p)*(f&1)^grad(mi[1],p)*(f>>1&1)^grad(mi[2],p)*(f>>2&1)
def transform(p,g):return tp(p,1,1) if False else __import__('functools').reduce(int.__xor__,(x for i,x in enumerate(g) if p>>i&1),0)
GL=[g for g in product(range(1,8),repeat=3) if rank(g)==3]
def transform_fibers(L,g):
 # λ -> g^-T λ, characterized by new pairing with g e_i
 linv={x:next(y for y in range(8) if all(dot(y,g[i])==(x>>i&1) for i in range(3))) for x in range(8)}
 out=[0]*7
 for p in range(1,8):
  out[transform(p,g)-1]=sum(1<<linv[x] for x in range(8) if L[p-1]>>x&1)
 return tuple(out)
def core_trans(L):
 X=ker([1|1<<4|1<<8],9); assert len(X)==8
 coord={x:i for i,x in enumerate(span(X))}
 # span enumerates in coordinate order
 rows=[]
 for p in range(1,8):
  for x in range(8):
   if L[p-1]>>x&1:
    y=coord[tp(p,x,3)]
    for n in ker([p],3):rows.append(tp(n,y,8))
 V=ker(rows,24)
 if len(V)!=5:return None
 return V
raw={}
for row in map(json.loads,Path('h7-nonliftable.jsonl').read_text().splitlines()):
 p=row['support'][0];t=row['base_gradient_ranks'][0];g=row['cubic_space'][0];D=row['nonsingular_nonbase']
 # Extra deficiency at p: binary rank-one options if t=1, full if t=2, none else.
 opts=[[]] if t==0 else [[1,2,4]] if t==2 else [[f] for f in range(1,8) if f!=p]
 for fs in opts:
  L=[]
  for q in range(1,8):
   eq=[q]
   if q==p:eq+=fs
   if q in D:
    z=grad(g,q);f=next(a for a in range(8) if df(a,q)==z)
    eq.append(f)
   L.append(sum(1<<x for x in span(ker(eq,3))))
  assert sum((x.bit_count().bit_length()-1) for x in L)==11
  # Use only GL3 simultaneous basis change preserving trace.
  L=tuple(L);k=min(transform_fibers(L,a) for a in GL)
  raw.setdefault(k,set()).add(len(row['base']))
print('binary core orbits',len(raw))
with open('core-models.txt','w') as f:
 for L,b in sorted(raw.items()):
  V=core_trans(L);
  if V is None:print("core inconsistent syzygy count",L,sorted(b));continue
  print('core',L,sorted(b),V)
  f.write(' '.join(map(str,[*L,*V]))+'\n')
