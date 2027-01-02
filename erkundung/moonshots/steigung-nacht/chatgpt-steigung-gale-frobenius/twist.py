from check import *
from model import rank as brank,null,basis as bs
from framebase import gadget
from random import Random
import json
def calc(T,m,tag):
 assert brent(T,m);P=[];rows=[];norms=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  P.append((p,q,x,y))
  for j in range(3):
   for k in range(j+1,3):
    r0=r1=0
    # (p+ωq) × G(x+ωy), ω²=ω+1
    r0=((x<<(m*j))if p>>k&1 else 0)^((x<<(m*k))if p>>j&1 else 0)^((y<<(m*j))if q>>k&1 else 0)^((y<<(m*k))if q>>j&1 else 0)
    r1=((y<<(m*j))if p>>k&1 else 0)^((y<<(m*k))if p>>j&1 else 0)^((x<<(m*j))if q>>k&1 else 0)^((x<<(m*k))if q>>j&1 else 0)^((y<<(m*j))if q>>k&1 else 0)^((y<<(m*k))if q>>j&1 else 0)
    rows.extend([r0,r1])
 H=null(rows,3*m);h=len(H);G=[]
 for g in H:
  v=[]
  for p,q,x,y in P:
   if not cross(p,q):continue
   j=next(j for j in range(3)if cross(p,q)>>j&1)
   gx=sum((((g>>(m*i)&((1<<m)-1))&x).bit_count()%2)<<i for i in range(3))
   v.append((cross(p,gx)>>j)&1)
  G.append(sum(x<<i for i,x in enumerate(v)))
 b=brank(G);n=h-b
 rowrank=brank(g>>(i*m)&((1<<m)-1)for g in H for i in range(3))
 N=[cross(p,q)for p,q,x,y in P if cross(p,q)]
 gn=brank(g&sum(((a>>j)&1)<<i for i,a in enumerate(N))for g in G for j in range(3))
 print(tag,'Htw,Hcommon,twist,rowrank,normal twist rank',h,n,b,rowrank,gn)
 return h,n,b,rowrank,gn
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
 calc(T,16,'actual79');calc(gadget(T,16),16,'gadget86')
 TT,m=moving();calc(TT,m,'nonminimal121')
 rng=Random(72)
 for i in range(6):
  a=rng.randrange(1,64);b=rng.randrange(1,1<<32)
  calc(T+[(a,b,1),(a,b,1)],16,'cancel pair '+str(i))
 from transpose_lift9 import build,M
 X=build(M,6);calc(X,6,'exotic46')
if __name__=='__main__':
 X=json.load(open('twist_counter.json'))
 assert calc(X,8,'actual77 twist row defect')[:4]==(3,0,3,8)
