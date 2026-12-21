from six import rank,dot
from gap1 import b,t,red
from itertools import product,combinations
from collections import Counter
C=Counter();examples=[]
# Common midpoint T for the three direct middle masks.
# Class 3 contains both Ys, so high and middle have the same pair.
for R in [1]:
 for T in range(2,8):
  S=T
  U=V=(R,R^T)
  for P in range(1,8):
   if P in (R,T,R^T):continue
   for n in range(3,8):
    for K in combinations(range(1,8),n):
     Base=b([t(p,1<<i,n) for i,p in enumerate(K)]+[t(p,(1<<n)-1,n) for p in (1,2,4)])
     q={}
     for Q in range(1,8):
      for x in range(1<<n):
       z=red(t(Q,x,n),Base)
       q.setdefault(z,{}).setdefault(Q,x)
     for qq,Z in q.items():
      if not all(Q in Z for Q in V):continue
      # In the off-core case, subtract the common off-core vector at S.
      # In the core-only case, require exactly 2 possible left points (3 was eliminated).
      for ext in (0,1):
       if not ext and (not qq or len(Z)!=2):continue
       if ext and not (qq==0 or len(Z)>=2):continue
       pts=K+((S,) if ext else ())+ (T,)
       m=len(pts)
       A=[]
       for f in (1,2,4):
        A.append([int(i<n and dot(p,f)) for i,p in enumerate(pts)]+[0]*3)
       W={(0,1):(1,2),(0,2):(3,2),(1,2):(3,1)}
       groups=[]
       for Q in (P,P^T):
        groups.append(((P,Q),(0,1),(None,1<<(m-1)),False))
       for Q in V:
        groups.append(((P,Q),(0,2),(None,Z[Q]|((1<<n) if ext else 0)),True))
       for a0,b0 in product(U,V):
        groups.append(((a0,b0),(1,2),(1<<(m-1),Z[b0]|((1<<n) if ext else 0)),False))
       for (p,s),(c,d),rhs,three in groups:
        for f in range(1,8):
         if dot(p,f) or dot(s,f):continue
         L=[]
         for a in rhs:
          if a is None:L.append([0]*m+[f>>i&1 for i in range(3)])
          else:L.append([int(bool(a>>i&1) and dot(q,f)) for i,q in enumerate(pts)]+[0]*3)
         if p!=s and not three:A+=L
         else:
          g,h=W[c,d];A.append([(g*x)^(h*y) for x,y in zip(*L)])
       dimZ=m-(rank(A)-rank([v[m:] for v in A]))
       dimK=n-(rank(A)-rank([v[n:] for v in A]))
       # n-1 dimensional core, plus ext adds one independent high right; kernel <=1.
       # At least m pure paths and one defect over the whole modeled right span.
       s1=n+ext-(rank(A)-rank([v[n+ext:] for v in A]))
       mi=(m+3)//2
       C[dimZ+1>=mi and s1>=n+ext-2]+=1
       if dimZ+1>=mi and s1>=n+ext-2 and len(examples)<5:examples.append((T,S,P,K,ext,qq,dimZ,s1))
assert C and not C[True]
print(C,examples)
