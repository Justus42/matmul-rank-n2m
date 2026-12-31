#!/usr/bin/env python3
"""Exterior rank-three relation + exact one-color spectra + explicit sigma3 budget."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior_price import *
from spectrum import spectrum
def main():
 H=Counter();examples={};surv=[]
 for line in open('exterior-support-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
    _,_,_,Hom,Part,_=exterior_data(R);assert not Hom and rank(Part)==6
    vs=vectors(m,Part)
    assert all(rank([(v>>(3*m*i))&((1<<(3*m))-1)for i in range(3)])==3 for v in vs)
    j,bi=constrained(m,F,P,vs);jct=contracted(m,F,P,vs)
    sp=[spectrum(m,F,P,c)for c in (1,2,3)];rem=[]
    need=[]
    for c,v in zip((1,2,3),vs):
        J=basis([peval(f,m,c)for f in F]);p=pivot(J)
        R0=basis(trans([reduce(peval(x,m,c),p)for x in P],3*m))
        V=[(v>>(3*m*i))&((1<<(3*m))-1)for i in range(3)]
        need.append(rank(R0+V)-len(R0)>len(J))
    assert sum(need)==2
    for u in us:
        cap=(9+2*(a+u))//3
        for T in itertools.product(*sp):
            hs=sum(h for h,e in T);es=sum(e for h,e in T)
            eta=[int(h<5 or q) for (h,e),q in zip(T,need)]
            mins=sum(eta)
            J=max(j,max(h+z for (h,e),z in zip(T,eta)))
            if es+mins>cap:continue
            for sig in range(mins,cap-es+1):
                if u+J<=hs+sig and (u+2)//3+jct<=cap:
                    rem.append(u);break
            else:continue
            break
    H[(tuple(us),tuple(rem))]+=1;examples.setdefault((tuple(us),tuple(rem)),(maps,j,jct,tuple(sorted(x)for x in sp)))
    if rem:surv.append((typ,price,a,rem,maps))
 print('exterior max rank results',sorted(H.items()))
 print('examples',sorted(examples.items()))
 with open('exterior-final-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
