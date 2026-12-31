#!/usr/bin/env python3
"""Joint-image saturation at the exact forced rank, eliminates unrestricted output-map variables."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from joint import *
def jmatrix(F,m):
    rows=[0]*(9*m)
    for z,a in enumerate(F):
        for i,r in enumerate(jrows(a,m)):
            rows[3*m*i+z]=r
    return trans(rows,9*m)
def sat(m,F,P):
    J=basis([jval(f,m)for f in F]);pj=pivot(J)
    P0=[reduce(jval(x,m),pj)for x in P]
    K=ann(sum([jrows(h,m)for h in J],[]),9*m)
    C0=jmatrix(P0,m)
    I=basis([lin(C0,v)for v in K]);piv=pivot(I)
    # flatten residual output columns, reduction mod forced image I.
    def flatten(C):return sum(reduce(x,piv)<<(9*m*j)for j,x in enumerate(C))
    # form exact affine linear system, one coefficient per homogeneous map and each output coordinate
    V=[]
    for z in range(3*m):
      for f in J:
        rr=jrows(f,m)
        rows=[0]*(9*m)
        for i,r in enumerate(rr):rows[3*m*i+z]=r
        V.append(flatten(trans(rows,9*m)))
    base=coords(V,flatten(C0))
    if base is None:return len(I),None
    def decomp(v):
        return [lin(J,(v>>(len(J)*z))&((1<<len(J))-1))for z in range(3*m)]
    B=[x^y for x,y in zip(P0,decomp(base))];C=jmatrix(B,m)
    assert all(not reduce(x,piv)for x in C)
    Ksol=kernel(V)
    mats=[C]+[jmatrix(decomp(v),m)for v in Ksol]
    maxima=[basis([x for S in mats for x in S[3*m*c:3*m*(c+1)]])for c in range(3)]
    rmax=list(map(len,maxima)); hmax=sum(rmax)
    hactual=[rank(C[3*m*c:3*m*(c+1)])for c in range(3)]
    assert rank(sum(maxima,[]))==len(I)
    if len(Ksol)<=16:
        H=Counter();Witness={}
        for v in range(1<<len(Ksol)):
            # matrix perturbations are linear in the homogeneous solution
            ds=[lin([S[j] for S in mats[1:]],v)^C[j] for j in range(len(C))]
            hs=tuple(rank(ds[3*m*c:3*m*(c+1)])for c in range(3))
            H[hs]+=1;Witness.setdefault(hs,v)
        print('saturation complete rank triples',sorted(H.items()))
        feasible=[]
        for u in (2,4):
            cap=(9+2*(4+u))//3
            hits=[(hs,n)for hs,n in H.items()if sum((h+1)//2 for h in hs)<=cap and sum(hs)-len(I)>=u]
            print('a=4,u=',u,'rank triple feasibility',hits)
    return len(I),(len(J),len(Ksol),hactual,rmax,hmax-len(I))
def main():
 for line in open('h2-input.txt'):
    typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
    if price or typ!='lin':continue
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,moving)
    print(maps,sat(m,F,P))
if __name__=='__main__':main()
