"""Nine-coordinate universal obstruction for two-pole bundle.
Projection keeps the 3 labels of the rank-three relation plus y.
"""
from linear import *
from collections import Counter
H=3;N=10
p,q=1,2
Om=[(a,q,2) for a in range(1,8) if a!=q]+[(p,b,1) for b in range(1,8) if b!=p]+[(p,q,3)]
R=1|1<<4|1<<8
def tx(a,l):return pt(a,l,3)
def prod(a,b,x0,x1):
    B=x1|(x0<<N);return sum(B<<(2*N*i) for i in range(6) if (a|(b<<3))>>i&1)
def Y(p,k,x0,x1):return prod(p if k&1 else 0,p if k&2 else 0,x0,x1)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def base():
    Ys=[Y(a,k,x0,x1) for a in range(1,8) for l in ker([a],3) for k in (1,2) for x0,x1 in ((tx(a,l),0),(0,tx(a,l)))]
    Os=[prod(a,b,tx(a,l),tx(b,l)) for a in range(1,8) for b in range(1,8) if a!=b for l in ker([a,b],3)]
    Z=[z(a,x) for a in (1,2,4) for x in ker([R],N)]
    return basis(Ys+Os),Z

def omega(f,g,a,b,r):
    if r==2:
        L=next(x for x in range(8) if dot(a,x)==0 and dot(q,x)==dot(a,g))
        return tx(a,L)^tx(p,f),tx(q,L)^tx(a,g)^(1<<9)
    if r==1:
        L=next(x for x in range(8) if dot(p,x)==dot(b,f) and dot(b,x)==0)
        return tx(b,f)^tx(p,L)^(1<<9),tx(b,L)^tx(q,g)
    L=next(x for x in range(8) if dot(p,x)==dot(q,f) and dot(q,x)==dot(p,g))
    return tx(p,f)^tx(p,L)^tx(q,f)^(1<<9),tx(q,g)^tx(p,g)^tx(q,L)^(1<<9)
def model(f,g):
    B,Z=base()
    active=[prod(a,b,*omega(f,g,a,b,r)) for a,b,r in Om]
    active += [Y(p,k,1<<9,tx(q,g)) for k in (1,2)]+[Y(q,k,tx(p,f),1<<9) for k in (1,2)]
    U=basis((*B,*active));Q=[red(x,U) for x in Z]
    K=mapker(Q);D=ker(K,27)
    # Right support dimension of all missing target functionals, wrt the 9 basis:
    # determines whether any right hyperplane can avoid the obstruction.
    right=rk((d>>(9*i))&511 for d in D for i in range(3))
    return len(U),rk(Q),right
if __name__=="__main__":
    for f in (0,2,4,6):
      for g in (0,1,4,5):
        d,miss,supp=model(f,g);print(f,g,d,miss,supp)
        assert miss
