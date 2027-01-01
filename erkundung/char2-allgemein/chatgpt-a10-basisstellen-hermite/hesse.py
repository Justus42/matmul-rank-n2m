#!/usr/bin/env python3
"""K0=1 control: Hesse pencil and one exact coupled Omega input."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import *

def Fhesse():
    # old coords (x,y,z)=(X1,X0,X2-X0), kappa=(x^3+y^3+z^3,xyz,0)
    return [[[3,0,-3,0,0,1],[0]*6,[0]*6],
            [[0,0,0,-1,0,0],[1,0,-1,0,0,0],[0]*6]]

def rows_one_line(F,a,b,p):
    va=[a[i]*a[j] for i,j in MON];vb=[b[i]*b[j] for i,j in MON]
    vab=[a[i]*b[j]+b[i]*a[j] for i,j in MON]
    eq=[]
    for i,Q in enumerate(F,1):
        for v,x,y in ((va,-a[i],0),(vab,-b[i],a[i]),(vb,0,b[i])):
            eq.append([dot(r,v,p) for r in Q]+[x,y])
    return rankker(eq,5,p)[1]

def theta(F,a,b,sol,p):
    h=sol[:3];x,y=sol[3:];n=cross(a,b,p)
    th=[(b[i]*x-dot(h,[dot(r,[b[k]*a[l] for k,l in MON],p) for r in Q],p))%p for i,Q in enumerate(F,1)]
    return [u*v%p for u in n for v in h]+th

def tensor(a,b,p):return [u*v%p for u in a for v in b]
def assess(F,p):
    non=[];normal=[];allrows=[]
    for a,b,n in rawbases(p):
        for sol in rows_one_line(F,a,b,p):
            row=theta(F,a,b,sol,p);allrows.append(row)
            if any(sol[:2]):
                # kernel direction h2 can be gauged out; here it is already absent.
                sol[2]=0
                assert n[0]!=0
                non.append((a,b,sol))
    nonr=[theta(F,a,b,sol,p) for a,b,sol in non]
    inds=[0,1,3,4,6,7,9,10]
    nr=rank([[r[i] for i in inds] for r in nonr],p)
    assert len(non)==nr==8
    print(f'F{p}: Hesse ordinary lines={len(non)}; quotient Theta rank={nr}; complete local ranks={rank([r[:9] for r in allrows],p)}/{rank(allrows,p)}')
    return non

def vecadd(a,b,p):return [(x+y)%p for x,y in zip(a,b)]
def lincomb(B,c,p):return [sum(x*y for x,y in zip(row,c))%p for row in zip(*B)]
def paired(F,p):
    non=assess(F,p)
    R=[]
    for a,b,sol in non:
        h=sol[:3];x,y=sol[3:]
        R.extend([tensor(a,h,p)+[x],tensor(b,h,p)+[-y%p]])
    _,K=rankker(list(map(list,zip(*R))),16,p)
    rng=Random(52025)
    for rep in range(1,10001):
        u=lincomb(K,[rng.randrange(p) for _ in K],p)
        v=lincomb(K,[rng.randrange(p) for _ in K],p)
        if any((u[2*i]*v[2*i+1]-u[2*i+1]*v[2*i])%p==0 for i in range(8)):continue
        dat=[]
        for i,(a,b,sol) in enumerate(non):
            A=lincomb([a,b],u[2*i:2*i+2],p);B=lincomb([a,b],v[2*i:2*i+2],p)
            x=(u[2*i]*sol[3]-u[2*i+1]*sol[4])%p
            y=(-v[2*i]*sol[3]+v[2*i+1]*sol[4])%p
            dat.append((A,B,sol[:3]+[x,y]))
        # kernel-only three pairs with a common linear relation and independent normals
        a1,b1,a2,b2=[tuple(rng.randrange(p) for _ in range(3)) for i in range(4)]
        extra=[(a1,b1),(a2,b2),(vecadd(a1,a2,p),vecadd(b1,b2,p))]
        if rank([cross(a,b,p) for a,b in extra],p)<3:continue
        dat.extend((a,b,[0,0,1,0,0]) for a,b in extra)
        if any(not any(a) for a,b,s in dat):continue
        pts=[norm(a,p) for a,b,s in dat]
        if len(set(pts))!=11:continue
        Pairs=[];N=[];T=[];Z=[];Joint=[]
        for a,b,sol in dat:
            h=sol[:3];x,y=sol[3:]
            # Check all binary coefficients, not only sampled parameter values.
            va=[a[i]*a[j] for i,j in MON];vb=[b[i]*b[j] for i,j in MON]
            vab=[a[i]*b[j]+b[i]*a[j] for i,j in MON]
            for i,Q in enumerate(F,1):
                assert dot(h,[dot(r,va,p) for r in Q],p)==a[i]*x%p
                assert dot(h,[dot(r,vab,p) for r in Q],p)==(b[i]*x-a[i]*y)%p
                assert dot(h,[dot(r,vb,p) for r in Q],p)==-b[i]*y%p
            q=tensor(a,h,p)+[x]; pp=[-r%p for r in tensor(b,h,p)]+[y]
            Pairs.append(q+pp)
            row=theta(F,a,b,sol,p);T.append(row);N.append(row[:9])
            z=tensor(a,q,p);l=[(u-v)%p for u,v in zip(tensor(b,q,p),tensor(a,pp,p))];nn=[-v%p for v in tensor(b,pp,p)]
            Z.append(z);Joint.append(z+l+nn)
        rr=(rank(Pairs,p),rank(N,p),rank(T,p),rank(Z,p),rank(Joint,p))
        assert rr[0]<=9 and rr[1:3]==(9,11)
        if rr[3]!=rr[4]: continue
        print(f'F{p}: coupled Hesse local input, trial {rep}, pair/normal/Theta/Z/joint ranks={rr}, 11 distinct a-points')
        print('Data (a,b,hxy):')
        for d in dat:print(tuple(map(tuple,d)))
        print('No Y decomposition or global Brent equations checked.')
        return
    raise AssertionError('no local witness in test budget')

if __name__=='__main__':
    F=Fhesse()
    assess(F,7)
    paired(F,13)
    assess(F,19)
    grid=[[[0]*6,[-1,0,0,0,0,1],[0]*6],[[1,0,0,-1,0,0],[0]*6,[0]*6]]
    print('F3: standard affine grid local ranks',local_full(grid,3))
