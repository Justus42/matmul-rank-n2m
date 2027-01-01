# Direct finite-field check of the polynomial constants c on five caps. No
# Hesse marker-price data used: parameterization by actual Gale kernel.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product,combinations
from random import Random
from collections import Counter
from points import Field
from finite_caps import data,cap,g

def null(A,n,p):
 A=[[a%p for a in r] for r in A]; piv=[];k=0
 for j in range(n):
  i=next((i for i in range(k,len(A)) if A[i][j]),None)
  if i is None:continue
  A[k],A[i]=A[i],A[k];v=pow(A[k][j],-1,p);A[k]=[v*x%p for x in A[k]]
  for i in range(len(A)):
   if i!=k and A[i][j]:v=A[i][j];A[i]=[(a-v*b)%p for a,b in zip(A[i],A[k])]
  piv.append(j);k+=1
  if k==len(A):break
 out=[]
 for j in range(n):
  if j in piv:continue
  v=[0]*n;v[j]=1
  for i,l in enumerate(piv):v[l]=-A[i][j]%p
  out.append(v)
 return out

def add(a,b,p):return [(x+y)%p for x,y in zip(a,b)]
def mul(a,b,p):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
 return c

def trim(a):
 while len(a)>1 and a[-1]==0:a.pop()
 return a

def ev(a,t,p):return sum(x*pow(t,i,p) for i,x in enumerate(a))%p

def polyprod(T,p):
 c=[1]
 for t in T:c=mul(c,[-t%p,1],p)
 return c

def interp(ts,ys,p):
 v=[0]*len(ts)
 for i,t in enumerate(ts):
  l=polyprod(ts[:i]+ts[i+1:],p);a=ys[i]*pow(ev(l,t,p),-1,p)%p
  v=add(v,[a*x%p for x in l],p)
 return trim(v)

def check(p,T):
 F=Field(p);U,V=null(list(map(list,zip(*T))),5,p);v=next(add([a*x%p for x in U],[b*y%p for y in V],p) for a,b in product(range(p),repeat=2) if any([a,b]) and all((a*x+b*y)%p for x,y in zip(U,V)));w=U if F.rank([U,v])==2 else V
 ts=[w[i]*pow(v[i],-1,p)%p for i in range(5)];assert len(set(ts))==5
 den=polyprod(ts,p);weights=[pow(ev(polyprod(ts[:i]+ts[i+1:],p),t,p),-1,p) for i,t in enumerate(ts)]
 # choose point representatives on the degree-two chart.
 ps=[[v[i]*pow(weights[i],-1,p)*x%p for x in T[i]] for i in range(5)];P=[interp(ts,[op[j] for op in ps],p) for j in range(3)];assert all(len(poly)<=3 for poly in P);assert F.rank([a+[0]*(3-len(a)) for a in P])==3
 # fiber span, including G-only P*.
 pairs=[];dirs=[]
 for i,(x,y,z) in enumerate(ps):
  if not (x or (y+z)%p):hs=[(0,0,1)]
  else:
   hs=[(h1,h2,g(F,(x,y,z),(h1,h2))) for h1,h2 in [(1,t) for t in range(p)]+[(0,1)] if g(F,(x,y,z),(h1,h2)) is not None]
   b=[]
   for q in hs:
    if F.rank(b+[q])>len(b):b.append(q)
   hs=b
  for h1,h2,gg in hs:pairs.append([a*b%p for a in (x,y,z) for b in (h1,h2)]+[gg]);dirs.append((i,h1,h2,gg))
 ker=null(list(map(list,zip(*pairs))),len(pairs),p);assert len(ker)<=2
 cs=[];Hpol=[]
 for r in ker:
  h=[[0,0,0] for _ in range(5)]
  for c,(i,*vec) in zip(r,dirs):h[i]=add(h[i],[c*x%p for x in vec],p)
  H=[interp(ts,[h[i][j]*pow(weights[i],-1,p)%p for i in range(5)],p) for j in range(3)];assert len(H[0])<=2 and len(H[1])<=2 and len(H[2])<=4
  # residuals polynomial degree <=5 and exact evaluation at p+? use coefficient multiplication, not interpolation aliasing.
  def combine(A,B,k=1):return trim(add(A+[0]*(max(len(A),len(B))-len(A)),[k*x%p for x in B]+[0]*(max(len(A),len(B))-len(B)),p))
  x,y,z=P;X2=combine(y,z);f1=combine(combine([3*x%p for x in mul(y,y,p)],mul(y,X2,p),-3),mul(X2,X2,p));f21=[-a%p for a in mul(x,x,p)];f22=combine(mul(y,y,p),mul(y,X2,p),-1)
  r1=combine(mul(f1,H[0],p),mul(x,H[2],p),-1);r2=combine(combine(mul(f21,H[0],p),mul(f22,H[1],p)),mul(X2,H[2],p),-1)
  c=(r1[5] if len(r1)==6 else 0,r2[5] if len(r2)==6 else 0);assert r1==trim([c[0]*x%p for x in den]) and r2==trim([c[1]*x%p for x in den]);cs.append(c);Hpol.append(H)
 assert F.rank(cs)==len(ker)
 return len(ker)

if __name__=="__main__":
 rng=Random(27);hist=Counter()
 for p in (7,13):
  P,N,H,M=data(Field(p));B=[x for x in P if len(M[x])==3];R=[x for x in P if x not in B]
  trials=0
  while trials<1200:
   b=rng.choice([0,1,2,3,4]);T=tuple(rng.sample(B,b)+rng.sample(R,5-b))
   if not cap(Field(p),T):continue
   r=check(p,T);hist[(p,r)]+=1;trials+=1
  # Explicit rank2 sample from independent finite cap register in F7.
  if p==7:
   T=((1,0,3),(1,0,5),(1,3,0),(1,1,0),(1,2,6));assert check(p,T)==2
 print('conic chart samples, polynomial residual verified',sorted(hist.items()),'explicit F7 rank2 verified')
