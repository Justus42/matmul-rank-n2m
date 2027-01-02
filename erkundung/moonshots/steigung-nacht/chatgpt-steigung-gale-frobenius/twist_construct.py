from check import *
from model import rank as brank,null,basis
from random import Random
from itertools import product
rng=Random(19247)
def gfbit(g,x,m):
 return sum((((g>>(m*j)&((1<<m)-1))&x).bit_count()%2)<<j for j in range(3))
def build(G,m,ret=False):
 D=[];A=[];B=[];Dpath=[];Ocls=[]
 # constraints for all G: cross ℓ with G(x+ω y)
 for p,q in product(range(8),repeat=2):
  if not p and not q:continue
  # column evaluation: x slot gives p×G + ω q×G; y gives q×G +ω (p+q)×G
  cols=[]
  for j in range(2*m):
   vv=0
   for i,g in enumerate(G):
    v=gfbit(g,1<<(j%m),m)
    u=0
    if j<m:u=cross(p,v)|(cross(q,v)<<3)
    else:u=cross(q,v)|(cross(p^q,v)<<3)
    vv|=u<<(6*i)
   cols.append(vv)
  W=Bker(cols)
  a=sum(((p>>j&1)<<(2*j))|((q>>j&1)<<(2*j+1))for j in range(3))
  for xy in W:
   x=xy&((1<<m)-1);y=xy>>m;b=y|(x<<m)
   if not b:continue
   d=ten(a,b,2*m)
   if brank(D+[d])>len(D):A.append(a);B.append(b);D.append(d)
 tar=[(1<<((2*i)*2*m+j))^(1<<((2*i+1)*2*m+m+j)) for i in range(3)for j in range(m)]
 rk=brank(D+tar)-len(D)
 if rk:return len(D),3*m-rk
 if not ret:return len(D),3*m
 ans=[Bcoords(D,t)for t in tar];CC=[sum(((x>>t)&1)<<i for i,x in enumerate(ans))for t in range(len(D))]
 T=[(a,b,c)for a,b,c in zip(A,B,CC)if c];assert brent(T,m);return T
if __name__=='__main__':
 for m,h in [(3,2),(4,2),(5,2),(6,3),(7,3),(8,3),(9,4),(10,4),(11,4)]:
  best=0
  for i in range(500):
   G=basis([rng.randrange(1,1<<(3*m))for _ in range(h)])
   if len(G)!=h:continue
   r,c=build(G,m)
   if c>best:best=c;print(m,h,'best',best,3*m,flush=True)
   if c==3*m:
    T=build(G,m,True);print('FOUND',m,h,G,len(T),flush=True);open('twist_counter.json','w').write(json.dumps(T));quit()
  print('done',m,h,best,flush=True)
