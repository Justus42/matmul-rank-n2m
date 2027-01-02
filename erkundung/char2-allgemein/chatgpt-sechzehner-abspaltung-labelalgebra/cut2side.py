from cuts import *
from itertools import combinations
def independent(U,m):
 mask=(1<<m)-1
 def ok(z):
  x=z&mask;y=z>>m
  return x and y and x!=y
 for z in U:
  if ok(z):return z
 for x,y in combinations(U,2):
  if ok(x^y):return x^y
 return 0
def root(A,p,q,m,n):
 # p,q independent; extract left inverse and annihilator constraints
 D=next((i,j)for i,j in combinations(range(n),2)if ((p>>i&1)*(q>>j&1))^((p>>j&1)*(q>>i&1)))
 i,j=D
 xy=[];Z=[]
 for b in A:
  P=pieces(b,m,n)
  x=(P[i] if q>>j&1 else 0)^(P[j] if q>>i&1 else 0)
  y=(P[j] if p>>i&1 else 0)^(P[i] if p>>j&1 else 0)
  xy.append(x|(y<<m));Z.append(b^t(p,x,m,n)^t(q,y,m,n))
 return canonical(xor(xy[i]for i in range(len(xy))if w>>i&1)for w in fk(Z))
def maps(K,m,n,d):
 # all nonzero coefficient matrices with nonzero real image possibilities
 A={a:canonical(V[d])for a,V in K.items() if V[d]}
 P=modes(K,m,n,d)
 W={}
 nmask=(1<<n)-1
 for a,V in A.items():
  for g in range(1,1<<(2*n)):
   p=g&nmask;q=g>>n
   if p and q and p!=q:
    R=root(V,p,q,m,n)
    if independent(R,m):W[a,g]=R
   else:
    # p,q equal or one zero; any U with independent pair requires nonzero mode vector
    if (a,p or q) in P:W[a,g]=None
 return A,P,W
def restrict(U,a,g,A,P,W,m,n):
 R=W[a,g]
 if R is not None:return canonical(fi(U,R))
 p=g&((1<<n)-1);q=g>>n;mask=(1<<m)-1;V=P[a,p or q]
 Z=[red(((u&mask)if p else 0)^((u>>m)if q else 0),V)for u in U]
 return canonical(xor(U[i]for i in range(len(U))if w>>i&1)for w in fk(Z))
def close(U,key,A,P,W,m,n):
 a,g=key;R=W[a,g]
 if R is not None:return all(not red(u,R)for u in U)
 p=g&((1<<n)-1);q=g>>n;mask=(1<<m)-1;V=P[a,p or q]
 return all(not red(((u&mask)if p else 0)^((u>>m)if q else 0),V)for u in U)
def dfs(K,m,n,d,limit=4000):
 A,P,W=maps(K,m,n,d);keys=list(W);todo=[]
 # one canonical basis for each image 2-space
 for a,g in keys:
  if W[a,g] is None:continue
  p=g&((1<<n)-1);q=g>>n
  if (p,q)==tuple(sorted((p,q,p^q))[:2]):todo.append(W[a,g])
 seen=set();hist=Counter();best=0;wit=None;iterations=0
 while todo:
  U=todo.pop()
  if U in seen:continue
  seen.add(U)
  if not independent(U,m):continue
  C={a:basis(g for b,g in keys if b==a and close(U,(a,g),A,P,W,m,n))for a in A}
  v=sum(map(len,C.values()));hist[v]+=1
  if v>best:best=v;wit=independent(U,m);print('new best',n,v,'nodes',len(seen),'space',len(U),flush=True)
  if len(seen)>=limit:return best,wit,len(seen),hist,False
  for a,g in keys:
   if not red(g,C[a]):continue
   I=restrict(U,a,g,A,P,W,m,n);iterations+=1
   if I and I not in seen and independent(I,m):todo.append(I)
  if len(seen)%100==0:print('nodes',n,len(seen),'todo',len(todo),'iterations',iterations,flush=True)
 return best,wit,len(seen),hist,True
if __name__=='__main__':
 import sys
 for tag in sys.argv[1:] or ('mixed-mult.json',):
  m,T=load(tag);brent(T,m);K=local(T)
  for n,d in ((2,0),(3,1)):
   b,w,c,h,complete=dfs(K,m,n,d)
   print(tag,n,'best rank2',b,'nodes',c,'hist',sorted(h.items()),'complete',complete,flush=True)
   if w:
    x=w&((1<<m)-1);y=w>>m
    r=sum(map(len,kernels(K,[x,y],m,n,d).values()));assert r>=b
    print('witness exact score',r,flush=True)
