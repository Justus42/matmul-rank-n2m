#!/usr/bin/env python3
"""Actual Brent input and independent bounds; known false transporters as controls."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cubic_controls import maps_deg1,pencil,brent,av,bp,data,komega
from lift import allowed,slot,target
from contract import pivot8,contract
from joint import jval
from basics import *
def controls(T,m,checklift=True):
    brent(T,m);M,h,_,_=pencil(T,m)
    Mv=[M[0],M[3],[a^b^c^d for a,b,c,d in zip(*M)]]
    # reconstruct the scalar cubic coefficients from direct Brent, and the lift from every slot
    scalar=[]
    for z in range(3*m):
        x=0
        for d in range(4):
            for p,(a,b) in enumerate(((0,1),(0,2),(1,2))):
                for i in range(m):
                    v=(M[d][a*m+i]>>(b*3*m+z))&1
                    x^=v<<((3*d+p)*m+i)
        scalar.append(x)
    if checklift:
        H=maps_deg1(T,m)
        S=[]
        for a,b,w in T:
            r=bp(b,m,1)^(bp(b,m,2)<<m)
            assert not reduce(r,pivot(allowed(a,H,m)))
            S.append(slot(a,r,m))
        for z in range(3*m):
            f=lin(S,sum(((w>>z)&1)<<i for i,(a,b,w) in enumerate(T)))
            assert f==target(1<<z,m)^(scalar[z]<<(12*m))
    # derive h_c and common contractions using independent slot polynomial code.
    from cubic_profile import peval
    ct=[len(pivot8([contract(peval(x,m,c),m)for x in scalar]))for c in (1,2,3)]
    joint=rank(sum(Mv,[]))
    jointct=len(pivot8([sum(contract(peval(x,m,c),m)<<(9*m*(c-1))for c in (1,2,3))for x in scalar]))
    D=[data(T,m,c)[0]for c in (1,2,3)]
    eps=[x['eps']for x in D];sig=[x['K']-x['d']-x['eps']for x in D]
    assert all(v<=e for v,e in zip(ct,eps))
    O=komega(T);u=len(O)-rank([T[j][2]for j in O])
    AC=rank([ten(a,w,3*m)for a,b,w in T])==len(T)
    if AC:
        assert u+joint<=sum(h)+sum(sig)
        assert (u+2)//3+jointct<=sum(eps)+sum(sig)
    return AC,u,tuple(h),tuple(ct),joint,jointct,tuple(eps),tuple(sig)
def main():
 for n in NAMES:
    print(n,controls(load(n),16))
 T=load('s0');a,b,w=T[61];a1=27;a2=a^a1
 print('A-split',controls(T[:61]+[(a1,b,w),(a2,b,w)]+T[62:],16))
 J=json.load(open('zeuge-verdreht.json'))
 def mask(M):return sum(v<<i for i,v in enumerate(sum(M,[])))
 T=[tuple(mask(t[k]) for k in ('u','v','w')) for t in J['products']]
 print('Opus twisted 85er',controls(T,17))
 # Several valid but nonminimal decompositions with positive u, where AC independence remains.
 T=load('s0');found=0;hist=Counter()
 for i,(a,b,w) in enumerate(T):
    if found>=24:break
    for a1 in range(1,64):
        if a1==a:continue
        S=T[:i]+[(a1,b,w),(a^a1,b,w)]+T[i+1:]
        O=komega(S);u=len(O)-rank([S[j][2]for j in O])
        if not u or rank([ten(x,z,48)for x,y,z in S])!=80:continue
        x=controls(S,16,False);hist[(x[1],x[2],x[4])]+=1;found+=1;break
 print('positive-u A-splits with AC independence',found,sorted(hist.items()))
 assert found>0
if __name__=='__main__':main()
