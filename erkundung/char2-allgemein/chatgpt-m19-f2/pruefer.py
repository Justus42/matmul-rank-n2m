from itertools import product
from functools import reduce
from operator import xor
pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def add(vv): return reduce(xor,vv,0)
def dot(a,b): return (a&b).bit_count()%2
def basis(rows):
 p={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in p:x^=p[i]
   else:p[i]=x;break
 return p
def null(rows,n):
 p=basis(rows)
 res=[]
 for j in range(n):
  if j not in p:
   x=1<<j
   for i in sorted(p):
    if dot(x,p[i]):x^=1<<i
   res.append(x)
 return res
def cross_indices():return [(1,2),(2,0),(0,1)]
def q_on_pt(q,p):
 return sum(dot((q>>(6*i))&63,sum((dot(p,1<<a)*dot(p,1<<b))<<j for j,(a,b) in enumerate(pairs)))<<i for i in range(3))
def line(p):
 t=[a for a in range(1,8) if not dot(a,p)]
 return t[0],t[1]
def vec(q,n):
 a,b=line(n)
 A=q_on_pt(q,a); C=q_on_pt(q,b); B=q_on_pt(q,a^b)^A^C
 out=0
 for i,j in cross_indices():
  x=[(a>>i)&1,(b>>i)&1]; y=[(a>>j)&1,(b>>j)&1]
  L=[(s>>j)&1 for s in (A,B,C)]; R=[(s>>i)&1 for s in (A,B,C)]
  c=0
  for k,l in product(range(2),range(3)):
   c^=(x[k]*L[l]^y[k]*R[l])<<(k+l)
  out=(out<<4)|c
 return out
U=[]
for p in range(1,8):
 # Gauge: Q0 has zero coefficients on X0 times a linear form.
 rows=[1,2,4]
 for a in range(1,8):
  if a==p:continue
  rows += [sum(dot(b,q_on_pt(1<<j,a))<<j for j in range(18)) for b in line(a)]
 bp=null(rows,18)
 print('point',p,'dimension',len(bp))
 U.extend(bp)
n=len(U)
D=[]
for N in range(1,8):
 cols=[vec(q,N) for q in U]
 rows=[sum(((col>>j)&1)<<i for i,col in enumerate(cols)) for j in range(12)]
 k=null(rows,n)
 print('normal',N,'constraint rank',n-len(k))
 D.extend([sum(((N>>i)&1)*h<<(i*n) for i in range(3)) for h in k])
ann=null(D,3*n)
proj=[(w>>(i*n))&((1<<n)-1) for w in ann for i in range(3)]
print('normal span',3*n-len(ann),'of',3*n)
print('coordinate constraints, rank',len(basis(proj)))

def row(q,h,N):
 a,b=line(N)
 # Q restricted to the line is x times a linear form l; compute l(a).
 A=q_on_pt(q,a)
 ell=dot(A, a&-a)
 B=sum(dot((q>>(6*i))&63,
           sum((dot(b,1<<j)*dot(a,1<<k))<<p
               for p,(j,k) in enumerate(pairs)))<<i for i in range(3))
 core=sum(((N>>i)&1)*h<<(i*n) for i in range(3))
 return core+((B^(ell*b))<<(3*n))
D2=[]
for N in range(1,8):
 cols=[vec(q,N) for q in U]
 rows=[sum(((col>>j)&1)<<i for i,col in enumerate(cols)) for j in range(12)]
 k=null(rows,n)
 for h in k:
  q=add(U[i] for i in range(n) if h>>i&1)
  D2.append(row(q,h,N))
print('augmented normal span',len(basis(D2)),'of',3*n+3)
def aug(B):
 n=len(B); D=[]
 for N in range(1,8):
  cols=[vec(q,N) for q in B]
  rows=[sum(((col>>j)&1)<<i for i,col in enumerate(cols)) for j in range(12)]
  for h in null(rows,n):
   q=add(B[i] for i in range(n) if h>>i&1)
   a,b=line(N)
   ell=dot(q_on_pt(q,a),a&-a)
   W=sum(dot((q>>(6*i))&63,
           sum((dot(b,1<<j)*dot(a,1<<k))<<p
               for p,(j,k) in enumerate(pairs)))<<i for i in range(3))
   core=sum(((N>>i)&1)*h<<(i*n) for i in range(3))
   D.append(core+((W^(ell*b))<<(3*n)))
 return len(basis(D))
for ids in [list(range(6)),[0,1,3,4,6,7],[0,3,6,9,12,15],[0,1,2,3,6,9],[0,1,3,6,9,12],[0,1,6,7,9,10]]:
 print('fixed local indices',ids,'augmented rank',aug([U[i] for i in ids]))

# Fixed six-dimensional split quadratic test. This is not a Brent dataset.
local=[[1], [3,2], [5], [], [2,4], [], []]
B=[add(U[3*p+i] for i in range(3) if v>>i&1)
   for p,z in enumerate(local) for v in z]
def cross(a,b):
 return sum((dot(a,1<<i)*dot(b,1<<j)^dot(a,1<<j)*dot(b,1<<i))<<k
            for k,(i,j) in enumerate(cross_indices()))
top=[add(cross(p,q_on_pt(Q,p)) for p in range(1,8)) for Q in B]
print('fixed split example, xyz-coefficient rank',len(basis(top)))
print('fixed split example, augmented rank',aug(B))
assert len(basis(top))==3 and aug(B)==20
