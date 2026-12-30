import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_rankone import *
# One common rank-one matrix and a tuple of fixed matrices. Same scalar xi in all.
def equations_multi(FG,p,q,w=1):
    d=3*len(FG)+1;cols=[]
    for i in range(2*d):
        v=1<<(i%d);sh=i//d
        coef=0
        for t,(f,g) in enumerate(FG):
            poly=[0]*4
            for j in range(3):
                if f>>j&1:poly[j+sh]^=(v>>(3*t))&7
                if g>>j&1 and v>>(d-1)&1:poly[j+sh]^=w
            z=[0]*5
            for j,x in enumerate(poly):z[j]^=cross(p,x);z[j+1]^=cross(q,x)
            coef|=sum(x<<(3*j)for j,x in enumerate(z))<<(15*t)
        cols.append(coef)
    return tuple(bits(x>>j&1 for x in cols)for j in range(15*len(FG)))
def proj(FG,W):
    d=3*len(FG)+1;ann=null(W,d);prods=[]
    for p,q in product(range(8),repeat=2):
        if not (p or q):continue
        R=null((*equations_multi(FG,p,q),*ann,*(x<<d for x in ann)),2*d)
        prods.extend(tensor(p|(q<<3),x,2*d)for x in R)
    P=basis(prods);N=null(P,12*d);rows=list(ann)
    for n in N:
        for a in range(3):rows.append(((n>>(2*d*a+d))^(n>>(2*d*(a+3))))&((1<<d)-1))
    return basis(null(rows,d)),len(P)
def runmulti(FG):
    d=3*len(FG)+1;W=tuple(1<<j for j in range(d));h=[]
    while True:
        V,r=proj(FG,W);h.append((len(W),r,len(V)))
        if len(V)==len(W):return V,h
        W=V
if __name__=='__main__':
    cases=[[(1,2)],[(2,5)],[(6,1)],[(2,1),(2,4)],[(3,1),(3,4)],[(6,1),(6,2)]]
    for F in cases:
        for c in range(3):
            FG=tuple(F+[(1,0)]*c);W,h=runmulti(FG)
            print(FG,'W',W,'hist',h,'min',3*len(FG)-1)
