from collections import defaultdict, Counter
from itertools import combinations
import sys
def rem(B,x):
 for p in sorted(B,reverse=True):
  if x>>p&1:x^=B[p]
 return x
def add(B,x):
 x=rem(B,x)
 if x:B[x.bit_length()-1]=x;return 1
 return 0
def basis(xs):
 B={}
 for x in xs:add(B,x)
 return B
def xor(xs):
 a=0
 for x in xs:a^=x
 return a
def tensor(p,x,n):return xor(x<<(j*n) for j in range(3) if p>>j&1)
def quot_enum(j,minimum):
 yield ()
 if j>minimum:
  for a in range(1,1<<j):yield (a,)
 if j>minimum+1:
  print('codim 2 case',j,minimum,file=sys.stderr)
  for a in range(1,1<<j):
   for b in range(a+1,1<<j):
    if (a^b)>b:yield (a,b)
 if j>minimum+2:raise ValueError((j,minimum))
def compress(xs,Q,n):
 idx=[i for i in range(n) if i not in Q]
 return [sum((1<<j) for j,i in enumerate(idx) if remv>>i&1)
         for x in xs for remv in [rem(Q,x)]]
def calc(F,C):
 n=len(F); G=defaultdict(list)
 for t,f in enumerate(F):
  for c,p in enumerate(f):G[c,p].append(3*t+c)
 Gs=[sum(c==i for c,p in G) for i in range(3)]
 rights=[q<<(2*t) for t in range(n) for q in (1,2,3)]
 U=basis(xor(rights[j] for j in g) for g in G.values())
 V=compress(rights,U,2*n); jmax=2*n-len(U)
 poss=[r for r in ((9,9,6),(9,8,7),(8,8,8)) if all(g<=12-v for g,v in zip(Gs,r))]
 if not poss:return
 C['frames',n]+=1
 def data(V,j):
  T=basis(tensor(p,V[3*t+c],j) for t,f in enumerate(F) for c,p in enumerate(f))
  rank=len(T)
  classes=[tensor(f[1],V[3*t],j) for t,f in enumerate(F)]
  return rank,sum(add(T,x) for x in classes)
 if data(V,jmax)[1]!=n:return
 C['formal',n,jmax]+=1
 for K in quot_enum(jmax,n+(n>=11)):
  j=jmax-len(K)
  if j>13:continue
  Q=basis(K); u=compress(V,Q,jmax)
  d=[0]*3
  for (c,p),g in G.items():
   r=len(basis(u[t] for t in g))
   if len(g)>2*r:break
   d[c]+=r
  else:
   if sum(d)>min(3*j-n,22 if j==12 else 24 if j==13 else 2*j-1):continue
   if data(u,j)!=(sum(d),n):continue
   W=[len(basis(u[t] for t in range(c,len(u),3))) for c in range(3)]
   for hc in poss:
    if any(x>y for x,y in zip(d,hc)):continue
    D=[min(hc[i]-W[i],12-n) for i in range(3)]
    if j+min(D[i]+D[k] for i,k in combinations(range(3),2))<13:continue
    C['candidate',n,j,hc,tuple(d),tuple(W)]+=1
    print((F,K,j,hc,tuple(d),tuple(W),tuple(u)))
C=Counter()
for ln in open(sys.argv[1]):
 h,*row=map(int,ln.split())
 F=[tuple(map(int,str(a))) for a in row]
 calc(F,C)
for k,v in sorted(C.items()):print(k,v,file=sys.stderr)
