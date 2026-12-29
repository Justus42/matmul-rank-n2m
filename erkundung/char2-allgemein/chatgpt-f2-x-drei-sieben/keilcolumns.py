"""Static images of corrected Omega keils modulo inactive wedge span.
Rows indexed by cross(a,Z), Z annihilates U. Eliminate nu via KV."""
from keilfilter import *
def ev(v,a,d):
 return reduce(xor,((v>>(i*d))&((1<<d)-1)for i in range(3)if a>>i&1),0)
def icontr(W,a,d):
 # W encoded as vector in A^* (volume) tensored coefficient space.
 # contraction i_a(p^q)=a(p)q+a(q)p; directly compute a cross W.
 return reduce(xor,(tensor(cross(a,1<<i),(W>>(d*i))&((1<<d)-1),d)for i in range(3)),0)
def column(typ,w1,w2,c2,b):
 p,q,t=b;e=ecols(typ);d=4 if typ==0 else 3
 w=[((0 if j==0 else w1)if t&1 else 0)^((0 if j==c2 else w2)if t&2 else 0)for j in range(3)]
 N=assemble(p,q,w[0],w[1]);assert N is not None
 X,Y,Z=(scale(N,eps,d)for eps in e)
 # wedge of corrected crossing = cross(p,q)*nu + q cross eps2 N + sum reference wedges
 F=scale(w1,e[2],d)if t&1 else 0
 if t&2 and c2!=1:F^=scale(w2,e[2],d)
 # q×Z plus F in dual normal coords; then pair against a×row.
 W=F
 for i in range(3):W^=tensor(cross(q,1<<i),(Z>>(d*i))&((1<<d)-1),d)
 vv=[]
 for a in (1,2,4):
  f=(Y if dot(a,p)else 0)^(X if dot(a,q)else 0)^icontr(W,a,d)
  vv.append(f)
 return tuple(vv)
def fullrank(cols,d):return rank(sum(v<<(3*d*i)for i,v in enumerate(C))for C in cols)
def restrict(cols,L):return rank(sum(dot(v,z)<<(i*len(L)+j)for i,v in enumerate(C)for j,z in enumerate(L))for C in cols)
def verify_identity():
 # actual U approximated by a row Z and all nu satisfying Z on KV rights.
 for typ in (0,1):
  d=4 if typ==0 else 3
  for w1,w2,c2 in ((16,1,0),(16,1,1)):
   for p,q in FR:
    for t in (1,2,3):
     w=[((0 if j==0 else w1)if t&1 else 0)^((0 if j==c2 else w2)if t&2 else 0)for j in range(3)]
     N=assemble(p,q,w[0],w[1])
     if N is None:continue
     X,Y,Z=(scale(N,e,d)for e in ecols(typ))
     C=column(typ,w1,w2,c2,(p,q,t))
     F=scale(w1,ecols(typ)[2],d)if t&1 else 0
     if t&2 and c2!=1:F^=scale(w2,ecols(typ)[2],d)
     W=F
     for i in range(3):W^=tensor(cross(q,1<<i),(Z>>(d*i))&((1<<d)-1),d)
     for nu in range(1<<d):
      xx=X^tensor(p,nu,d);yy=Y^tensor(q,nu,d)
      WW=W^tensor(cross(p,q),nu,d)
      for a,j in zip((1,2,4),range(3)):
       # equality modulo span of xx,yy; evaluates equally on all rows annihilating U
       assert not rem(C[j]^icontr(WW,a,d),basis((xx,yy)))
 print('static column identity independently checked on all scalar core choices')
if __name__=='__main__':
 verify_identity();H=Counter();wit={}
 for typ in (0,1):
  d=4 if typ==0 else 3
  for a,b,c,f in product(normslots(1),normslots(1),normslots(2),normslots(2)):
   w1=a|(b<<3);w2=c|(f<<3)
   if not w1 or not w2 or rank(support(w1)+support(w2))!=2:continue
   for c2,z in product(range(2),range(1,1<<d)):
    R=masks_for(typ,w1,w2,c2,z)
    if R is None:continue
    Y,K=R;cap0=cap(K)
    if cap0<5 or state(typ,w1,w2,c2,z,K)is None:continue
    cols=[column(typ,w1,w2,c2,b)for b in K];r=fullrank(cols,d)
    H[typ,c2,r]+=1;wit.setdefault((typ,c2,r),(w1,w2,z,K))
 print('universal corrected wedge column ranks',sorted(H.items()))
 for k,v in sorted(wit.items()):print(k,v)
