from itertools import product
from collections import Counter
import json
from mu import basis,red,cross,dot,prod,pm
from phi import make_rows,evalv,fbas,polyspan,scale
from field import ker_col
def ker(rows,n):
 B=basis(rows);out=[]
 for i in range(n):
  if i in B:continue
  x=1<<i
  for j in sorted(B):
   if dot(B[j],x):x|=1<<j
  out.append(x)
 return out
def span(B):
 r=[0]
 for b in B:r+=[x^b for x in r]
 return r
def rref(xs):
 B=basis(xs)
 return tuple(sorted(red(x,{j:y for j,y in B.items() if j!=i}) for i,x in B.items()))
def trans(M,g,h):
 def ap(x):return (g[0] if x&1 else 0)^(g[1] if x&2 else 0)^(g[2] if x&4 else 0)
 return rref([((ap(x&7) if h&1 else 0)^(ap(x>>3) if h&2 else 0))|(((ap(x&7) if h&4 else 0)^(ap(x>>3) if h&8 else 0))<<3) for x in M])
# Two inherited pencil orbits from Opus sat8; reproduce all members by GL3 x GL2.
def models():
 GL3=[g for g in product(range(1,8),repeat=3) if len(basis(g))==3]
 GL2=[h for h in range(1,16) if h&3 and h>>2 and (h&3)!=h>>2]
 Ms={trans(M,g,h) for M in ([1,2,32],[1,2,4,8]) for g in GL3 for h in GL2}
 assert len(Ms)==189
 for M in sorted(Ms):
  tau=[sum(((m>>(3*k))&7)<<(3*i) for i,m in enumerate(M)) for k in range(2)]
  yield M,tau
def xpair(a,x,y):return prod(a,x|(y<<16),16)
def tauprod(x,j):return xpair(1<<j,0,x)^xpair(1<<(j+3),x,0)
def q(a,b):
 x,y=a&7,a>>3
 return (x if b&1 else 0)|(((x if b&2 else 0)^(y if b&1 else 0))<<3)|((y if b&2 else 0)<<6)
def solve_cols(A,b):
 B={}
 for i,x in enumerate(A):
  c=1<<i
  while x:
   k=x.bit_length()-1
   if k in B:y,d=B[k];x^=y;c^=d
   else:B[k]=(x,c);break
 out=0
 while b:
  k=b.bit_length()-1
  if k not in B:return None
  x,c=B[k];b^=x;out^=c
 return out
def omega_rhs(a,w):
 for x,y in product(range(8),repeat=2):
  if (cross(a&7,x)|( (cross(a&7,y)^cross(a>>3,x))<<3)|(cross(a>>3,y)<<6))==w:return x,y
 return None
def check():
 # surviving phi orbit 126, orbit252 is contradicted by single normal. 
 sp=next(x for x,n,b,k,e in json.load(open('phi-orbits.json')) if n==126)
 gen=list(basis(sp).values())
 D=make_rows(gen);E=polyspan(fbas([evalv(w,4,2) for w in D]),4,1)
 CC=[scale(w,4,l) for l in (0,1) for w in E]
 # W_1=z1 T_b, W_2=z0 T_a; choose F errors z0 T_b and z1 T_a (remove constants using e1,e2).
 assert D[0]==CC[3] and D[1]==CC[0]
 active=[]
 for a in range(1,64):
  if not cross(a&7,a>>3):continue
  for b in range(1,4):
   k=q(a,b)
   if k not in sp:continue
   coord=solve_cols(gen,k);assert coord is not None
   def value(w):
    r=0
    for j in range(4):
     if coord>>j&1:r^=w>>(9*j)&511
    return r
   # error on F_i after gauge.
   ww=[0,value(CC[1]),value(CC[2]),value(CC[1]^CC[2])]
   rhs=[omega_rhs(a,w) for w in ww]
   assert all(x is not None for x in rhs)
   active.append((a,b,rhs))
 print('active projected pairs',len(active))
 stats=Counter(); survivors=[]
 for idx,(M,tau) in enumerate(models()):
  # kernel of q=0 products. full independent lambda_i variables on A rank2.
  W0=[]
  lam=[]
  for a in range(1,64):
   a0,a1=a&7,a>>3
   if cross(a0,a1):
    xs=[a0<<(3*i) for i in range(5)];ys=[a1<<(3*i) for i in range(5)]
    cols=[dot(tau[0],x)|(dot(tau[1],x)<<1)|(dot(tau[0],y)<<2)|(dot(tau[1],y)<<3) for x,y in zip(xs,ys)]
    for v in ker([sum(((c>>j)&1)<<i for i,c in enumerate(cols)) for j in range(4)],5):
     x=sum(a0<<(3*i) for i in range(5) if v>>i&1)
     y=sum(a1<<(3*i) for i in range(5) if v>>i&1)
     W0.append(xpair(a,x,y))
   else:
    p=a0 or a1
    xs=[p<<(3*i) for i in range(5)]
    L=ker([sum(dot(t,x)<<i for i,x in enumerate(xs)) for t in tau],5)
    for v in L:
     x=sum(p<<(3*i) for i in range(5) if v>>i&1)
     W0.extend([xpair(a,x,0),xpair(a,0,x)])
  B=basis(W0)
  for c in range(4):
   Ts=[red(tauprod(x,j),B) for x in ker([t|((c>>k&1)<<15) for k,t in enumerate(tau)],16) for j in range(3)]
   targets=list(basis(Ts).values());rt=len(targets)
   stats['models']+=1
   if rt>len(active):stats['dimension']+=1;continue
   # precompute reduced products for each row and all error lists (global cards)
   AR=[]
   for a,b,rhs in active:
    a0,a1=a&7,a>>3
    xs=[a0<<(3*i) for i in range(5)];ys=[a1<<(3*i) for i in range(5)]
    cols=[dot(tau[0],x)|(dot(tau[1],x)<<1)|(dot(tau[0],y)<<2)|(dot(tau[1],y)<<3) for x,y in zip(xs,ys)]
    sol=[solve_cols(cols,v) for v in range(16)]
    R=[]
    for ll in range(1024):
     x=sum(rhs[(ll>>(2*i))&3][0]<<(3*i) for i in range(5))
     y=sum(rhs[(ll>>(2*i))&3][1]<<(3*i) for i in range(5))
     need=(c if b&1 else 0)|((c if b&2 else 0)<<2)
     r=need^ (dot(tau[0],x)|(dot(tau[1],x)<<1)|(dot(tau[0],y)<<2)|(dot(tau[1],y)<<3))
     v=sol[r]
     if v is None:R.append(None);continue
     x^=sum(a0<<(3*i) for i in range(5) if v>>i&1)
     y^=sum(a1<<(3*i) for i in range(5) if v>>i&1)
     if b&1:x|=1<<15
     if b&2:y|=1<<15
     R.append(red(xpair(a,x,y),B))
    AR.append(R)
   for ll in range(1024):
    stats['cards']+=1
    BB=basis(R[ll] for R in AR if R[ll] is not None)
    if len(BB)<rt:continue
    if all(red(t,BB)==0 for t in targets):
     survivors.append((M,c,ll,rt));stats['pass']+=1
  if idx%20==0:print('at',idx,dict(stats),flush=True)
 print('sat8 full',dict(stats),'survivors',survivors[:30])
 with open('sat8-rest.json','w') as f:json.dump(survivors,f)
if __name__=='__main__':check()
