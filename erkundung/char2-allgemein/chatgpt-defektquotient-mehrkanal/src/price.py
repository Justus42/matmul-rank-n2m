"""Two independent presentations of the simultaneous defect quotient."""
from linear import *
from random import Random
from collections import Counter

def evalT(T,v,lab,h):
    return sum(dot(t,pt(v,lab,h))<<i for i,t in enumerate(T))
def labels_T(T,p,h):
    return [evalT(T,p,1<<g,h) for g in range(h)]
def getpre(cols,y):
    # All local systems tiny; solve by elimination with tracked lifts.
    bb={}
    for i,c in enumerate(cols):
        x=1<<i
        while c:
            k=c.bit_length()-1
            if k in bb:
                a,b=bb[k];c^=a;x^=b
            else:bb[k]=(c,x);break
    x=0
    while y:
        k=y.bit_length()-1
        if k not in bb:return None
        a,b=bb[k];y^=a;x^=b
    return x
def trans(p,x,h):
    return sum(cross(p,sum(((x>>(i*h+g))&1)<<i for i in range(3)))<<(3*g) for g in range(h))
def rows_of_w(w,s):
    return tuple(sum(((w>>(i+3*j))&1)<<j for j in range(s)) for i in range(3))
def point_lift(p,w,C,T,h):
    s=len(C);vs=[next(v for v in range(8) if cross(p,v)==(w>>(3*i)&7)) for i in range(s)]
    x=y=0
    for v,(a,b) in zip(vs,C):x^=pt(v,a,h);y^=pt(v,b,h)
    col=labels_T(T,p,h)
    q=getpre(col,sum(dot(t,x)<<i for i,t in enumerate(T)))
    r=getpre(col,sum(dot(t,y)<<i for i,t in enumerate(T)))
    if q is None or r is None:return None
    return x^pt(p,q,h),y^pt(p,r,h)
def kernelimage(a,b):
    return basis(lincomb(a,z) for z in mapker(b))
def extra(a,b):
    I=kernelimage(a,b);J=kernelimage(b,a)
    return len(I)+len(J)-rk((*I,*J))
def direct(h,C,T,W):
    hp=3*h; P=basis(pt(p,pt(p,x,h),hp) for p in range(1,8) for x in mapker(labels_T(T,p,h)))
    # Correct for mapker trailing zeros: columns count = h.
    R=[];W1=[()]
    for p in range(1,8):
        good=[]
        for w in span(W[p]):
            v=point_lift(p,w,C,T,h)
            if v is not None:good.append(w)
        W1.append(basis(good))
        for w in W1[-1]:
            x,y=point_lift(p,w,C,T,h)
            R.append((red(pt(p,x,hp),P),red(pt(p,y,hp),P)))
    a=[x for x,y in R];b=[y for x,y in R]
    # independent large-space formula: build D, intersect axes by eliminating once
    fullD=basis([x for x in P]+[x<<(3*hp) for x in P]+[x|(y<<(3*hp)) for x,y in R])
    a0=[x&((1<<(3*hp))-1) for x in fullD];b0=[x>>(3*hp) for x in fullD]
    e=extra(a,b)
    assert extra(a0,b0)==len(P)+e
    assert len(fullD)==2*len(P)+rk([x|(y<<(3*hp)) for x,y in R])
    return len(P),e,W1,len(R),len(P)

def az(v,p,i):
    v=(v>>(12*i))&4095
    return ((v>>9)&7)^lincomb([(v>>(3*j))&7 for j in range(3)],p)
def affine(h,C,T,W):
    s=len(C);a=len(T);n=12*s
    im=[()]+[basis(labels_T(T,p,h)) for p in range(1,8)]
    diag=basis(sum(evalT(T,p,1<<g,h)<<(a*(p-1)) for p in range(1,8)) for g in range(h))
    def fun(v):
        rr=0;xx=0;yy=0;offset=0
        for p in range(1,8):
            w=x=y=0
            for i,(l,r) in enumerate(C):
                z=az(v,p,i);w^=cross(p,z)<<(3*i);x^=evalT(T,z,l,h);y^=evalT(T,z,r,h)
            rr^=red(w,W[p])<<offset;offset+=3*s
            rr^=red(x,im[p])<<offset;offset+=a
            rr^=red(y,im[p])<<offset;offset+=a
            xx^=x<<(a*(p-1));yy^=y<<(a*(p-1))
        return rr,red(xx,diag),red(yy,diag)
    dat=[fun(1<<j) for j in range(n)]
    K=mapker([x for x,y,z in dat])
    a0=[lincomb([y for x,y,z in dat],k) for k in K]
    b0=[lincomb([z for x,y,z in dat],k) for k in K]
    B=6*h-sum(len(im[p]) for p in range(1,8))+len(diag)
    return B,extra(a0,b0)

