#!/usr/bin/env python3
"""Independent bit-space checks for X3 III. No width-dependent registers."""
from itertools import product, permutations, combinations
from collections import Counter
from functools import reduce
from operator import xor

def rank(vs):
    b={}
    for v in vs:
        while v:
            k=v.bit_length()-1
            if k in b:v^=b[k]
            else:b[k]=v;break
    return len(b)
def ten(a,b,k):
    return sum(b<<(i*k) for i in range(3) if a>>i&1)
def pure_relation():
    for k in (1,2,3,4):
        stats=Counter();bad=None
        for a,b,c,d in product(range(1<<k),repeat=4):
            w=[d^(a if p&1 else 0)^(b if p&2 else 0)^(c if p&4 else 0) for p in range(1,8)]
            T=[ten(p,v,k) for p,v in enumerate(w,1)]
            assert reduce(xor,T,0)==0
            W=[v for v in w if v]
            if not W:continue
            if len(W)!=len(set(W)):
                if bad is None and rank(T)-rank(w)<2:bad=(a,b,c,d,tuple(w),rank(T)-rank(w))
                continue
            assert rank((a,b,c))==3
            rt,rw=rank(T),rank(w)
            assert rt-rw>=2
            assert (rt,rw)==((6,4) if rank((a,b,c,d))==4 else ((6,3) if d==0 else (5,3)))
            stats[rt,rw]+=1
        print("pure affine",k,sorted(stats.items()))
        if k==1:
            assert bad is not None
            print("counterprobe remove f1",bad)

def inner_cycle():
    # 0 native, 1 full, 2 cheap, P=1,Q=2,R=3.
    def mask(ps):return sum(1<<(3*c+p-1) for c,p in enumerate(ps))
    A=mask((3,2,1));B=mask((1,2,3));C=mask((1,3,2))
    slot=1<<(3+2-1)
    def sub(m):return [x for x in range(512) if not x&~m]
    vals=Counter()
    for a,b in product(sub(A),sub(B)):
        c=a^b
        if c&~C:continue
        assert not a&~slot
        vals[a]+=1
    print("inner cycle direct",sorted(vals.items()))
    # Deliberately allow an inner summation kernel of one three-slot relation.
    a=1<<2; b=1<<8; c=1; h=a^b^c
    assert a in sub(A) and b in sub(B) and c in sub(C) and h.bit_count()==3
    assert all((a^z)&~slot for z in (0,h))
    print("counterprobe inner nondirect",a,b,c,h,"A not in the full Q slot")
def outer_translation():
    C=set(range(4,8));P=(1,2,3)
    for a,b in combinations(P,2):
        delta=a^b
        pairs=sorted({tuple(sorted((s,s^delta))) for s in C})
        assert len(pairs)==2
        sums={s^t for s,t in product(*pairs)}
        assert sums=={a,b}
        # difference of two representative choices always a+b
        assert reduce(xor,sums)==delta
        print("outer translation",a,b,"representative sums",sorted(sums))

# A canonical array is zero at 0 and has sum 0 across seven nonzero points.
# Test all arrays with a prescribed period, in a three-dimensional coefficient space.
def periods(a):
    return {p for p in range(1,8) if all(a[q]==a[q^p] for q in range(8))}
def arrays(p):
    pairs=sorted({tuple(sorted((q,q^p))) for q in range(8)})
    assert pairs[0]==(0,p)
    for vals in product(range(8),repeat=3):
        a=[0]*8
        for (u,v),c in zip(pairs[1:],vals):a[u]=a[v]=c
        yield tuple(a)
def dot(a,b):return (a&b).bit_count()%2
def normal_rank(sets,k):
    return rank(ten(n,v,k) for p,S in sets for n in range(1,8) if not dot(n,p) for v in S)
