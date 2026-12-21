from six import rank,dot
from gap1 import b,t,red
from itertools import product,combinations
from collections import Counter
C=Counter();examples=[]
for R in [1]:
 for T,S in product(range(2,8),repeat=2):
  if T==S:continue
  U=(R,R^T); V=(R,R^S)
  for P in range(1,8):
   if len(b([P,T,S]))<3:continue
   n=2;pts=(S,T)
   A=[]
   W={(0,1):(1,2),(0,2):(3,2),(1,2):(3,1)}
   groups=[]
   for Q in U:groups.append(((P,Q), (0,1),(None,2)))
   for Q in V:groups.append(((P,Q), (0,2),(None,1)))
   for a0,b0 in product(U,V):groups.append(((a0,b0),(1,2),(2,1)))
   for (p,s),(c,d),rhs in groups:
    for f in range(1,8):
     if dot(p,f) or dot(s,f):continue
     L=[]
     for a in rhs:
      if a is None:L.append([0]*n+[f>>i&1 for i in range(3)])
      else:L.append([int(bool(a>>i&1) and dot(q,f)) for i,q in enumerate(pts)]+[0]*3)
     if p!=s:A+=L
     else:
      g,h=W[c,d];A.append([(g*x)^(h*y) for x,y in zip(*L)])
   dimZ=n-(rank(A)-rank([v[n:] for v in A]))
   u=int(P not in U and P not in V)
   C[u,dimZ]+=1
   if dimZ+1+u>=2 and len(examples)<5:examples.append((T,S,P,U,V,dimZ,u))
assert C=={(0,0):72,(1,0):48}
print(C,examples)
