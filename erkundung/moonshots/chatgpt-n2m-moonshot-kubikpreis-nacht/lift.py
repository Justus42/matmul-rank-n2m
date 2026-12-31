#!/usr/bin/env python3
"""Joint Brent/cubic lift over all allowed left label fibers (no factor list selection)."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cubic_profile import *
from pilot import av
def cross_rows(g,u):
    return [g[(i+1)%3] if u==(i+2)%3 else g[(i+2)%3] if u==(i+1)%3 else 0 for i in range(3)]
def cross_val(a,v):
    return sum(x<<i for i,x in enumerate(cross_rows(v,a))) # unused
def allowed(a,H,m):
    l=[av(a,c) for c in (1,2)]
    eq=[]
    for g0,g1 in H:
        for k in range(4):
            for i in range(3):
                # sum l_j × G_j' rho_j'', j+j'+j''=k
                x=0
                for d,e,f in itertools.product(range(2),repeat=3):
                    if d+e+f!=k:continue
                    g=(g0,g1)[e]
                    for j in range(3):
                        if j==i or not ((l[d]>>j)&1):continue
                        x^=g[3-i-j]<<(f*m)
                eq.append(x)
    return ann(eq,2*m)
def slot(a,r,m):
    p,q=av(a,1),av(a,2)
    u,v=r&((1<<m)-1),r>>m
    linear=ten(p,u,m) ^ (ten(q,u,m)<<(3*m)) ^ (ten(p,v,m)<<(6*m)) ^ (ten(q,v,m)<<(9*m))
    coeff=[0]*4
    for i,(j,k) in enumerate(((0,1),(0,2),(1,2))):
        x,y=(p>>j)&1,(p>>k)&1
        z,w=(q>>j)&1,(q>>k)&1
        s=(x*w)^(y*z)
        c=[x*y*u,(x*y*v)^(s*u),(s*v)^(z*w*u),z*w*v]
        for d in range(4):coeff[d]^=c[d]<<(i*m)
    P=sum(x<<(3*m*d)for d,x in enumerate(coeff))
    return linear ^ (P<<(12*m))
def target(z,m):return (z<<(3*m)) ^ (z<<(6*m))
def liftdata(R,blocks,moving,extended=False):
    W,G,H=profile(R,blocks,moving);m=len(W)
    Y=[];O=[];n=12*m
    for a in range(1,64):
        v=[slot(a,r,m)for r in allowed(a,H,m)]
        if len(set(av(a,c)for c in (1,2,3)))==3:O+=v
        else:Y+=v
    Y=basis(Y);A=basis(Y+O)
    def split(S):
        # linear low-bit pivot basis with attached cubic coefficients
        J={};kern=[];mask=(1<<n)-1
        for v in S:
            while v&mask:
                i=(v&mask).bit_length()-1
                if i in J:v^=J[i]
                else:J[i]=v;break
            else:kern.append(v>>n)
        F=basis(kern)
        def residual(z):
            v=target(z,m)
            for i in sorted(J,reverse=True):
                if v>>i&1:v^=J[i]
            return v
        def solve(z):
            v=residual(z)
            return None if v&mask else reduce(v>>n,pivot(F))
        return F,solve,residual
    FA,SA,RA=split(A);FY,SY,RY=split(Y)
    L0=basis([sum(v<<(i*m)for i,v in enumerate(cross_rows(g,u))) for g in G for u in range(3)])
    # necessary dimension test for all output directions
    Z=ann(L0,3*m);PP=[SA(1<<j)for j in range(3*m)]
    assert None not in PP
    YA=[SY(z)for z in Z]
    if extended:
        Z0=[lin(Z,v)for v in kernel([RY(z)&((1<<n)-1)for z in Z])]
        return m,FA,PP,FY,[SY(z)for z in Z0],L0,Z0,len(Y),len(A)
    return m,FA,PP,FY,YA,L0,Z,len(Y),len(A)
def local_section(m,F,P):
    ans=[]
    for c in (1,2,3):
        F1=basis([peval(f,m,c)for f in F]);p=pivot(F1)
        R1=basis([reduce(peval(x,m,c),p)for x in P])
        ans.append((len(F1),len(R1),min_section(m,F1,R1)))
    return ans
def main():
    for R,mov in [(R1,2),(R2,3)]:
        m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,mov)
        print('model',mov,'lift dims Y,A',dy,da,'hom dims',len(F),len(FY),'price0 obstruction',sum(x is None for x in PY))
        print('sections',local_section(m,F,P))
        if None not in PY:print('Y-only sections',local_section(m,FY,PY))
if __name__=='__main__': main()
def batch():
    S=Counter();examples={}
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps)
        m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,moving)
        sec=local_section(m,F,P)
        localcost=sum((x[-1]+1)//2 for x in sec)
        zdata=(typ,price,len(F),len(FY),localcost)
        S[zdata]+=1;examples.setdefault(zdata,(maps,sec))
    print('lift hom and local costs',sorted(S.items()))
    print('examples',sorted(examples.items()))
if __name__=='__main__':batch()
