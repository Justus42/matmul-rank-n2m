#!/usr/bin/env python3
"""Check existence of scalar evaluations of the raw cubic Brent pencil for H2."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from basics import *
# All equations use P(s)=A+sT+s²(T+A+B+C)+s³ B. Easier monomial coefficients.
# diag coefficients 0,1,1,0 all have same arbitrary 3m-dimensional diagonal.
def profile(R,blocks,moving):
    W=kernel(trans(R,3*blocks))
    m=len(W)
    # G_b row vectors (functionals on W)
    G=[trans(W,3*blocks)[3*b:3*b+3]for b in range(blocks)]
    # polynomial transporters as pairs Gconstant, Glinear
    if moving==2:
        H=[(G[0],G[1])]+[(G[b],[0]*3)for b in range(2,blocks)]
    elif moving==3:
        H=[(G[1],G[0]),(G[2],G[1])]+[(G[b],[0]*3)for b in range(3,blocks)]
    else: raise ValueError(moving)
    return W,G,H
def exponents(H,m):
    pairs={(0,1):0,(0,2):1,(1,2):2}
    N=12*m
    def coeff(i,j,k,v):
        if i==j:
            return v<<(N+i*m) if k in (1,2) else 0
        return v<<((3*k+pairs[tuple(sorted((i,j)))])*m)
    eq=[]
    for g0,g1 in H:
      for u in range(3):
        # e_u × G polynomial rows
        V=[[g[(i+1)%3] if u==(i+2)%3 else g[(i+2)%3] if u==(i+1)%3 else 0 for i in range(3)]for g in (g0,g1)]
        for k in range(5):
          for i in range(3):
            y=0
            for d in (0,1):
              if 0<=k-d<=3:
                for j in range(3):y^=coeff(i,j,k-d,V[d][j])
            eq.append(y)
    return eq,N
def check(R,blocks,moving):
    W,G,H=profile(R,blocks,moving);m=len(W)
    eq,N=exponents(H,m)
    r=rank(eq);q=rank([x&((1<<N)-1)for x in eq]);loss=r-q
    return m,r,q,loss
def mk(words):
    return [sum(1<<(3*b+i-1)for b,i in row)for row in words]
R1=mk([[(0,1),(2,1),(2,2)],[(0,2)],[(1,1),(3,1),(3,3)],[(1,3)]])
R2=mk([[(1,1),(3,1)],[(0,2),(1,2)],[(0,1),(1,3),(2,2),(4,1),(5,2)],[(1,3),(2,3)]])
if __name__=='__main__':
    print('H2 linear countermodel',check(R1,6,2))
    print('H2 full countermodel',check(R2,6,3))
def ann(R,n):return kernel(trans(R,n))
def peval(f,m,c):
    out=0
    for d in ([0] if c==1 else [3] if c==2 else range(4)):
        out^=(f>>(3*m*d))&((1<<(3*m))-1)
    return out
def arows(a,m):
    v=[(a>>(j*m))&((1<<m)-1) for j in range(3)]
    x,y,z=v
    return [x<<m ^ y<<(2*m),x ^ z<<(2*m),y ^ z<<m]
def forced(R,blocks,moving):
    W,G,H=profile(R,blocks,moving);m=len(W)
    eq,N=exponents(H,m)
    sols=ann(eq,N+3*m)
    p=pivot([s>>N for s in sols])
    assert len(p)==3*m
    # find particular for each diagonal signal
    K=kernel([s>>N for s in sols])
    hom=[lin(sols,k)for k in K]
    A=[]
    for i in range(3*m):
        x=coords([s>>N for s in sols],1<<i)
        assert x is not None
        A.append(lin(sols,x))
    results=[]
    for c in (1,2,3):
        F=basis([peval(f,m,c)for f in hom])
        V=ann(sum([arows(a,m)for a in F],[]),3*m)
        rows=[r for a in A for r in arows(peval(a,m,c),m)]
        rg=rank([reduce(peval(a,m,c),pivot(F)) for a in A])
        rr=rank([sum(((r&v).bit_count()%2)<<j for j,v in enumerate(V))for r in rows])
        results.append((len(F),len(V),rg,rr))
    return results
if __name__=='__main__':
    print('H2 linear forced ranks',forced(R1,6,2))
    print('H2 full forced ranks',forced(R2,6,3))
def maps_rel(maps):
 return [sum(((v>>(4*i+k))&1)<<(3*b+i) for b,v in enumerate(maps)for i in range(3))for k in range(4)]
def batch():
 counts=Counter();seen=set()
 for line in open('h2-input.txt'):
    typ,r,price,*maps=line.split();r=int(r);price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
    assert len(maps)==r+moving
    R=maps_rel(maps)
    W,G,H=profile(R,6,moving);assert len(W)==14
    ck=check(R,6,moving)
    assert ck[-1]==0
    F=forced(R,6,moving);Hbound=sum(z[-1] for z in F)
    counts[(typ,price,Hbound)]+=1
    if typ=='full':print('full row',maps,'ranks',[z[-1] for z in F], 'sum',Hbound)
 print('total forced cubic lower ranks',sorted(counts.items()))
if __name__=='__main__':batch()
def forced_dual(R,blocks,moving):
    W,G,H=profile(R,blocks,moving);m=len(W);eq,N=exponents(H,m)
    # Row eliminate only the unknown coefficient positions. Keep the known diagonal suffix.
    low=(1<<N)-1
    piv={}
    for e in eq:
        while e&low:
            j=(e&low).bit_length()-1
            if j in piv:e^=piv[j]
            else:piv[j]=e;break
        else: assert e==0
    def red(e):
        for j in sorted(piv,reverse=True):
            if (e>>j)&1:e^=piv[j]
        return e
    result=[]
    for c in (1,2,3):
        degs=[0] if c==1 else [3] if c==2 else range(4)
        # For a source v, its 3 output functionals on unknowns must all reduce to no low bits.
        cols=[]
        for j in range(3*m):
            f=1<<j
            v=[(f>>(i*m))&((1<<m)-1)for i in range(3)]
            expr=[]
            pmap={(0,1):0,(0,2):1,(1,2):2}
            for i in range(3):
                x=0
                for d in degs:
                    for l in range(3):
                        if i!=l:x^=v[l]<<((3*d+pmap[tuple(sorted((i,l)))])*m)
                expr.append(red(x))
            # stack three low remainders and three high diagonal evals
            cols.append((sum((x&low)<<(N*i)for i,x in enumerate(expr)),sum((x>>N)<<((3*m)*i)for i,x in enumerate(expr))))
        K=kernel([x for x,y in cols])
        result.append(rank([lin([y for x,y in cols],v)for v in K]))
    return result
def full_count():
    hist=Counter();ex=Counter();ks=Counter()
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps);F=forced(R,6,moving);ranks=[z[-1] for z in F]
        assert ranks==forced_dual(R,6,moving)
        cost=sum((r+1)//2 for r in ranks)
        hist[(typ,price,cost)]+=1
        for a in ((3,4) if price==0 else (4,)):
            # General b<=2a. Also tighter if u<=2 across all bases, when available.
            cap=(14-5+4*a)//3
            cap2=(14-5+2*(a+2))//3
            ex[(a,typ,price,'passes' if cost<=cap else 'excluded')]+=1
            ks[(a,typ,price,'passes' if cost<=cap2 else 'excluded')]+=1
    print('rounded cost distribution',sorted(hist.items()))
    print('general b<=2a',sorted(ex.items()))
    print('conditional u<=2',sorted(ks.items()))
if __name__=='__main__':full_count()
def section_data(R,blocks,moving):
    W,G,H=profile(R,blocks,moving);m=len(W)
    eq,N=exponents(H,m)
    sols=ann(eq,N+3*m)
    hom=[lin(sols,k)for k in kernel([s>>N for s in sols])]
    particular=[lin(sols,coords([s>>N for s in sols],1<<i))for i in range(3*m)]
    for c in (1,2,3):
        F=basis([peval(f,m,c)for f in hom]);piv=pivot(F)
        Rq=basis([reduce(peval(a,m,c),piv)for a in particular])
        yield m,F,Rq
def min_section(m,F,Rq,maxbits=16):
    if len(F)*len(Rq)>maxbits:return None
    opts=span(F)
    choices=[[arows(r^h,m)for h in opts]for r in Rq]
    return min(rank(sum(rows,[]))for rows in itertools.product(*choices))
def minrank_batch():
    hist=Counter();ex=Counter();cs=Counter();examples={}
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps);D=list(section_data(R,6,moving))
        hist[(typ,price,tuple((len(F),len(Rq))for m,F,Rq in D))]+=1
        Hlower=[min_section(m,F,Rq)for m,F,Rq in D]
        if None in Hlower:
            cs[(typ,price,'not computed')]+=1
            continue
        cost=sum((r+1)//2 for r in Hlower)
        cs[(typ,price,cost)]+=1
        examples.setdefault((typ,price,cost),(maps,Hlower))
        for a in ((3,4) if price==0 else (4,)):
            cap=(14-5+4*a)//3
            ex[(a,typ,price,'passes' if cost<=cap else 'excluded')]+=1
    print('section dimensions',sorted(hist.items()))
    print('section exact local minimum rounded cost',sorted(cs.items()))
    print('section general b<=2a',sorted(ex.items()))
    print('section examples',sorted(examples.items()))
if __name__=='__main__':minrank_batch()
