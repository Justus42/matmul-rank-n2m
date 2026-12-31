#!/usr/bin/env python3
"""Exterior rank-three relation + exact one-color spectra + explicit sigma3 budget."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior_price import *
from spectrum import spectrum
def main():
 H=Counter();examples={};surv=[]
 for line in open('exterior-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
    _,_,_,Hom,Part,_=exterior_data(R);assert not Hom and rank(Part)==6
    vs=vectors(m,Part)
    assert all(rank([(v>>(3*m*i))&((1<<(3*m))-1)for i in range(3)])==3 for v in vs)
    j,bi=constrained(m,F,P,vs);jct=contracted(m,F,P,vs)
    sp=[spectrum(m,F,P,c)for c in (1,2,3)];rem=[]
    for u in us:
        cap=(9+2*(a+u))//3
        for T in itertools.product(*sp):
            hs=sum(h for h,e in T);es=sum(e for h,e in T)
            mins=sum(h<5 for h,e in T)
            if es+mins>cap:continue
            for sig in range(mins,cap-es+1):
                if u+j<=hs+sig and (u+2)//3+jct<=cap:
                    rem.append(u);break
            else:continue
            break
    H[(tuple(us),tuple(rem))]+=1;examples.setdefault((tuple(us),tuple(rem)),(maps,j,jct,tuple(sorted(x)for x in sp)))
    if rem:surv.append((typ,price,a,rem,maps))
 print('exterior spectrum results',sorted(H.items()))
 print('examples',sorted(examples.items()))
 with open('exterior-spectrum-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
