import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markers import *
from ring import add,sub,smul,div,det
from collections import Counter
from itertools import combinations

def plus(P,Q):return tuple(add(a,b) for a,b in zip(P,Q))
def Fv(P):
 x,y,z=P;X0=y;X1=x;X2=add(y,z)
 return ((smul(3,add(sub(smul(3,mul(X0,X0)),smul(3,mul(X0,X2))),mul(X2,X2))),Z),(smul(-3,mul(X1,X1)),smul(3,sub(mul(X0,X0),mul(X0,X2)))))
def g3(P):
 x,y,z=P
 if x==ONE:return (smul(3,add(sub(mul(y,y),mul(y,z)),mul(z,z))),Z)
 return (Z,div(smul(3,neg(mul(y,z))),add(y,z)))
def Q(P,G):
 f=Fv(P);ell=(P[0],add(P[1],P[2]));return tuple(tuple(sub(f[i][j],mul(ell[i],G[j])) for j in range(2)) for i in range(2))
def md(M):return sub(mul(M[0][0],M[1][1]),mul(M[0][1],M[1][0]))
def pol(A,B):return sub(sub(md(tuple(tuple(add(x,y) for x,y in zip(a,b)) for a,b in zip(A,B))),md(A)),md(B))
cnt=Counter()
for I in combinations(range(8),3):
 P=[B[i] for i in I]
 if dot(P[0],cross(P[1],P[2]))==Z:continue
 G=[g3(p) for p in P];V=[Q(plus(P[i],P[j]),plus(G[i],G[j])) for i,j in [(0,1),(0,2),(1,2)]]
 assert all(Q(p,g)==((Z,Z),(Z,Z)) for p,g in zip(P,G))
 # det(Q)= a x² y² + b x² z² + c y² z² + d x² y z + e x y² z + f x y z²
 co=[md(v) for v in V]+[pol(V[0],V[1]),pol(V[0],V[2]),pol(V[1],V[2])]
 n=len(set(i for i,m in enumerate(true) if any(m>>j&1 for j in I)))
 pattern=tuple(int(x!=Z) for x in co);cnt[(n,pattern)]+=1
 if n==6:print('triangle',I,'residual',co[3:])
 # norms characteristic uniform: report all prime factors
 for c in co:
  if c!=Z:assert set(primes(norm(c)))<={3}
print('coeff patterns',sorted(cnt.items()))
# Factor remaining quadratic when exactly two pair-lines are true.  Coordinate
# permutation: name common B vertex 0, the two non-common vertices 1,2.
for I in combinations(range(8),3):
 if dot(B[I[0]],cross(B[I[1]],B[I[2]]))==Z:continue
 if len(set(j for j,m in enumerate(true) if any(m>>i&1 for i in I)))!=7:continue
 common=next(i for i in I if all(any((m>>i&1) and (m>>j&1) for m in true) for j in I if j!=i))
 T=[common]+[i for i in I if i!=common];P=[B[i] for i in T];G=[g3(p) for p in P];V=[Q(plus(P[i],P[j]),plus(G[i],G[j])) for i,j in [(0,1),(0,2),(1,2)]]
 a,b,c=[md(v) for v in V];d,e,f=pol(V[0],V[1]),pol(V[0],V[2]),pol(V[1],V[2]);assert a==b==Z and all(x!=Z for x in (c,d,e,f))
 assert mul(d,c)==mul(e,f)
 # residual = (d x+e y)(d x+f z)/d
 # test each factor line in the original Hesse coordinates by evaluation on B/D
 target1=(d,e,Z);target2=(d,Z,f)
 def collinear_eq(n,v):
  # n in original coordinates, eval on barycentric vertices
  return cross(tuple(dot(n,p) for p in P),v)==(Z,Z,Z)
 hits=[[l for l,n in enumerate(L) if collinear_eq(n,v)] for v in (target1,target2)]
 assert all(len(z)==1 for z in hits), (I,hits)
 assert all(l in set(j for j,m in enumerate(true) if any(m>>i&1 for i in I)) for z in hits for l in z)
print('all 24 seven-line triples: determinant residual factors are already hit true lines')
# emit exact K-base patterns and residual lines for C++ relaxation; also 4-cap masks hitting 7.
for I in combinations(range(8),3):
 if dot(B[I[0]],cross(B[I[1]],B[I[2]]))==Z:continue
 union={j for j,m in enumerate(true) if any(m>>i&1 for i in I)}
 if len(union)!=7:continue
 common=next(i for i in I if all(any((m>>i&1) and (m>>j&1) for m in true) for j in I if j!=i))
 T=[common]+[i for i in I if i!=common];P=[B[i] for i in T];G=[g3(p) for p in P];V=[Q(plus(P[i],P[j]),plus(G[i],G[j])) for i,j in [(0,1),(0,2),(1,2)]]
 d,e,f=pol(V[0],V[1]),pol(V[0],V[2]),pol(V[1],V[2]);vs=( (d,e,Z),(d,Z,f) )
 hits=[next(l for l,n in enumerate(L) if cross(tuple(dot(n,p) for p in P),v)==(Z,Z,Z)) for v in vs]
 print('pattern3',sum(1<<i for i in I),next(i for i in range(8) if i not in union),*hits)
for I in combinations(range(8),4):
 if any(dot(B[k],cross(B[i],B[j]))==Z for i,j,k in combinations(I,3)):continue
 union={j for j,m in enumerate(true) if any(m>>i&1 for i in I)}
 if len(union)==7:print('pattern4',sum(1<<i for i in I),next(i for i in range(8) if i not in union))
# No five-cap in the nine basepoints, uniformly (incidence norms checked here).
B9=B+[(Z,ONE,neg(ONE))]
for a,b,c in combinations(B9,3):
 u=dot(a,cross(b,c));assert u==Z or set(primes(norm(u)))<={3}
assert not any(all(dot(B9[i],cross(B9[j],B9[k]))!=Z for i,j,k in combinations(I,3)) for I in combinations(range(9),5))
print('all 126 five-subsets of nine bases contain a collinear triple')
# Independent repeat of 4-base augmented-rank filter (previous V4).
nums=Counter()
for I in combinations(range(8),4):
 if any(dot(B[i],cross(B[j],B[k]))==Z for i,j,k in combinations(I,3)):continue
 A=[list(B[i])+list(g3(B[i])) for i in I];ds=[det([[a[j] for j in (0,1,2,k)] for a in A]) for k in (3,4)]
 if ds==[Z,Z]:
  assert all(m&sum(1<<i for i in I) for m in true);nums[3]+=1
 else:
  assert any(d!=Z and set(primes(norm(d)))<={3} for d in ds);nums[4]+=1
print('four-base aug-rank control',sorted(nums.items()));assert nums=={3:6,4:24}
