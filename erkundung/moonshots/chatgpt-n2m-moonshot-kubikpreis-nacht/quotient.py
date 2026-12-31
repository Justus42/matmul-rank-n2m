#!/usr/bin/env python3
"""The actual Ω quotient over all ordinary fibers; target hyperplane test."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lift import *
def split(S,n):
    J={};kern=[];mask=(1<<n)-1
    for v in S:
        while v&mask:
            i=(v&mask).bit_length()-1
            if i in J:v^=J[i]
            else:J[i]=v;break
        else:kern.append(v>>n)
    F=basis(kern)
    def residual(z):
        v=z
        for i in sorted(J,reverse=True):
            if v>>i&1:v^=J[i]
        return v
    def solve(z):
        v=residual(z)
        return None if v&mask else reduce(v>>n,pivot(F))
    return F,solve,residual
def qdata(R,blocks=6,moving=2):
    W,G,H=profile(R,blocks,moving);m=len(W);n=12*m;mask=(1<<n)-1
    Y=[];O={}
    for a in range(1,64):
        L=[slot(a,r,m)for r in allowed(a,H,m)]
        if len(set(av(a,c)for c in (1,2,3)))==3:O[a]=L
        else:Y+=L
    Y=basis(Y);y=pivot([v&mask for v in Y])
    T=basis([reduce(target(1<<j,m),y)for j in range(3*m)])
    p=pivot(T);Oo={a:[reduce(reduce(v&mask,y),p)for v in L]for a,L in O.items()}
    qq=basis(sum(Oo.values(),[]));assert len(qq)==1
    # allowed Ω products whose ordinary projection belongs to the target
    Ozero={a:[lin(O[a],v)for v in kernel(L)]for a,L in Oo.items()}
    A=basis(Y+sum(Ozero.values(),[]))
    FA,SA,RA=split(A,n)
    P=[SA(target(1<<i,m))for i in range(3*m)]
    return m,FA,P,len(Y),len(A),len(T),(Y,O,Oo)
def main():
 H=Counter();examples={}
 for line in open('spectrum-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,dy,da,dt,_=qdata(R)
    if None in P:k=('fails linear',)
    else:
        loc=local_section(m,F,P)
        from joint import fixed
        j=fixed(m,F,P)[-1]
        k=(len(F),tuple(x[-1] for x in loc),j)
    H[(tuple(us),k)]+=1
    examples.setdefault((tuple(us),k),maps)
 print('target-only quotient stats',sorted(H.items(),key=str))
 print('examples',sorted(examples.items(),key=str))
if __name__=='__main__':main()
