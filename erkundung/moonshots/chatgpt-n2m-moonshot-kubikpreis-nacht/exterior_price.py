#!/usr/bin/env python3
"""The actual exterior relation supplies exact three output vectors, strengthening coupled prices."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior import *
from satlocal import img_fixed
from omegalift import fixed_images
from night import cap as intersect
from joint import contracted_joint
from contract import pivot8,red8,scale
def vectors(m,Part):
    eu=trans(Part,6) # slot A is row-major interleaved by inner color
    vs=[sum(eu[2*i+c]<<(3*m*i) for i in range(3)) for c in (0,1)]
    return vs+[vs[0]^vs[1]]
def constrained(m,F,P,vs):
    # individual fixed images and global fixed image
    I=fixed_images(m,F,P)
    J=img_fixed(m,F,P)
    b=rank(J+vs)
    bi=tuple(rank(S+[v]) for S,v in zip(I,vs))
    return b,bi
def contracted(m,F,P,vs):
    from joint import jval
    from contract import contract
    def jct(f):
        return sum(contract(peval(f,m,c),m)<<(9*m*(c-1))for c in (1,2,3))
    hom=[jct(f) for f in F]
    # lower bound on H_lam + span contracted relation images from augmented matrix:
    # add two fixed columns -> rows indexed output scalar coord append contracted v1,v2 values
    def emb(x):
        z=0
        while x:
            j=(x&-x).bit_length()-1;x&=x-1;z^=1<<(3*j)
        return z
    # contraction coefficients 1,alpha,alpha² in lanes
    V=[]
    for v in vs[:2]:
        V.append(scale(emb(v&((1<<(3*m))-1)),1)^scale(emb((v>>(3*m))&((1<<(3*m))-1)),2)^scale(emb(v>>(6*m)),4))
    P1=[]
    for z,x in enumerate(P):
        val=jct(x)
        for i,v in enumerate(V):
            val|=((v>>(3*z))&7)<<(27*m+3*i)
        P1.append(val)
    p=pivot8(hom)
    return len(pivot8([red8(x,p)for x in P1]))
def main():
 H=Counter();E=Counter();examples={};surv=[]
 for line in open('spectrum-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L0,Z0,dy,da=liftdata(R,6,2,extended=True)
    _,_,_,Hom,Part,_=exterior_data(R);assert not Hom and rank(Part)==6
    vs=vectors(m,Part)
    L=ann(Z0,3*m);W=[x<<(3*m*i)for i in range(3)for x in L];assert all(not reduce(v,pivot(W))for v in vs)
    j,bi=constrained(m,F,P,vs);jct=contracted(m,F,P,vs)
    rem=[]
    for u in us:
        if u==0:continue # exterior relation exists
        cap=(9+2*(a+u))//3
        if u+j<=2*cap and (u+2)//3+jct<=cap:rem.append(u)
    H[(j,jct,bi)]+=1;E[(tuple(us),tuple(rem))]+=1
    examples.setdefault((tuple(us),tuple(rem)),(maps,j,jct,bi))
    if rem:surv.append((typ,price,a,rem,maps))
 print('exterior augmented ranks',sorted(H.items()))
 print('exterior exclusions',sorted(E.items()))
 print('examples',sorted(examples.items()))
 with open('exterior-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
