#!/usr/bin/env python3
"""Actual AB-span exterior relation controls, independent of profile registers."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lift import slot,target
from pilot import komega,brent,bp,av,load
from basics import *
def controls(T,m):
 brent(T,m);n=12*m;mask=(1<<n)-1
 V=[slot(a,bp(b,m,1)^(bp(b,m,2)<<m),m)&mask for a,b,w in T]
 assert rank(V)==len(T)
 O=komega(T);Y=[v for j,v in enumerate(V)if j not in O];Yp=pivot(Y)
 P0=[reduce(target(1<<j,m),Yp)for j in range(3*m)]
 assert all(not reduce(target(1<<j,m),pivot(V))for j in range(3*m))
 tp=pivot(P0)
 ext=[reduce(reduce(v,Yp),tp)for v in V]
 ep=basis(ext)
 U=kernel([T[j][2]for j in O])
 assert len(ep)==len(U)
 coeffs=[coords(ep,v)for v in ext]
 for s in range(len(ep)):
    e=sum(((v>>s)&1)<<i for i,v in enumerate(coeffs))
    assert not lin([w for a,b,w in T],e)
    assert all(not(e>>j&1)for j in range(len(T))if j not in O)
    rows=[lin([w for a,b,w in T],e&sum(((a>>i)&1)<<j for j,(a,b,w) in enumerate(T)))for i in range(6)]
    # Obtain same output values from ordinary AB basis coefficients of each target.
    M=[]
    for z in range(3*m):
        x=coords(V,target(1<<z,m));assert x is not None
        M.append(lin([a if e>>j&1 else 0 for j,(a,b,w) in enumerate(T)],x))
    assert rows==trans(M,6)
    print('exterior relation weight',e.bit_count(),'moment rank',rank(rows))
 return len(O),len(U),len(ep)
def main():
 for n in NAMES:print(n,controls(load(n),16))
 T=load('s0');a,b,w=T[61];a1=27;a2=a^a1
 print('A-split',controls(T[:61]+[(a1,b,w),(a2,b,w)]+T[62:],16))
if __name__=='__main__':main()
