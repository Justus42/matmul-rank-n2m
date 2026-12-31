#!/usr/bin/env python3
"""Joint image rank, direct-sum defect and cubic-price coupling."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lift import *
def jval(f,m):
    return sum(peval(f,m,c)<<(3*m*(c-1))for c in (1,2,3))
def jrows(a,m):
    r=[arows((a>>(3*m*c))&((1<<(3*m))-1),m)for c in range(3)]
    return [sum(r[c][i]<<(3*m*c)for c in range(3))for i in range(3)]
def fixed(m,F,P):
    J=basis([jval(f,m)for f in F]);p=pivot(J)
    Rq=basis([reduce(jval(x,m),p)for x in P])
    K=ann(sum([jrows(h,m)for h in J],[]),9*m)
    rw=[v for x in Rq for v in jrows(x,m)]
    rk=rank([sum(((r&k).bit_count()%2)<<j for j,k in enumerate(K))for r in rw])
    return len(J),len(Rq),rk
def main():
    H=Counter()
    for R,mov in [(R1,2),(R2,3)]:
        m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,mov)
        print('model',mov,'joint fixed rank',fixed(m,F,P))
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,moving)
        H[(typ,price,*fixed(m,F,P))]+=1
    print('joint ranks',sorted(H.items()))
if __name__=='__main__':main()
def contracted_joint(m,F,P):
    from contract import pivot8,red8,contract
    def jct(f):
        return sum(contract(peval(f,m,c),m)<<(9*m*(c-1))for c in (1,2,3))
    p=pivot8([jct(f)for f in F])
    return len(pivot8([red8(jct(x),p)for x in P]))
def combined():
    from contract import track
    C=Counter();S=Counter();passed=[]
    for line in open('h2-input.txt'):
        typ,r,price,*maps=line.split();price=int(price);maps=list(map(int,maps));moving=2 if typ=='lin' else 3
        R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,moving)
        Rj=fixed(m,F,P)[-1];Rc=contracted_joint(m,F,P)
        localcost=sum(x[-1]for x in track(m,F,P))
        for a in ((3,4) if price==0 else (4,)):
            valid=[]
            for u in range(a+1):
                cap=(9+2*(a+u))//3
                if localcost<=cap and u+Rj<=2*cap and (u+2)//3+Rc<=cap:valid.append(u)
            valid2=tuple(u for u in valid if u<=2)
            C[(typ,price,a,tuple(valid))]+=1
            S[(typ,price,a,'passes' if valid else 'excluded')]+=1
            S[(typ,price,a,'passes u<=2' if valid2 else 'excluded u<=2')]+=1
            if valid:passed.append((typ,price,a,valid,maps))
    print('combined necessary u-patterns',sorted(C.items()))
    print('combined exclusions',sorted(S.items()))
    with open('joint-survivors.txt','w')as f:
        for x in passed:print(*x,file=f)
if __name__=='__main__':combined()
