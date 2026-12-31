#!/usr/bin/env python3
"""Known Omega output space from exact OQ price; projected inner relation costs."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from satlocal import img_fixed
from joint import *
from night import cap as intersect
def fixed_images(m,F,P):
    from satlocal import cmatrix
    out=[]
    for c in (1,2,3):
        J=basis([peval(f,m,c)for f in F]);p=pivot(J)
        R0=[reduce(peval(x,m,c),p)for x in P]
        K=ann(sum([arows(h,m)for h in J],[]),3*m)
        C=cmatrix(R0,m)
        out.append(basis([lin(C,v)for v in K]))
    return out
def data(R,a,price):
    m,F,P,FY,PY,L0,Z0,dy,da=liftdata(R,6,2,extended=True)
    # This argument applies if ordinary OQ price consumes all allowed extra outputs.
    assert 3*m-len(L0)-len(Z0)==price and a==3+price
    L=ann(Z0,3*m);W=[x<<(3*m*i)for i in range(3)for x in L]
    I=fixed_images(m,F,P);I0=[intersect(U,W)for U in I]
    # rank of the projected P_c from actual Y-only lifted scalar evaluations
    hproj=[t[-1]for t in local_section(m,FY,PY)]
    assert None not in hproj
    b=rank(sum(I0,[]))+sum(hproj)
    joint=fixed(m,F,P)[-1]
    return (joint,b,tuple(hproj),tuple(map(len,I0)))
def main():
 H=Counter();E=Counter()
 for line in open('joint-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);price=int(price);us=literal_eval(us);maps=literal_eval(maps)
    if a!=3+price:continue
    R=maps_rel(maps);j,b,p,i=data(R,a,price)
    H[(j,b,p,i)]+=1
    rem=[u for u in us if u+b<=2*((9+2*(a+u))//3)]
    E[(tuple(us),tuple(rem))]+=1
 print('Omega projected prices',sorted(H.items()))
 print('Omega projected exclusion',sorted(E.items()))
if __name__=='__main__':main()
