"""Full-point capacity and one-dimensional label projection checks."""
from linear import *
from random import Random
from itertools import product
from collections import Counter

def fullpoint():
    L=[()]+[ker([p],5) for p in range(1,8)]
    rel=1|1<<6|1<<12
    H=basis([sum(1<<(15*i+5*i+g) for i in range(3)) for g in range(5)]+[pt(p,rel,15) for p in (1,2,4)])
    assert len(H)==8 # 5 transporters and 3 equivalent extensions vanishing on X'
    def con(p):return [pt(n,pt(p,x,5),15) for n in ker([p],3) for x in L[p]]
    def K(S):return basis(red(v,H) for v in ker([g for p in S for g in con(p)],45))
    def locrows(p,B):return [p]+[sum(dot(v,pt(n,pt(p,1<<g,5),15))<<g for g in range(5)) for n in ker([p],3) for v in B]
    cases=Counter()
    for j in range(4,8):
        for S in combinations(range(1,8),j):
            C=K(S); extra=len(C)
            missing=[p for p in range(1,8) if p not in S]
            ds=[len(ker(locrows(p,C),5)) for p in missing]
            I=len(ker([r for p in range(1,8) for r in locrows(p,C)],5))
            cases[(j,extra,tuple(ds),I)]+=1
            if j==7:assert extra==0
            if j==6:
                assert extra==1 and ds==[2]
            if j==5:
                assert extra==3 and ds==[2,2] and I==2
                p,q=missing
                Cp=K((*S,p));Cq=K((*S,q))
                assert len(Cp)==len(Cq)==1 and rk((*Cp,*Cq))==2
                # A plane preserving three directions in each missing point would
                # contain both one-dimensional kernels. Check the unique such plane.
                C2=basis((*Cp,*Cq))
                assert len(ker(locrows(p,C2),5))==len(ker(locrows(q,C2),5))==2
            if j==4 and rk(missing)==2:
                assert I==2
    print("full-point rank table",sorted(cases.items()))
    # pure capacity patterns; i is exact common-label dimension; these are only
    # necessary dimension patterns, not full configurations.
    for h in (7,8):
        for threshold in (22,24):
            hist=Counter();keep=[]
            for d in product(range(5),repeat=7):
                S=[p for p in range(1,8) if d[p-1]==4];miss=[p for p in range(1,8) if p not in S]
                if len(S)>=6:continue
                for i in range(3):
                    if i>min(d) or sum(d)-i<threshold:continue
                    if len(S)==5:
                        if i<2:continue
                        if h==8 and max(d[p-1] for p in miss)>2:continue
                        if h==7 and min(d[p-1] for p in miss)>2:continue
                    if len(S)==4 and rk(miss)==2 and i<2:continue
                    hist[len(S)]+=1
                    keep.append((d,i))
            print("capacity",h,threshold,"labeled dimension patterns",len(keep),sorted(hist.items()))
            if threshold==24:
                assert all(len([a for a in d if a==4]) in (3,4) for d,i in keep)

def project():
    # Fano relations: lines not containing a marked point span all dependencies
    # among the other six; removing any one line still spans all dependencies.
    lines=sorted({sum(1<<(p-1) for p in (a,b,a^b)) for a in range(1,8) for b in range(a+1,8)})
    assert len(lines)==7 and rk(lines)==4
    for p in range(1,8):
        assert rk(l for l in lines if not(l>>(p-1)&1))==3
    for l in lines:assert rk(x for x in lines if x!=l)==4
    print("Fano line-relations",len(lines),rk(lines),"deletions",7,7)
    # Exact random and designed label projections. Projection drops last label;
    # X is its intersection with a selected binary linear subspace.
    # A kernel line may be pure (rank1) or have rank2/3 when dropping multiple labels.
    rng=Random(8823);hist=Counter()
    def check(h,kdel,X):
        h2=h-kdel
        def pi(x):return sum(((x>>(i*h))&((1<<h2)-1))<<(i*h2) for i in range(3))
        X=basis(X);P=[pi(x) for x in X]
        K=mapker(P)
        assert len(K)==1
        L=[];Lp=[]
        for p in range(1,8):
            A=basis(x for x in range(1<<h) if not red(pt(p,x,h),X))
            L.append(A)
            Lp.append(basis(x&((1<<h2)-1) for x in A))
        I=basis(x for x in span(L[0]) if all(not red(x,b) for b in L))
        Ip=basis(x for x in span(Lp[0]) if all(not red(x,b) for b in Lp))
        loss=sum(map(len,L))-sum(map(len,Lp))
        assert len(I)==len(Ip) and loss<=1
        hist[(kdel,loss)]+=1
    for t in (1,2,3):
        h0=3;h=h0+t
        K=pt(1,1<<h0,h)
        for rep in range(120):
            # force chosen rank 1,2,3 tensor kernel by explicit graph lift
            K=0
            rr=min(t,rep%3+1)
            for i in range(rr):K^=1<<(h*i+h0+i)
            # graph on arbitrary base image
            D=basis(rng.randrange(1,1<<(3*h0)) for _ in range(rng.randrange(1,10)))
            def lift(x):return sum((((x>>(i*h0))&((1<<h0)-1))|(rng.randrange(1<<t)<<h0))<<(i*h) for i in range(3))
            check(h,t,[K]+[lift(x) for x in D])
        # explicit pure common span and kernel line
        check(h,t,[K]+[1<<(i*h+g) for i in range(3) for g in range(h0)])
    print("projection comparisons",sum(hist.values()),sorted(hist.items()))
if __name__=="__main__":fullpoint();project()
