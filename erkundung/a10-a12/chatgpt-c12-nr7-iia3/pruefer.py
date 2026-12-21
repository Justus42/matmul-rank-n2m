#!/usr/bin/env python3
"""C12 Nr. 7: exact polynomial checks. Binary linear forms: s=1, t=2."""
from collections import Counter
from itertools import product

def xor(xs):
    a=0
    for x in xs: a^=x
    return a
def dot(x,y): return (x&y).bit_count()%2
def cross(a,b):
    return sum((dot(a,1<<j)*dot(b,1<<k)^dot(a,1<<k)*dot(b,1<<j))<<i
               for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def lin(l,a,b): return dot(l,a)+2*dot(l,b)
def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1;b>>=1
    return r
def divmod2(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        d=a.bit_length()-b.bit_length()
        q^=1<<d;a^=b<<d
    return q,a
def gcd(a,b):
    while b:a,b=b,divmod2(a,b)[1]
    return a
def rat(a,b):
    d=gcd(a,b)
    return divmod2(a,d)[0],divmod2(b,d)[0]
def det(a,b):return ((a&1)*(b>>1))^((b&1)*(a>>1))

def check_cubics():
    for L,S,g in product(range(4),repeat=3):
        for x in (S,g):
            assert mul(mul(L,x),L^x)==mul(6,det(L,x))
        for H in range(4):
            if mul(L,H)==S^mul(2,g):
                F=mul(S,S)^mul(2,mul(g,g))^mul(mul(L,L),H)
                assert mul(L,F)==mul(6,det(L,S)^mul(2,det(L,g)))
    print('Kubikidentitaet: alle 64 Tripel, H=0,s,t,s+t')

FRAMES=[(a,b) for a,b in product(range(1,8),repeat=2) if a!=b]
# Cache the two-column equations on the SAME T5 candidate.
def collect(r4):
    pool=[]
    for a,b in FRAMES:
        A=tuple(lin(1<<j,a,b) for j in range(3))
        E=A[0];L=lin(r4,a,b);N=cross(a,b)
        for h in range(8):
            g=lin(6,a,b) if h&1 else 0
            Eg=mul(E,g)
            if Eg not in (0,2):continue
            for B0,B1 in product(range(8),repeat=2):
                cr=(cross(a,B0),cross(a,B1)^cross(b,B0),cross(b,B1))
                Fcross=[sum((cr[k]>>j&1)<<k for k in range(3)) for j in range(3)]
                if Fcross!=[mul(2,mul(A[1],g)),mul(2,mul(A[0],g)),0]:continue
                B=tuple(lin(1<<j,B0,B1)^(mul(2,g) if j==2 else 0) for j in range(3))
                Hs=[u for u in range(4) if tuple(mul(x,u) for x in A)==B]
                assert len(Hs)==1
                H=Hs[0]
                pool.append((a,b,N,h,H,g,E,L,Eg,lin(r4,B0,B1)))
    return pool

def rows(pool,s):
    for a,b,N,h,H,g,E,L,Eg,S in pool:
        if S!=xor(lin(s[j],a,b) for j in range(3) if h>>j&1):continue
        assert mul(L,H)==S^mul(2,g)
        F=mul(S,S)^mul(2,mul(g,g))^mul(mul(L,L),H)
        if bool(F)==bool(Eg):
            yield (a,b,N,h,H,g,E,L,Eg,S,F)

def pairs(rows):
    return tuple({rat(F,Eg) for a,b,N,h,H,g,E,L,Eg,S,F in rows if Eg and E==c} for c in (1,2))

def rank_POLY(M):
    B={}
    for r in M:
        r=list(r)
        for j in range(len(r)):
            g=r[j]
            if not g:continue
            if j not in B:B[j]=r;break
            b=B[j];f=b[j]
            r=[mul(f,x)^mul(g,y) for x,y in zip(r,b)]
            d=0
            for x in r:d=gcd(x,d)
            if d:r=[divmod2(x,d)[0] for x in r]
    return len(B)

def iia():
    r4=7;s=(0,2,4); R=list(rows(collect(r4),s))
    K1,K2=pairs(R);K=K1&K2
    print('IIa-3 kappa je Farbe:',sorted(K1), sorted(K2))
    print('IIa-3 gemeinsames kappa:',sorted(K))
    assert K
    for k in sorted(K):
        RR=[v for v in R if not v[8] or rat(v[10],v[8])==k]
        d= k[0]^2
        assert k[1]==1 and d in (0,1)
        cols=[]
        for i in range(3):
            for j in range(4):
                if j==3:continue
                if dot(cross(r4,s[j]^(6 if d and j==0 else 0)),1<<i):
                    cols.append((i,j))
        assert cols
        M=[]
        for a,b,N,h,H,g,E,L,Eg,S,F in RR:
            assert det(L,S)==d*det(L,g)
            assert xor((N>>i&1)*(h>>j&1) for i,j in cols)==0
            M.append([(H if j==3 else h>>j&1)*(N>>i&1) for i in range(3) for j in range(4)])
        r=rank_POLY(M)
        print('IIa-3 omega:',len(RR),'classes (C1,C2,Typ0,inaktiv):',
              tuple(sum(cond(v) for v in RR) for cond in
                    (lambda v:v[8] and v[6]==1,lambda v:v[8] and v[6]==2,
                     lambda v:not v[8] and bool(v[5]),lambda v:not v[5])),
              'rang Z4:',r,'relation (i,j):',cols)
        assert r==11

def iib():
    pool=collect(6)
    stats=Counter()
    for s in product(range(8),repeat=3):
        R=list(rows(pool,s)); K1,K2=pairs(R)
        assert not K1&K2
        assert K1<={(3,2)} and K2<={(3,1)}
        stats[(bool(K1),bool(K2))]+=1
    print('IIb rang-zero: 512 s-Tripel; lokale Verfuegbarkeit (C1,C2):',sorted(stats.items()))
    print('IIb rang-zero: kein gemeinsames kappa.')
    assert sum(stats.values())==512

if __name__=='__main__':
    check_cubics()
    iia()
    iib()

