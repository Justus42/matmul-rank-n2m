"""Two-pole bundle in common right rank 14, conservative pure bound 22."""
from linear import *
from collections import Counter
import json,sys
p,q=1,2
Om=[(a,q,2) for a in range(1,8) if a!=q]+[(p,b,1) for b in range(1,8) if b!=p]+[(p,q,3)]
def prod(a,b,x0,x1):
    B=x1|(x0<<16);return sum(B<<(32*i) for i in range(6) if (a|(b<<3))>>i&1)
def Y(p,k,x0,x1):return prod(p if k&1 else 0,p if k&2 else 0,x0,x1)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def tx(p,l):return pt(p,l,5)
def pmul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
    return v
def pdiv(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        d=a.bit_length()-b.bit_length();q^=1<<d;a^=b<<d
    return q,a
def pgcd(a,b):
    while b:a,b=b,pdiv(a,b)[1]
    return a
def binroots(a):
    if not a:return False
    for b in (2,3):
        while pdiv(a,b)[1]==0:a=pdiv(a,b)[0]
    return a==1
def det(A):
    if not A:return 1
    y=0
    for i,x in enumerate(A[0]):
        if x:y^=pmul(x,det([r[:i]+r[i+1:] for r in A[1:]]))
    return y
def relation(R,S,f,g,d):
    ar=dot(R[0],f);br=dot(R[1],g)
    as_=dot(S[0],f);bs=dot(S[1],g)
    a=ar|((d&1)<<1)|(br<<2)
    b=as_|((d>>1)<<1)|(bs<<2)
    if not (a|b):return (False,False,0)
    gg=pgcd(a,b)
    aa=pdiv(a,gg)[0];bb=pdiv(b,gg)[0]
    P=[[(bb if R[i]>>j&1 else 0)^(aa if S[i]>>j&1 else 0) for j in range(5)] for i in range(3)]
    ddd=0
    for J in combinations(range(5),3):
        ddd=pgcd(ddd,det([[x[j] for j in J] for x in P]))
        if ddd==1:break
    return bool(ddd),binroots(gg) and binroots(ddd),max(aa.bit_length(),bb.bit_length())-1
def solve(rows,vals):
    # each label system has at most 5 dimensions
    return next((x for x in range(32) if all(dot(x,r)==v for r,v in zip(rows,vals))),None)
def base(R,S):
    Y0=[];O0=[]
    V=[()]+[(lincomb(R,a),lincomb(S,a)) for a in range(1,8)]
    for a in range(1,8):
        for l in ker(V[a],5):
            for k in (1,2):
                for x0,x1 in ((tx(a,l),0),(0,tx(a,l))):Y0.append(Y(a,k,x0,x1))
        for b in range(1,8):
            if a==b:continue
            for l in ker((*V[a],*V[b]),5):O0.append(prod(a,b,tx(a,l),tx(b,l)))
    B=basis(Y0+O0)
    Z=[]
    for d in range(4):
        T=[sum(x<<(5*i) for i,x in enumerate(R))|((d&1)<<15),sum(x<<(5*i) for i,x in enumerate(S))|((d>>1)<<15)]
        Z.append(basis(red(z(a,x),B) for a in (1,2,4) for x in ker(T,16)))
    return B,Z,V
def loc(V,f,g,d,a,b,r):
    dr=[d&1,d>>1]
    if r==2:
        # active r=z, A1=q
        vals=[dot(x,f) for x in V[p]]+[dr[i]^dot(x,g) for i,x in enumerate(V[a])]
        L=solve((*V[a],*V[q]),vals)
        if L is None:return
        return tx(a,L)^tx(p,f),tx(q,L)^tx(a,g)^(1<<15)
    if r==1:
        vals=[dr[i]^dot(x,f) for i,x in enumerate(V[b])]+[dot(x,g) for x in V[q]]
        L=solve((*V[p],*V[b]),vals)
        if L is None:return
        return tx(b,f)^tx(p,L)^(1<<15),tx(b,L)^tx(q,g)
    vals=[dr[i]^dot(x,f) for i,x in enumerate(V[p^q])]+[dr[i]^dot(x,g) for i,x in enumerate(V[p^q])]
    L=solve((*V[p],*V[q]),vals)
    if L is None:return
    return tx(p^q,f)^tx(p,L)^(1<<15),tx(p^q,g)^tx(q,L)^(1<<15)
def locY(V,f,g,d,a):
    dr=[d&1,d>>1]
    if a==p:
        A=solve(V[p],dr);B=solve(V[p],[dot(x,g) for x in V[q]])
        if A is None or B is None:return
        return tx(p,A)^(1<<15),tx(p,B)^tx(q,g)
    A=solve(V[q],[dot(x,f) for x in V[p]]);B=solve(V[q],dr)
    if A is None or B is None:return
    return tx(q,A)^tx(p,f),tx(q,B)^(1<<15)
def checkpoly(f,g,A,x0,x1):
    a,b,r=A;s0=x0>>15;s1=x1>>15
    for lab in range(5):
        e0=sum(((x0>>(5*i+lab))&1)<<i for i in range(3))
        e1=sum(((x1>>(5*i+lab))&1)<<i for i in range(3))
        P=p if f>>lab&1 else 0;Q=q if g>>lab&1 else 0
        coef=[P*s0,e0^P*s1,e1^Q*s0,Q*s1]
        c=[0]*5
        for j,x in enumerate(coef):
            c[j]^=cross(a,x);c[j+1]^=cross(b,x)
        assert not any(c)
def run(inp,out):
    hist=Counter();prev=None;keep=[];byB=Counter();byQ=Counter()
    for line in open(inp):
        i,Bprice,*a=map(int,line.split());R=a[:3];S=a[3:6];f,g=a[6:]
        if i!=prev:
            B,Z,V=base(R,S);prev=i
        for d in range(4):
            hist["all"]+=1
            r,spec,deg=relation(R,S,f,g,d)
            if not r:hist["generic-fold"]+=1;continue
            hist["generic"]+=1
            if not spec:hist["nonbinary-fold"]+=1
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
            hist["miss",miss,spec]+=1
            if not miss:
                hist["keep",spec]+=1;byB[Bprice,spec]+=1;byQ[i,spec]+=1
                keep.append(dict(i=i,B=Bprice,R=R,S=S,f=f,g=g,d=d,spec=spec,deg=deg,inds=ind,LY=LY))
    print("counts",sorted(hist.items(),key=str))
    print("B",sorted(byB.items()),"Q",sorted(byQ.items()))
    print("kept",len(keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":run(*sys.argv[1:])
