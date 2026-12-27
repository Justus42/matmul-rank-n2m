from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diag import basis,canonical,red,span,tp,bits,rk
def kernel(rows,n):
 D=basis(rows)
 return [fill(1<<j,D) for j in range(n) if j not in D]
def fill(x,D):
 for k in sorted(D):
  if (x&D[k]).bit_count()%2:x|=1<<k
 return x
def form(a,b,n):return (a&b).bit_count()%2
def encode(v,X):
 # X list independent, expand ambient vector into coordinate bitmask
 d={}
 for j,x in enumerate(X):
  y=1<<j
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k][0];y^=d[k][1]
   else:d[k]=(x,y);break
 out=0
 while v:
  k=v.bit_length()-1
  if k not in d:raise ValueError
  v^=d[k][0];out^=d[k][1]
 return out
def make_model(L,nlabel,trace=3):
 X=kernel([sum(1<<(nlabel*i+i) for i in range(trace))],3*nlabel)
 fibers=[]
 for p in range(1,8):
  fibers.append([encode(tp(p,y,nlabel),X) for y in L[p-1]])
 return X,fibers
def relations(fibers,n):
 return [tp(h,y,n) for F in fibers for y in F for h in kernel(F,n)]
def endom(F,n):return kernel(relations(F,n),n*n)
def transport(F,n):
 return kernel([tp(h,y,n) for p,A in enumerate(F,1) for y in A for h in kernel([p],3)],3*n)
def mult(G,M,n,rows):
 # row-major G rows×n, M n×n
 z=0
 for i in range(rows):
  a=(G>>(n*i))&((1<<n)-1);s=0
  for j in bits(a):s^=(M>>(n*j))&((1<<n)-1)
  z|=s<<(n*i)
 return z
def canonical_H(X,nlabel):
 return [sum(sum(((x>>(nlabel*i+j))&1)<<k for k,x in enumerate(X))<<(len(X)*i) for i in range(3)) for j in range(nlabel)]
def make_diag(case):
 axes=(1,2,4)
 h=case
 L=[kernel([p]+([h] if p not in axes else []),5) for p in range(1,8)]
 X,F=make_model(L,5)
 return X,F,L
def make_core(m):
 L=[canonical([a for a in range(8) if mask>>a&1]) for mask in m]
 X,F=make_model(L,3)
 return X,F,L
def check(X,F,L,name):
 n=len(X);J=endom(F,n);V=transport(F,n);H=canonical_H(X,(n+1)//3)
 assert rk(H)==(n+1)//3
 assert all(red(h,basis(V))==0 for h in H)
 U=canonical(mult(g,m,n,3) for g in H for m in J)
 print(name,'X',n,'fiber dimensions',tuple(map(len,F)),'Jdim',len(J),'Vdim',len(V),'span HJ',len(U))
 print('J',J)
 # End quotient by matrices preserving H (stabilizer, even singular)
 Q=basis(H)
 # each M in J has image of H in V; coefficient mod H; kernel
 projs=[tuple(red(mult(h,m,n,3),Q) for h in H) for m in J]
 cols=[sum(x<<(3*n*i) for i,x in enumerate(v)) for v in projs]
 print('orbit linear deviation dim',rk(cols))
 return J,V,H,F
if __name__=='__main__':
 for h in (8,3,7):
  X,F,L=make_diag(h)
  check(X,F,L,'diag '+str(h))
 for line in (Path(__file__).parent/'data'/'core-models.txt').read_text().splitlines():
  m=tuple(map(int,line.split()[:7]));X,F,L=make_core(m);check(X,F,L,'core '+str(m))

# Tangent family: retain six fixed fibers; distinguished p=1 can move in full trace-zero plane.
def tangentJ(F,X):
 S=[encode(tp(1,y,3),X) for y in kernel([1],3)]
 eq=[tp(h,y,8) for i,Y in enumerate(F) for y in Y for h in kernel(S if i==0 else Y,8)]
 return kernel(eq,64)
