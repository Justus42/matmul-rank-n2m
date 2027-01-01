#!/usr/bin/env python3
# Polynomial-minor certificate for the local u=8 witness: no nonzero genuine
# channel at a defect point lying on none of the eight genuine lines.
# Verification over algebraic closure F13, not just point sampling.
import itertools,random,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from point_test import C,p,rankker
R=sum(C[:8],[])
_,rel=rankker(list(map(list,zip(*R))),24,p)
assert len(rel)==11

def mat(t,n):return [[(r[3*i]+t*r[3*i+1]+n*r[3*i+2])%p for i in range(8)] for r in rel]
def det(A):
 A=[r.copy() for r in A];d=1
 for j in range(len(A)):
  i=next((i for i in range(j,len(A)) if A[i][j]),None)
  if i is None:return 0
  if j!=i:A[j],A[i]=A[i],A[j];d=-d
  r=A[j][j];d=d*r%p;rr=pow(r,-1,p)
  for i in range(j+1,len(A)):
   v=A[i][j]*rr%p
   if v:A[i]=[(a-v*b)%p for a,b in zip(A[i],A[j])]
 return d%p

def pmul(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%p
 return r

def lagrange(i):
 a=[1];d=1
 for j in range(9):
  if j!=i:a=pmul(a,[-j%p,1]);d=d*(i-j)%p
 return [x*pow(d,-1,p)%p for x in a]
L=[lagrange(i) for i in range(9)]

def poly(I):
 # degree <=8 in each variable, interpolate each variable; enforce total <=8.
 G=[[det([mat(t,n)[i] for i in I]) for n in range(9)] for t in range(9)]
 B=[[sum(G[t][n]*L[n][j] for n in range(9))%p for j in range(9)] for t in range(9)]
 A={(i,j):sum(B[t][j]*L[t][i] for t in range(9))%p for i in range(9) for j in range(9)}
 A={ij:x for ij,x in A.items() if x};assert all(i+j<=8 for i,j in A)
 for t,n in ((9,9),(10,12),(12,10)):
  assert sum(v*t**i*n**j for (i,j),v in A.items())%p==det([mat(t,n)[i] for i in I])
 return A

def degree(f):return max(i+j for i,j in f)
def cert(polys,D):
 mons=[(i,j) for d in range(D+1) for i in range(d+1) for j in [d-i]];idx={m:i for i,m in enumerate(mons)};basis={};sources=[]
 target=[1]+[0]*(len(mons)-1)
 for k,f in enumerate(polys):
  if not f:continue
  m=D-degree(f)
  for a,b in mons:
   if a+b>m:break
   v=[0]*len(mons)
   for (i,j),x in f.items():v[idx[i+a,j+b]]=x
   source=(k,a,b);sources.append(source);comb={len(sources)-1:1}
   for j in sorted(basis,reverse=True):
    z=v[j]
    if z:
     w,c=basis[j];v=[(x-z*y)%p for x,y in zip(v,w)]
     for i,x in c.items():comb[i]=(comb.get(i,0)-z*x)%p
   j=next((j for j in range(len(v)-1,-1,-1) if v[j]),None)
   if j is None:continue
   z=pow(v[j],-1,p);v=[z*x%p for x in v];comb={i:z*x%p for i,x in comb.items() if x}
   basis[j]=(v,comb)
   if j==0:
    # row equals 1, check original polynomial combination directly.
    out={}
    for i,x in comb.items():
     k,a,b=sources[i]
     for (i,j),y in polys[k].items():out[i+a,j+b]=(out.get((i+a,j+b),0)+x*y)%p
    assert {ij:x for ij,x in out.items() if x}=={(0,0):1}
    return sorted((sources[i],x) for i,x in comb.items())
 return None
I=list(itertools.combinations(range(11),8));random.Random(28).shuffle(I)
P=[poly(i) for i in I[:20]]
for D in range(8,19):
 c=cert(P,D)
 if c:
  print('genuine rank 8 for every (t,n) over F13bar, D',D,'minors',len(P),'nonzero terms',len(c));print('certificate',c);break
else:print('no certificate in budget');assert False
