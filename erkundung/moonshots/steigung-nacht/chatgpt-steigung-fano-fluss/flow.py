import itertools
from check import *
from check import *
E=[(n,p) for n in range(1,8) for p in range(1,8) if (n&p).bit_count()%2==0]
Q=null([sum(1<<j for j,(n,p) in enumerate(E)if n==a)for a in range(1,8)]+[sum(1<<j for j,(n,p) in enumerate(E)if p==a)for a in range(1,8)],len(E));f=len(Q);X=[sum((q>>j&1)<<i for i,q in enumerate(Q))for j in range(len(E))];D=[ten(p,x,f)for (_,p),x in zip(E,X)];C=[]
for n in range(1,8):
 pp=[(p,x)for (nn,p),x in zip(E,X)if nn==n];C.append(ten(pp[0][0],pp[1][1],f))
def profile(Ks,t):
 K=basis(ten(k,x,f)for n,p,x in [(n,p,x)for (n,p),x in zip(E,X)] for k in Ks[n-1]);W=null(K,f*t); pr=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));m=len(W)
 D2=[ten(p,pr(x<<(i*f)),m)for i in range(t)for (_,p),x in zip(E,X)];C2=[]
 for i in range(t):
  for n in range(1,8):
   pp=[(p,x)for (nn,p),x in zip(E,X)if nn==n];C2.append(ten(pp[0][0],pr(pp[1][1]<<(i*f)),m))
 d=rank(D2);s=rank(D2+C2)-d;expected=7*t-sum(rank(K)for K in Ks)
 # projected point directness / e
 dsum=sum(rank(pr(x<<(i*f))for i in range(t)for (n,P),x in zip(E,X)if P==p)for p in range(1,8));P2=list(itertools.combinations_with_replacement(range(3),2));vv=[]
 for dd in basis(D2):
  for i in range(3):
   z=0
   for j in range(3):z^=((dd>>(j*m))&((1<<m)-1))<<(P2.index(tuple(sorted([i,j])))*m)
   vv.append(z)
 return m,d,dsum-d,len(vv)-rank(vv),s,expected
if __name__=='__main__':
 for labels in [(1,2,3),(1,2,4)]:
  Ks=[[]for _ in range(7)]
  for n,k in zip(labels,(1,2,3)):Ks[n-1]=[k]
  print(labels,profile(Ks,2))
 for labels in [(1,2,3,4),(1,2,4,7),(1,2,4,3)]:
  Ks=[[]for _ in range(7)]
  for n,k in zip(labels,(1,2,4,7)):Ks[n-1]=[k]
  print(labels,profile(Ks,3))
