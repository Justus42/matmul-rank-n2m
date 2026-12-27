from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from endom import *
from collections import Counter
def dot(x,y):return (x&y).bit_count()%2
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
def transform(p,g):
 z=0
 for i in bits(p):z^=g[i]
 return z
GL=[g for g in product(range(1,8),repeat=3) if rk(g)==3]
def transform_fibers(L,g):
 linv={x:next(y for y in range(8) if all(dot(y,g[i])==(x>>i&1) for i in range(3))) for x in range(8)}
 out=[0]*7
 for p in range(1,8):out[transform(p,g)-1]=sum(1<<linv[x] for x in range(8) if L[p-1]>>x&1)
 return tuple(out)
def models():
 R=Counter()
 for row in map(json.loads,(Path(__file__).parent/'data'/'h7-nonliftable.jsonl').read_text().splitlines()):
  if row['base_gradient_ranks']!=[1]:continue
  p=row['support'][0];g=row['cubic_space'][0];D=row['nonsingular_nonbase']
  L=[]
  for q in range(1,8):
   eq=[q]
   if q in D:
    z=grad(g,q);f=next(a for a in range(8) if df(a,q)==z);eq.append(f)
   L.append(sum(1<<x for x in span(kernel(eq,3))))
  key=min((transform_fibers(L,a),transform(p,a)) for a in GL)
  R[key]+=1
 return R
def apply(M,v,n):return sum(dot((M>>(n*i))&((1<<n)-1),v)<<i for i in range(n))

def pmul(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1;b>>=1
 return z
def det(M,n):
 # Leibniz DP over GF2[s], no division or specialization.
 D={0:1}
 for i in range(n):
  E={}
  for mask,f in D.items():
   for j in range(n):
    if mask>>j&1 or M[i][j]==0:continue
    k=mask|(1<<j);E[k]=E.get(k,0)^pmul(f,M[i][j])
  D=E
 return D.get((1<<n)-1,0)
def polynomial_image(M,v):
 r=[]
 for row in M:
  s=0
  for i in range(8):
   if v[i]:s^=pmul(row[i],v[i])
  r.append(s)
 return r
def certificate(J,S):
 # multiply the rational iso to infinity by s:
 # (s+1) J0 + J2 + s² J4 + J7 + s J8 + s J12
 assert len(J)==13
 coeff=[3,0,1,0,4,0,0,1,2,0,0,0,2]
 M=[[0]*8 for _ in range(8)]
 for A,c in zip(J,coeff):
  for i in range(8):
   for j in range(8):
    if A>>(8*i+j)&1:M[i][j]^=c
 u,v=S
 vec=[(u>>i&1)^((v>>i&1)<<1) for i in range(8)]
 out=polynomial_image(M,vec)
 s0=out[(v&-v).bit_length()-1]
 assert s0 and all(out[i]==(s0 if v>>i&1 else 0) for i in range(8))
 determinant=det(M,8)
 assert determinant
 print('tangent map coeff',coeff,'det poly',determinant,'image scalar',s0)
 # negative control: change constant coefficient of J0 -> zero; no longer maps tangent correctly or singular
 M2=[[M[i][j]^((J[0]>>(8*i+j))&1) for j in range(8)] for i in range(8)]
 z=polynomial_image(M2,vec);s1=z[(v&-v).bit_length()-1]
 assert not det(M2,8) or not s1 or any(z[i]!=(s1 if v>>i&1 else 0) for i in range(8))
 print('tangent corrupted map rejected')
 return determinant
if __name__=='__main__':
 R=models();assert len(R)==1 and sum(R.values())==84
 for (m,p),count in sorted(R.items()):
  X,F,L=make_core(m);S=F[p-1];assert len(S)==2
  J=endom([A if i!=p-1 else [] for i,A in enumerate(F)],8)
  print('middle',m,p,count,'End6 dim',len(J),'S',S)
  # check coefficient matrices preserve each of the six fixed subspaces
  for A in J:
   for q,Lq in enumerate(F,1):
    if q!=p:assert all(not red(apply(A,v,8),basis(Lq)) for v in Lq)
  certificate(J,S)
  v=S[1]
  x=0
  for i in bits(v):x^=X[i]
  yy=next(y for y in range(8) if tp(p,y,3)==x)
  L=list(m);L[p-1]=1|(1<<yy)
  C=min(transform_fibers(L,g) for g in GL)
  print('target binary core',C)
  assert C==(5,3,153,15,129,195,105)