def period_test():
    A=[a for a in arrays(1) if periods(a)=={1}]
    B=[b for b in arrays(2) if periods(b)=={2}]
    hist=Counter()
    for a,b in product(A,B):
        c=tuple(x^y for x,y in zip(a,b))
        per=periods(c)
        for p in (3,4):
            if per!={p}:continue
            # Every such triple of arrays is usable only if the corresponding point
            # coefficient spaces include all their values.
            assert reduce(xor,a)==reduce(xor,b)==reduce(xor,c)==0
            spaces=[]
            for arr in (a,b,c):
                ss={0}
                for x in arr:ss|={y^x for y in ss}
                spaces.append(ss)
            common=set.intersection(*spaces)-{0}
            if p==3:
                assert common
                assert normal_rank([(1,common),(2,common),(3,common)],3)<=3*rank(common)
                hist[p]+=1
            else:
                u,alpha,v=a[2],a[4],b[1]
                assert alpha==b[4]
                assert all(a[q]==((u if q&2 else 0)^(alpha if q&4 else 0)) for q in range(8))
                assert all(b[q]==((v if q&1 else 0)^(alpha if q&4 else 0)) for q in range(8))
                assert rank([u,alpha])==rank([v,alpha])==rank([v,u])==2
                assert normal_rank([(1,[u,alpha]),(2,[v,alpha]),(4,[u,v])],3)<=9
                hist[p]+=1
    print("period triple arrays",len(A),len(B),sorted(hist.items()))
    # Plane-period vectors and their representations in a 3-dimensional quotient.
    vals=Counter()
    for alpha in range(1,8):
        for gamma in range(8):
            slots=[(q,[gamma if q<4 else alpha^gamma]) for q in range(1,8)]
            occupied=sum(bool(v[0]) for q,v in slots)
            r=normal_rank(slots,3)
            vals[occupied,r]+=1
            if occupied<=5:assert r+2*(5-occupied)<9
    print("period plane quotient",sorted(vals.items()))
    # Counterprobe: omitting the full coefficient quotient rank 9 allows
    # a plane-period element with coefficient outside the full line.
    r=normal_rank([(1,[1]),(2,[1]),(3,[1]),(4,[2]),(5,[4])],3)
    assert r==7
    print("counterprobe drop quotient normal rank",r,"instead of 9")

def budgets():
    # full color 11, cheap color 11-b, third color 8-a; two-point big case.
    for b in (4,5):
        for a in range(7-b):
            u=11-b;T=6-a-b;k=(0,1,2)[a]
            cap=2*u+T+k
            assert cap<17
            print("big core",b,a,"U overlap",T,"alpha+kernel upper",cap)
    for a in range(3):
        k=(0,1,2)[a];cap=12+2-a+k
        assert cap==14
        print("big beta-nine shortcut",a,"total",cap)
    # Part II small mixed final rows with new prices.
    rows=[(14,9,0,2,12,3),(15,10,0,2,13,3),
          (15,9,0,3,13,3),(15,9,1,2,12,4)]
    for m,j,t,e,outer,inner in rows:
        # second row: old conservative outer 13, new cycle inner 3
        assert outer+inner<m+2
        print("small mixed",m,j,t,e,outer,inner,outer+inner)
    # Triple equal: one relation color always has loss >=2. If all classes
    # singleton, even maximal transverse additions do not enter SKl.
    for m in (13,14,15):
        s=m+2;beta=2*m-3
        assert (s+6+1)//2+2*((s+1)//2)>beta
    # twisted all active L and relation in singleton or collision.
    assert 11+9+8>27 and 12+8+8>27
    # Triple equal alpha=0: K has dimension three, core five in pure relation color.
    # c collides: core6, U direct. c singleton + other full: (10,10,7).
    assert 2*8<17 and 2*6+1+1<17
    # aligned alpha!=0, relation-color c collides implies beta_c>=12;
    # if cheap point loci confined to two, L-SKl forces beta0,beta1>=8.
    assert 12+8+8>27
    # triple equal m14 unique row (10,8,7), formal beta+1 slots
    for t,e in ((0,2),(1,1)):
        i=10+t;outer=i+3*(e-1);inner=2+t
        assert outer+inner<16
        print("triple equal m14",i,t,e,outer,inner,outer+inner)
    # m15 relation color singleton, only one other collision.
    for b in (9,10):
        for c in range(10,28):
            n=27-b-c
            if n<7:continue
            print("triple equal cheap price",c,b,n)
            assert (c,b,n) in ((10,9,8),(11,9,7),(10,10,7))

if __name__=="__main__":
    pure_relation();inner_cycle();outer_translation();period_test();budgets()
