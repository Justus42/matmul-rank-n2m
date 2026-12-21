from six import rank, dot
from gap1 import b,t,red
from itertools import permutations, product
from collections import Counter
def raw(st):
 pt=[];K=[0,0]
 for P,z in enumerate(map(int,st),1):
  if z==4:
   K[0]|=1<<len(pt);K[1]|=2<<len(pt);pt.extend((P,P))
  elif z:
   for j in range(2):
    if z>>j&1:K[j]|=1<<len(pt)
   pt.append(P)
 return pt,K
C=Counter();ex=None
for l in open('types'):
 if ' ' not in l:continue
 st,a,bv,ma,mb,mc=l.split()
 pt,K=raw(st);n=len(pt)
 B=b([t(P,1<<i,n) for i,P in enumerate(pt)]+[t(P,k,n) for P in [1,2,4] for k in K])
 def reps(z,M):
  return {P:next(x for x in range(1,1<<n) if red(t(P,x,n),B)==z) for P in range(1,8) if M>>(P-1)&1}
 for (d,A),(e,H) in permutations([(int(a),int(ma)),(int(bv),int(mb))]):
  U,V=reps(d,A),reps(e,H)
  for P,Q in product(U,V):
   S=P^Q
   for M0 in [6,7]:
    if (M0==6)!=(d==e):continue
    if M0==7 and (not S or not (int(mc)>>(S-1)&1)):continue
    D=[[R^next(iter(Z)) for R in Z]+[S^next(iter(Z))] for Z in (U,V)]
    if not all(len(b(w))==3 for w in D):continue
    M=[]
    for k in K:
     for e0 in [1,2,4]:
      M.append([int(bool(k>>i&1 and h&e0)) for i,h in enumerate(pt)]+[0]*6)
    for f in range(1,8):
     if dot(f,P) or dot(f,Q):continue
     M.append([0]*n+[int(f>>i&1) for i in range(3)]+[2*(f>>i&1) for i in range(3)])
    for c,P0,Z in [(0,P,U),(1,Q,V)]:
     for R,x in Z.items():
      for f in range(1,8):
       if dot(f,P0) or dot(f,R):continue
       w=[(2 if c==0 else 1)*int(bool(x>>i&1) and dot(f,T)) for i,T in enumerate(pt)]
       p=[(3)*(f>>i&1) for i in range(3)]
       w+=p+[0]*3 if c==0 else [0]*3+p
       M.append(w)
    r=rank(M)-rank([m[n:] for m in M]); upper=n-r
    C[M0,upper]+=1
    if upper>=n-3 and ex is None:ex=(st,P,Q,M0,upper)
assert C and all(upper==0 for (mask,upper) in C)
print(C,ex)
