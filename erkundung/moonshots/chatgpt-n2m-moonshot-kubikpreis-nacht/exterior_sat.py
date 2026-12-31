#!/usr/bin/env python3
"""Saturation with known exterior relation and at least two obligatory path defects."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior_price import *
from satlocal import color,img_fixed
def main():
 H=Counter();examples={};surv=[]
 for line in open('exterior-support-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
    _,_,_,Hom,Part,_=exterior_data(R);assert not Hom and rank(Part)==6
    vs=vectors(m,Part)
    I=basis(img_fixed(m,F,P)+vs);j=len(I)
    sat_us=[u for u in us if 2*((9+2*(a+u))//3)-u-2==j]
    if not sat_us:
        surv.append((typ,price,a,us,maps));H[(tuple(us),'not saturated')]+=1;continue
    D=[color(m,F,P,I,c)for c in (1,2,3)]
    if None in D:k=('none',);rem=[]
    elif any(x[1] is None for x in D):k=('too big',tuple(x[0]for x in D));rem=sat_us
    else:
        k=(tuple(x[0]for x in D),tuple(tuple(sorted(x[1]))for x in D))
        rem=[]
        for u in sat_us:
            cap=(9+2*(a+u))//3
            if any(sum(h for h,e in T)+2>=j+u and sum(e for h,e in T)+2<=cap for T in itertools.product(*(x[1]for x in D))):rem.append(u)
    final=sorted(set(us)-set(sat_us)|set(rem))
    H[(tuple(us),tuple(sat_us),tuple(rem),k)]+=1
    examples.setdefault((tuple(us),tuple(sat_us),tuple(rem)),(maps,j,k))
    if final:surv.append((typ,price,a,final,maps))
 print('exterior saturation results', sorted(H.items(),key=str))
 print('examples',sorted(examples.items(),key=str))
 print('remaining',len(surv),'patterns',sorted(Counter(tuple(x[3])for x in surv).items()))
 with open('exterior-sat-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
