"""Small affine-normal implication solver. No search of tensor profiles."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
from collections import defaultdict
def afeval(a,f):return reduce(xor,(v for j,v in enumerate(f)if a>>j&1),0)
def canonical_clause(v):
 B=basis(v)
 return None if 1 in B else B
def clauses(z,mut=False):
 i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 assert not k
 out=set();N0=Counter()
 # Exact no-overlap of coloured forced images at each point.
 for P in range(1,8):
  AA=[]
  for c in range(3):
   FF=F[c][P-1]
   AA.append({tuple(reduce(xor,(FF[j][h]for j in range(len(FF))if t>>j&1),0)for h in range(5))for t in range(1,1<<len(FF))})
  for c,d in ((0,1),(0,2),(1,2)):
   for x,y in product(AA[c],AA[d]):
    eq=tuple(a^b for a,b in zip(x,y))
    for a in x:
     C=canonical_clause((*eq,a^1))
     if C is not None:out.add(C)
 normal0=len(out)
 for c in range(3):
  slack=2*b[c]-3*g[c]+3*td[c]+sum((p,q,p^q)[c]==0 for (p,q),_,_ in YY)-17
  if slack:continue
  for P in range(1,8):
   A=[tensor(P,v,5)for v in (1,2,4,8,16)]
   A += [tensor((q,p,q)[c],v,5)for p,q,v in I if (p,q,p^q)[c]==P]
   vb=basis(v for v in range(32)if MP[P-1]>>v&1);T=[tensor(q,v,5)for q in (1,2,4)for v in vb]
   nb=null(A,15);N=[];R=[]
   for a in nb:
    t=bits(dot(a,x)for x in T)
    if rem(t,basis(R)):N.append(a);R.append(t)
   for a in span(N)-{0}:
    K=[afeval(a,v[P-1])for v in B[c]]
    K += [afeval(a,tensor_form) for q in (1,2,4) for tensor_form in [tuple(x if q>>j&1 else 0 for j in range(3)for x in mu[c][P-1])]]
    for q in (1,2,4):
     for f in F[c][P-1]:
      h=afeval(bits(dot(a,tensor(q,1<<j,5))for j in range(5)),f)
      C=canonical_clause((*K,h^1))
      if C is not None and not mut:out.add(C)
 return tuple(sorted(out,key=lambda a:(len(a),a))),normal0
def search(C,n,cap):
 nodes=0
 def dfs(C,L):
  nonlocal nodes
  nodes+=1
  if nodes>cap:return None
  # reduce each clause on current affine system; collect units until stable.
  while True:
   D=set();one=None
   for K in C:
    T=canonical_clause(rem(x,L)for x in K)
    if T is None:continue
    if not T:return False
    if len(T)==1:one=T[0];break
    D.add(T)
   if one is None:break
   L=basis((*L,one^1))
   assert 1 not in L
  if not D:return True
  # choose shortest clause, prefer clauses sharing frequent variables
  K=min(D,key=lambda a:(len(a),a))
  # Recompute reduced clauses if propagation ended; all D covered.
  DD=tuple(sorted(D,key=lambda a:(len(a),a)))
  for x in K:
   LL=basis((*L,x^1))
   if 1 not in LL:
    z=dfs(DD,LL)
    if z is not False:return z
   L=basis((*L,x))
   if 1 in L:break
  return False
 v=dfs(C,())
 return v,nodes
if __name__=='__main__':
 H=Counter()
 for f,u in (l.split()for l in open('jobs.txt')):
  z=read('data/'+f)
  if z[3]:continue
  C,r=clauses(z);v,n=search(C,z[4],1000);H[str(v)]+=1
  print(f,'clauses',len(C),'point',r,'result',v,'nodes',n,flush=True)
 print('totals',sorted(H.items()))
