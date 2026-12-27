"""Three-pole residue geometry: exact width-one obstruction depends on F2 scalars."""
from itertools import product
def basis(rows,q,n):
 b={}
 for r in rows:
  r=[x%q for x in r]
  for k,a in sorted(b.items()):
   if r[k]:
    c=r[k];r=[(x-c*y)%q for x,y in zip(r,a)]
  if any(r):
   k=next(i for i,x in enumerate(r) if x);c=pow(r[k],-1,q);r=[x*c%q for x in r]
   b[k]=r
 return len(b)
V=((1,0),(0,1),(1,1));P=((1,0,0),(0,1,0),(0,0,1))
def evalA(a,b,v,q):
 return tuple((v[0]*x+v[1]*y)%q for x,y in zip(a,b))
def prod(A,B,q):
 a,b=A
 return [(x*y)%q for x in (*a,*b) for y in B]
def targ(i):
 # left inner-major, right standard coordinates
 a=[0]*12;a[2*i]=1;a[2*(i+3)+1]=1;return a
def span(q):
 D=[]
 for k,v in enumerate(V):
  other=[i for i in range(3) if i!=k]
  for al,be in product(range(1,q),repeat=2):
   w=[tuple(al*x%q for x in P[other[0]]),tuple(be*x%q for x in P[other[1]])]
   # solve A(V_i)=scaled p_i, A(V_j)=scaled p_j
   a=[];b=[]
   for i in range(3):
    ai,bi=next((x,y) for x,y in product(range(q),repeat=2) if all((V[j][0]*x+V[j][1]*y)%q==w[t][i] for t,j in enumerate(other)))
    a.append(ai);b.append(bi)
   D.append(prod((a,b),v,q))
 Z=[targ(i) for i in range(3)]
 print(q,"types",len(D),"span",basis(D,q,12),"plus target",basis(D+Z,q,12))
 assert (basis(D,q,12)==basis(D+Z,q,12))==(q!=2)
 if q>2:
  # choose two distinct nonzero coefficients so the corresponding products
  # independently generate both outer components of each root family.
  E=[]
  for k in range(3):
   j=k*(q-1)**2;E.extend([D[j],D[j+(q-1)+1] if q==2 else D[j+q-1]])
  # choose (1,1) and (2,1): determinant nonzero.
  assert basis(E,q,12)==6 and basis(E+Z,q,12)==6
  print(q,"six explicit types span full target")
for q in (2,3,5):span(q)
