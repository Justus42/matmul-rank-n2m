from itertools import product
import json
from collections import Counter

def basis(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return b

def red(x,b):
 for i in sorted(b,reverse=True):
  if x>>i&1:x^=b[i]
 return x

def ker(eq,n):
 b=basis(eq);out=[]
 for i in range(n):
  if i in b:continue
  x=1<<i
  for j in sorted(b):
   if (b[j]&x).bit_count()&1:x|=1<<j
  out.append(x)
 return out

def ext(xs):
 v=[0]
 for x in xs:v += [x^y for y in v[:]]
 return v

def dot(x,y):return (x&y).bit_count()&1

def model2(a,b,al,be):
 pts=(a,b);n=17;r=2;k=5
 eq=[(1<<(3*i+i))|(((al>>i)&1)<<15)|(((be>>i)&1)<<16) for i in range(3)]
 # G maps on 17 coords; D2 rankones, others standard
 G=[[1<<(3*i+j) for j in range(3)] for i in range(k)] + [[(1<<(15+i)) if p>>j&1 else 0 for j in range(3)] for i,p in enumerate(pts)]
 # independent variable additions G_{k+j} to F_i; preserve each relation
 shifts=[1<<(i*r+j) for i in range(k) for j,p in enumerate(pts) if i>=3 or not (p>>i&1)]
 return n,eq,G,shifts,pts

def model3(rank,p0):
 pts=(1,2,4);n=15;r=3;k=4
 V=[1,2,4] if rank==3 else ker([p0],3)
 eq=[sum(v<<(3*i) for i,v in enumerate(V))]
 G=[[1<<(3*i+j) for j in range(3)] for i in range(k)] + [[(1<<(12+i)) if p>>j&1 else 0 for j in range(3)] for i,p in enumerate(pts)]
 cond=[sum((1<<(i*r+j)) for i,v in enumerate(V) if v>>j&1) for j in range(r)]
 shifts=ker(cond,k*r)
 return n,eq,G,shifts,pts

def transform_model(m):
 n,eq,G,sh,pts=m
 X=ker(eq,n);assert len(X)==14
 G=[[sum(dot(y,b)<<i for i,b in enumerate(X)) for y in v] for v in G]
 return G,sh,pts

def gen(m):
 G,sh,pts=transform_model(m);s=len(pts);k=7-s
 fforms=[next(x for x in g if x) for g in G[k:]]
 pts_all=range(1,8)
 for p in pts_all:
  # rank2 projection of rank-one span at Y: p outside span of two outer dirs, or p=111 in D3.
  if s==2 and (pts[0]==pts[1] or p in (pts[0],pts[1],pts[0]^pts[1])):continue
  if s==3 and p!=7:continue
  ann=ker([p],3);assert len(ann)==2
  E=[[sum((G[j][i] if a>>i&1 else 0) for i in []) for j in range(7)] for a in []]
  # matrices map x-> two 7-bit rows
  E=[]
  for a in ann:
   row=[]
   for g in G:
    x=0
    for i in range(3):
     if a>>i&1:x^=g[i]
    row.append(x)
   E.append(row)
  evec=[sum(dot(a,1<<i)<<(7*j+l) for j,row in enumerate(E) for l,a in enumerate(row)) for i in range(14)]
  def M(x):
   v=0
   for i in range(14):
    if x>>i&1:v^=evec[i]
   return v
  # choose all forms patterns, modulo inner GL2 via L_0=1 and first different=2
  K=ker(fforms,14);assert len(K)==14-s
  Sx={0:0}
  for x in ext(K):Sx.setdefault(M(x),x)
  V=basis(list(Sx));vs=tuple(V.values())
  # solve phi coords to witness x
  fsol={}
  for x in range(1<<14):
   z=sum(dot(a,x)<<i for i,a in enumerate(fforms));fsol.setdefault(z,x)
   if len(fsol)==1<<s:break
  for L in product(range(1,4),repeat=s):
   if L[0]!=1:continue
   if any(x!=1 for x in L) and next(x for x in L if x!=1)!=2:continue
   x0=fsol[sum((l&1)<<i for i,l in enumerate(L))];x1=fsol[sum((l>>1)<<i for i,l in enumerate(L))]
   Y=M(x0)|(M(x1)<<14)
   # shifts (change complement generators by rank-one maps) in M values for both coefficients
   S=[]
   for shv in sh:
    w=0
    for i in range(k):
     for j in range(s):
      if not(shv>>(i*s+j)&1):continue
      for t,a in enumerate(ann):
       if dot(a,pts[j]):
        if L[j]&1:w^=1<<(7*t+i)
        if L[j]&2:w^=1<<(14+7*t+i)
    S.append(w)
   vb=basis(list(vs)+[x<<14 for x in vs]);assert all(red(w,vb)==0 for w in S)
   sb=basis(S);qb=dict(sb);qs=[]
   for v in list(vs)+[x<<14 for x in vs]:
    w=red(v,qb)
    if w:qb[w.bit_length()-1]=w;qs.append(v)
   for y in ext(qs):
    x=x0^Sx[y&16383];z=x1^Sx[y>>14];Q=M(x)|(M(z)<<14);assert Q==Y^y
    yield p,L,Q,x,z

if __name__=='__main__':
 models=[]
 for a,b,als,bes in [(3,5,[0,4],[0,2]),(3,7,[0,4],[0])]:
  for al in als:
   for be in bes:models.append((f'{a}-{b}-{al}-{be}',model2(a,b,al,be)))
 for rank,p0 in [(3,0),(2,3),(2,7)]:models.append((f'D3-{rank}-{p0}',model3(rank,p0)))
 with open('pencil.in','w') as f:
  print(len(models),file=f)
  for name,m in models:
   G,sh,pts=transform_model(m);cases=list(gen(m));print(name, len(cases),Counter(p for p,*_ in cases));print(name,len(cases),file=f);print(*(x for g in G for x in g),file=f)
   for p,L,Q,x,z in cases:print(p,Q,x,z,file=f)
