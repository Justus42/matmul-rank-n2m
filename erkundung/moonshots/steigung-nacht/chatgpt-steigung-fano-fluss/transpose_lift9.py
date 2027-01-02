from itertools import combinations,product
from model import basis,rank,null,cross
from check import Bker,Blin,Bcoords,ten,brent
M=[713,10238,7971];m=6
def build(M,m):
 C=[[0]*m for j in range(3)]
 for a,(k,l) in enumerate(combinations(range(m),2)):
  for j in range(3):
   if (M[j]>>a)&1:C[j][k]^=1<<l;C[j][l]^=1<<k
 P={p:[Blin([C[j][i]for j in range(3)],p)for i in range(m)]for p in range(8)}
 A=[];B=[];D=[]
 for p,q in product(range(8),repeat=2):
  if not p and not q:continue
  rows=P[p]+[x<<m for x in P[q]]+[x|(x<<m)for x in P[p^q]]
  W=null(rows,2*m)
  a=sum(((p>>j&1)<<(2*j))|((q>>j&1)<<(2*j+1))for j in range(3))
  for xy in W:
   x=xy&((1<<m)-1);y=xy>>m;b=y|(x<<m)
   d=ten(a,b,2*m)
   if rank(D+[d])>len(D):A.append(a);B.append(b);D.append(d)
 tar=[(1<<((2*i)*2*m+j))^(1<<((2*i+1)*2*m+m+j)) for i in range(3)for j in range(m)]
 ans=[Bcoords(D,t)for t in tar]
 print('span',len(D),'target rank',rank(tar),'liftable',sum(x is not None for x in ans))
 if any(x is None for x in ans):return None
 CC=[sum(((x>>t)&1)<<i for i,x in enumerate(ans))for t in range(len(D))]
 T=[(a,b,c)for a,b,c in zip(A,B,CC)if c]
 assert brent(T,m);print('Brent algorithm',m,len(T))
 return T
if __name__=='__main__':
 T=build(M,m)
 if T:
  import json;open('transpose_lift9.json','w').write(json.dumps(T))
