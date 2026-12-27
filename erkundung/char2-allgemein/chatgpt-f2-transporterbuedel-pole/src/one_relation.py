"""Universal two-pole bundle with one relation on Hbar (Qm and R3h)."""
from linear import *
from pencils import quo,pairs
from bundle14 import prod,Y,z,tx,checkpoly
from collections import Counter
import json,sys
p,q=1,2
Om=[(a,q,2) for a in range(1,8) if a!=q]+[(p,b,1) for b in range(1,8) if b!=p]+[(p,q,3)]
def solve(rows,vals):
    return next((x for x in range(32) if all(dot(x,r)==v for r,v in zip(rows,vals))),None)
def base(R):
    V=[0]+[lincomb(R,a) for a in range(1,8)]
    Y0=[];O0=[]
    for a in range(1,8):
        for l in ker([V[a]],5):
            for k in (1,2):
                for x0,x1 in ((tx(a,l),0),(0,tx(a,l))):Y0.append(Y(a,k,x0,x1))
        for b in range(1,8):
            if a!=b:
                for l in ker([V[a],V[b]],5):O0.append(prod(a,b,tx(a,l),tx(b,l)))
    B=basis(Y0+O0)
    Z=[]
    for d in (0,1):
        T=sum(x<<(5*i) for i,x in enumerate(R))|(d<<15)
        Z.append(basis(red(z(a,x),B) for a in (1,2,4) for x in ker([T],16)))
    return B,Z,V
def loc(V,f,g,d,a,b,r):
    if r==2:
        L=solve([V[a],V[q]],[dot(V[p],f),d^dot(V[a],g)])
        if L is None:return
        return tx(a,L)^tx(p,f),tx(q,L)^tx(a,g)^(1<<15)
    if r==1:
        L=solve([V[p],V[b]],[d^dot(V[b],f),dot(V[q],g)])
        if L is None:return
        return tx(b,f)^tx(p,L)^(1<<15),tx(b,L)^tx(q,g)
    L=solve([V[p],V[q]],[d^dot(V[p^q],f),d^dot(V[p^q],g)])
    if L is None:return
    return tx(p^q,f)^tx(p,L)^(1<<15),tx(p^q,g)^tx(q,L)^(1<<15)
def locY(V,f,g,d,a):
    if a==p:
        A=solve([V[p]],[d]);B=solve([V[p]],[dot(V[q],g)])
        if A is None or B is None:return
        return tx(p,A)^(1<<15),tx(p,B)^tx(q,g)
    A=solve([V[q]],[dot(V[p],f)]);B=solve([V[q]],[d])
    if A is None or B is None:return
    return tx(q,A)^tx(p,f),tx(q,B)^(1<<15)
def gen():
    Ks=[K for K in subspaces(3) if len(K)<=2]
    gs=[[1,2,5],[1,2,6],[2,1,4]]
    seen=set()
    for K in Ks:
        if K in seen:continue
        O={K};stack=[K]
        while stack:
            a=stack.pop()
            for g in gs:
                b=basis(lincomb(g,k) for k in a)
                if b not in O:O.add(b);stack.append(b)
        seen|=O
        R=quo(3,K);yield R,3-len(K)
def run(out):
    hist=Counter();keep=[]
    for i,(R,l) in enumerate(gen()):
      B,Z,V=base(R)
      for f,g in pairs(l):
        for d in (0,1):
            ar=dot(V[p],f);br=dot(V[q],g)
            kh=15 if ar or br or d else 14
            X=[];ind=[]
            for j,t in enumerate(Om):
                v=loc(V,f,g,d,*t)
                if v is not None:
                    checkpoly(f,g,t,*v);X.append(red(prod(t[0],t[1],*v),B));ind.append(j)
            LY=[]
            for a in (p,q):
                v=locY(V,f,g,d,a)
                if v is not None:
                    LY.append(a)
                    for k in (1,2):X.append(red(Y(a,k,*v),B))
            P=basis(X);miss=rk(red(x,P) for x in Z[d])
            hist[kh,l,miss]+=1
            if not miss:keep.append(dict(i=i,l=l,R=R,f=f,g=g,d=d,kh=kh,inds=ind,LY=LY))
    print("counts",sorted(hist.items()))
    print("kept",len(keep),Counter(x['kh'] for x in keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":run(sys.argv[1])
