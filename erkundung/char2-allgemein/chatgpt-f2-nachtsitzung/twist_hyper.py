import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_multi import *
from ledger import subs,coeff
from functools import lru_cache
@lru_cache(None)
def kernels(FG):
    return [(p,q,equations_multi(FG,p,q))for p,q in product(range(8),repeat=2)if p or q]
def fastproj(FG,W):
    d=3*len(FG)+1;ann=null(W,d);prods=[]
    for p,q,eqs in kernels(FG):
        R=null((*eqs,*ann,*(x<<d for x in ann)),2*d)
        prods.extend(tensor(p|(q<<3),x,2*d)for x in R)
    P=basis(prods);N=null(P,12*d);rows=list(ann)
    for n in N:
        for a in range(3):rows.append(((n>>(2*d*a+d))^(n>>(2*d*(a+3))))&((1<<d)-1))
    return basis(null(rows,d)),len(P)
def close(FG,L):
    d=3*len(FG)+1;W=basis(null(L,d));h=[]
    while True:
        V,r=fastproj(FG,W);h.append((len(W),r,len(V)))
        if len(V)==len(W):return basis(null(W,d)),h
        W=V
        if d-len(W)>2:return basis(null(W,d)),h
FAMES=(((1,2),),((2,5),),((2,1),(2,4)))
def main():
    for cc,FF in enumerate(FAMES):
        t=len(FF);H=Counter();witness={}
        for E0 in subs((1,2,4)):
            E=basis(coeff(E0,(1,2,4)));r=len(E);FG=FF+((1,0),)*r;d=3*len(FG)+1
            base=sum(x<<(3*(i+t))for i,x in enumerate(E))
            for z in range(2):
                for h in range(1<<(3*t)):
                    v=base|h|(z<<(d-1))
                    if not v:continue
                    L,hist=close(FG,(v,))
                    kind=len(L)
                    H[r,z,kind]+=1
                    print(cc,E,h,z,'L',L,hist,flush=True)
        print('SUM',cc,sorted(H.items()),flush=True)
if __name__=='__main__':main()