def main():
    rng=Random(20261227)
    # A polynomial row curve with disjoint pairs, and with an overlap chain.
    # Actual C is obtained independently by explicit polynomial membership.
    curves=[
      (6,[(16,32)]),
      (7,[(1,2),(4,8)]),
      (7,[(1,2),(2,4)]),
      (8,[(1,2),(4,8),(16,32)]),
      (8,[(1,2),(2,4),(4,8)]),
      (8,[(1,2),(2,4),(16,32,64)]),
    ]
    hist=Counter()
    for h,poly in curves:
        N=gf_basis(poly,h)
        assert not degree_vectors(N,h,0)
        C=[(v&((1<<h)-1),v>>h) for v in degree_vectors(N,h,1)]
        assert rk(a for a,b in C)==rk(b for a,b in C)==len(C)
        s=len(C);assert s<=len(N)
        for it in range(120):
            a=rng.randrange(0,7);T=list(basis(rng.randrange(1,1<<(3*h)) for j in range(a)))
            W=[() for _ in range(8)]
            if it%3==0:
                # only 0..3 nonzero blocks
                for _ in range(it%4):
                    p=rng.randrange(1,8);z=rng.randrange(1<<(3*s));w=sum(cross(p,z>>(3*i)&7)<<(3*i) for i in range(s));W[p]=basis((*W[p],w))
            elif it%3==1:
                n=rng.randrange(1,8)
                for p in range(1,8):
                    if not dot(p,n):
                        W[p]=basis(sum(n<<(3*j) for j in range(s) if (x>>j)&1) for x in range(1,1<<s))
            else:
                for p in range(1,8):
                    W[p]=basis(cross(p,q)<<(3*j) for j in range(s) for q in (1,2,4))
            B,e,W1,_,_=direct(h,C,T,W)
            assert affine(h,C,T,W)==(B,e)
            cost=sum(len(w) for w in W1);sy=rk(row for p in range(1,8) for w in W1[p] for row in rows_of_w(w,s))
            J=[]
            for j,(aa,bb) in enumerate(C):
                for i in (1,2,4):
                    J.append(evalT(T,i,aa,h)|evalT(T,i,bb,h)<<(len(T)*8)) # evaluated separately below
            # combined pencil generic rank: linear coefficients over GF256.
            rows=[tuple(((evalT(T,i,aa,h)>>j)&1)^(((evalT(T,i,bb,h)>>j)&1)*2) for aa,bb in C for i in (1,2,4)) for j in range(len(T))]
            inj=len(gf_rref(rows,3*s))==3*s
            if cost<=2 or (cost<=3 and sy>=2):assert e==0
            if it%3==1 and inj:assert e==0
            hist[(h,s,e)]+=1
    print("direct/affine comparisons",sum(hist.values()), sorted(hist.items()))
    # Exact control from the previous single channel, against dropping injectivity.
    h=6;C=[(32,16)];T=[1056];W=[()]+[basis([4]) if not dot(p,4) else () for p in range(1,8)]
    B,e,*_=direct(h,C,T,W);assert affine(h,C,T,W)==(B,e) and e==1
    print("noninjective line control",B,e)
    # Deliberately wrong: independent coefficient choices in place of one paired defect.
    # X'=A⊗V, one point p=1, transversals v=2. Correct pair has only one column.
    h=4;p=1;v=2;C=[(1,2)];W=[() for _ in range(8)];W[p]=(cross(p,v),)
    B,e,*_=direct(h,C,[],W);assert affine(h,C,[],W)==(B,e) and e==0
    P=basis(pt(q,pt(q,1<<g,h),3*h) for q in range(1,8) for g in range(h))
    a=red(pt(p,pt(v,1,h),3*h),P)
    assert a
    assert extra([a,0],[0,a])==1
    print("wrong independent coefficients detected",B,e,"false extra",1)
    # A nontrivial multi-channel embedding of the exceptional 3-block pattern.
    # Add an unused linear channel to the preceding exact counterexample.
    h=8;C=[(32,16),(64,128)]
    # transport the old relation mask to 8 labels
    T=[sum(((1056>>(6*i+g))&1)<<(8*i+g) for i in range(3) for g in range(6))]
    B,e,*_=direct(h,C,T,[()]+[basis([4]) if not dot(p,4) else () for p in range(1,8)])
    assert e==1
    print("multi-channel three-block boundary",B,e)
    # Plane counterexample to a width-free fixed B* threshold. A direct extra
    # channel has T_a=I, T_b=0; the old plane example remains as a direct summand.
    C=[(32,16),(64,128)]
    T=[sum(((t>>(6*i+g))&1)<<(8*i+g) for i in range(3) for g in range(6)) for t in (131345,1188,67584)]
    T += [1<<(8*i+6) for i in range(3)]
    W=[()]+[basis(w for w in range(8) if not dot(p,w) and not dot(1,w)) for p in range(1,8)]
    B,e,*_=direct(8,C,T,W)
    rows=[tuple(((evalT(T,i,aa,8)>>j)&1)^(((evalT(T,i,bb,8)>>j)&1)*2) for aa,bb in C for i in (1,2,4)) for j in range(len(T))]
    assert len(gf_rref(rows,6))==6 and B==28 and e==1
    assert affine(8,C,T,W)==(B,e)
    print("plane B>=25 not width-free",B,e,"injective",6)
if __name__=="__main__":main()
