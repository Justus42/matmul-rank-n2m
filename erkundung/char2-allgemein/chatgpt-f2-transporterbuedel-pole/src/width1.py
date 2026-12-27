"""Contracted binary <3,2,1> with two independent poles at coordinate colors."""
from linear import *
from collections import Counter
# raw r(z)= b1 + z b0 (rho=B^T J z), take homogeneous r coefficients r0,r1.
# product matrix in outer A x inner left x inner right, index outer + 3*left + 6*right.
def prod(a,b,r):
    # A0=a,A1=b; right B=(r1,r0)
    return ((a|(b<<3)) if r&2 else 0)^(((a|(b<<3))<<6) if r&1 else 0)
def raw(a,b,r):
    return ((a if r&1 else 0))^(((a if r&2 else 0)^(b if r&1 else 0))<<3)^((b if r&2 else 0)<<6)
Z=tuple((1<<i)|(1<<(i+9)) for i in range(3))
p,q=1,2
Om=[]
for a in range(1,8):
    if a!=q:Om.append((a,q,2))
for b in range(1,8):
    if b!=p:Om.append((p,b,1))
Om.append((p,q,3))
assert len(Om)==13
S=subspaces(2)
stats=[]
def test(Lp,Lq):
    # p Y must root infinity, r=z0; q Y must root zero, r=z1.
    Y=[(p if k&1 else 0,p if k&2 else 0,1) for k in Lp]+[(q if k&1 else 0,q if k&2 else 0,2) for k in Lq]
    Yprod=basis(prod(*t) for t in Y);Yraw=basis(raw(*t) for t in Y)
    X=[red(raw(*t),Yraw) for t in Om];P=[red(prod(*t),Yprod) for t in Om]
    # Work in product quotient by Y; for each support maintain raw rank and Z inclusion.
    z=basis(red(a,Yprod) for a in Z)
    counts=Counter();minimum=10;example=None
    for s in range(1<<13):
        inds=[j for j in range(13) if s>>j&1]
        r=rk(X[i] for i in inds)
        if r>5:continue
        L=basis(P[i] for i in inds)
        if all(not red(a,L) for a in z):
            counts[r]+=1
            if r<minimum:minimum=r;example=inds
    return minimum,example,counts
for Lp in S:
 for Lq in S:
    m,e,c=test(Lp,Lq)
    print("Y",Lp,Lq,"min u",m,"witness",e,"counts",sorted(c.items()))
    stats.append((Lp,Lq,m))
for eps,u,sY in ((1,3,1),(2,2,2),(3,1,2),(0,4,0)):
    # Any nonzero local subspace possible with a Dreier or single; one block cost per point.
    # sY = number active distinct points because r=2 and p,q are basis directions.
    models=[(a,b,m) for a,b,m in stats if bool(a)+bool(b)<=eps and bool(a)+bool(b)>=sY and m<=u]
    print("pilot",eps,u,sY,"survivors",len(models),models)
