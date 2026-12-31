#!/usr/bin/env python3
"""A stronger Frobenius price: generic left contraction of alternating color pencil."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lift import *
# GF(8) via x^3+x+1. Encode vector as 3-bit lanes.
def mul(x,y):
    z=0
    while y:
        if y&1:z^=x
        x<<=1
        if x&8:x^=11
        y>>=1
    return z
tab=[[mul(x,y)for y in range(8)]for x in range(8)]
inv=[0]+[next(y for y in range(1,8)if tab[x][y]==1)for x in range(1,8)]
def scale(v,s):
    z=0
    while v:
        j=(v.bit_length()-1)//3;a=(v>>(3*j))&7
        z^=tab[a][s]<<(3*j);v^=a<<(3*j)
    return z
def pivot8(vs):
    P={}
    for v in vs:
        while v:
            j=(v.bit_length()-1)//3
            a=(v>>(3*j))&7
            if j in P:v^=scale(P[j],a)
            else:P[j]=scale(v,inv[a]);break
    return P
def red8(v,P):
    for j in sorted(P,reverse=True):
        a=(v>>(3*j))&7
        if a:v^=scale(P[j],a)
    return v
def contract(a,m,lam=(1,2,4)):
    # row after contracting three block rows with lam
    v=0
    for s,r in zip(lam,arows(a,m)):
        while r:
            j=(r&-r).bit_length()-1;r&=r-1;v^=s<<(3*j)
    return v
def cheap(m,F,Rq):
    p=pivot8([contract(a,m)for a in F])
    return len(pivot8([red8(contract(a,m),p)for a in Rq]))
def exact(m,F,Rq):
    cs=[[contract(r^h,m)for h in span(F)]for r in Rq]
    return min(len(pivot8(rows))for rows in itertools.product(*cs))
def track(m,F,P):
    result=[]
    for c in (1,2,3):
        F1=basis([peval(f,m,c)for f in F]);p=pivot(F1)
        R1=basis([reduce(peval(x,m,c),p)for x in P])
        s=cheap(m,F1,R1);q=exact(m,F1,R1)
        sr=min_section(m,F1,R1)
        assert s<=q
        result.append((s,q,(sr+1)//2,max(q,(sr+1)//2)))
    return result
def main():
    H=Counter();K=Counter();ex=Counter();examples={}
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,moving)
        cc=track(m,F,P);cost=sum(x[-1]for x in cc)
        H[(typ,price,cost)]+=1
        K[(typ,price,sum(x[0]for x in cc),sum(x[1]for x in cc),sum(x[2]for x in cc))]+=1
        examples.setdefault((typ,price,cost),(maps,cc))
        for a in ((3,4) if price==0 else (4,)):
            cap=(9+4*a)//3;cap2=(9+2*(a+2))//3
            ex[(a,typ,price,'passes' if cost<=cap else 'excluded')]+=1
            ex[(a,typ,price,'passes u<=2' if cost<=cap2 else 'excluded u<=2')]+=1
    print('costs',sorted(H.items()))
    print('cheap/exact/section',sorted(K.items()))
    print('excluded',sorted(ex.items()))
    print('examples',sorted(examples.items()))
if __name__=='__main__':main()
