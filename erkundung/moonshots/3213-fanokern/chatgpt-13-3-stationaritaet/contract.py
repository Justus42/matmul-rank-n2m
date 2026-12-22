from itertools import product
from collections import Counter
import json,sys
def dot(a,b):return (a&b).bit_count()%2
def rk(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()
            if j in p:x^=p[j]
            else:p[j]=x;break
    return len(p)
def basis_coords(vs):
    p={};out=[];r=0
    for v in vs:
        m=0
        while v:
            j=v.bit_length()
            if j in p:
                w,b=p[j];v^=w;m^=b
            else:
                r+=1;p[j]=(v,m^(1<<(r-1)));m=1<<(r-1);break
        out.append(m)
    return r,out
def models():
    for name,r,vals in [('only1',1,[1,2,0,0]),('only2',1,[0,0,1,2]),('equal',1,[1,2,1,2]),('independent',2,[1,2,4,8]),('proportional4',1,[1,2,4,8])]+[(f'ratio{n}/{d}',1,[d,d<<1,n,n<<1]) for n,d in ((2,1),(3,1),(1,2),(1,3),(2,3),(3,2))]:
        D,vs=basis_coords(vals)
        a,b,c,e=vs
        yield name,r,D,((a,b,a^b),(c,e,c^e))
def tp(P,v,D):return sum(v<<(D*i) for i in range(3) if P>>i&1)
def inv(P,v,D):
    i=(P&-P).bit_length()-1
    a=v>>(D*i)&((1<<D)-1)
    return a if tp(P,a,D)==v else None
def trans(k,P,Q,t):
    l,r=((0,0),(1,0),(0,1),(1,1),(1,2))[k]
    if not t&1:l=0
    if not t&2:r=0
    if not l:return Q if r else 0,r
    if not r:return P,l
    if P==Q:return P,l^r
    if l==r:return P^Q,l
    return -1,-1
def key_image(P,Q,f,D,a,ts,L):
    # diagonal classes, represented in A tensor D
    G=[(tp(P,a[0][c],D) if ts[c]&1 else 0)^(tp(Q,a[1][c],D) if ts[c]&2 else 0) for c in range(3)]
    ac=[None]*3
    for c in range(3):
        if not dot(f,L[c]):
            ac[c]=inv(L[c],G[c],D)
            if ac[c] is None:return None
    if sum(x is None for x in ac)==0:
        if ac[0]^ac[1]^ac[2]:return None
        cross=tp(L[1],ac[0],D)
    else:
        c=next(i for i in range(3) if ac[i] is not None)
        # use c inside and one exterior d. That cross L[d]⊗a[c] is known.
        # cross L[1]⊗a[0] expressed in terms of it and diagonal classes.
        if c==0:cross=tp(L[1],ac[0],D)
        elif c==1:cross=G[0]^G[1]^G[2]^tp(L[0],ac[1],D)
        else:cross=G[1]^tp(L[1],ac[2],D)
    return G,cross
def pack(v,D):
    return sum(x<<(3*D*i) for i,x in enumerate(v))
def main():
    for P,Q in [(1,2),(1,1)]:
        f=next(f for f in range(1,8) if not dot(f,P) and not dot(f,Q))
        for name,r,D,a in models():
            q=3*(D-r)-1
            L=[]
            Y=[]
            for p,k in ((P,0),(Q,1)):
                for c in range(3):
                    ts=[0 if i==c else 1<<k for i in range(3)]
                    ls=[0 if i==c else p for i in range(3)]
                    # direct: raw right on null colour sum of other two values.
                    right=a[k]
                    gs=[tp(ls[i],right[i],D) for i in range(3)]
                    cross=tp(ls[1],right[0],D)
                    Y.append(pack(gs+[cross],D))
            for t,u in product(range(4),repeat=2):
                if not(t or u):continue
                for p,q0 in product(range(1,8),repeat=2):
                    if p==q0:continue
                    im=key_image(P,Q,f,D,a,(t,u,t^u),(p,q0,p^q0))
                    if im is not None:
                        gs,cross=im
                        L.append(pack(gs+[cross],D))
            d0=rk((v&((1<<(9*D))-1)) for v in L+Y)
            rr=rk(L+Y)
            cross=rk(v>>(9*D) for v in L+Y)
            print(P,Q,name,'D',D,'r',r,'qmin',q,'keys',len(L),'span',rr,'diag',d0,'cross',cross)
if __name__=='__main__':main()

