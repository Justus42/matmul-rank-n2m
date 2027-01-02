"""Exact binary certificate of the one-line repair obstruction, no dependencies."""
from itertools import combinations
from collections import Counter
import json
from pathlib import Path
PTH=Path(__file__).resolve().parent

def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def basis(xs):
    D={}
    for x in xs:
        while x:
            i=x.bit_length()-1
            if i in D:x^=D[i]
            else:D[i]=x;break
    return [D[i]for i in sorted(D)]
def rank(xs):return len(basis(xs))
def null(rows,n):
    D={x.bit_length()-1:x for x in basis(rows)}
    A=[]
    for j in range(n):
        if j in D:continue
        x=1<<j
        for i,r in sorted(D.items()):
            if (r&x).bit_count()%2:x^=1<<i
        A.append(x)
    return A
def ker(C):return null([sum(((x>>j)&1)<<i for i,x in enumerate(C))for j in range(max((x.bit_length()for x in C),default=0))],len(C))
def inter(A,B,n):return null(null(A,n)+null(B,n),n)
def ten(p,x,m):return sum(x<<(m*j)for j in range(3)if p>>j&1)
def red(x,D):
    for d in reversed(D):
        if x>>(d.bit_length()-1)&1:x^=d
    return x
def canonical(U):
    D=basis(U)
    for i in range(len(D)):
        for j in range(i+1,len(D)):
            if D[j]>>(D[i].bit_length()-1)&1:D[j]^=D[i]
    return tuple(D)
FR=sorted((next(n for n in range(1,8)if not((a&n).bit_count()%2 or (b&n).bit_count()%2)),(a,b,a^b))for a in range(1,8)for b in range(1,8)if a!=b)
def load(p):
    data=json.loads((PTH/p).read_text())
    if isinstance(data,dict)and 'terms'in data:return data['m'],data['terms']
    if isinstance(data,dict):m=data['m'];data=data['products']
    else:m=16
    def mask(x):return sum(int(a)<<i for i,a in enumerate(sum(x,[])))
    return m,[tuple(mask(t[k])for k in ('u','v','w'))for t in data]
def brent(T,m):
    C=[0]*(6*2*m)
    for a,b,c in T:
        for i in range(6):
            if a>>i&1:
                for j in range(2*m):
                    if b>>j&1:C[i*2*m+j]^=c
    for i in range(6):
        for j in range(2*m):
            assert C[i*2*m+j]==(1<<((i//2)*m+j%m)if i%2==j//m else 0)
def spaces(T,m):
    D=[[]for c in range(3)];O=[];Z=[];Y=0
    for a,b,w in T:
        p=sum(((a>>(2*i)&1)<<i)for i in range(3));q=sum(((a>>(2*i+1)&1)<<i)for i in range(3))
        x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)]
        Z.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
        if p and q and p!=q:O.append(row)
        else:Y+=1
        for c,(P,z)in enumerate(row):D[c].append(ten(P,z,m))
    D=list(map(basis,D));N=[null(d,3*m)for d in D]
    G={(p,c):null([xor((a>>(j*m))&((1<<m)-1)for j in range(3)if p>>j&1)for a in N[c]],m)for p in range(1,8)for c in range(3)}
    return D,G,O,Z,Y

def frameparams(G,m):
    S=[];C=[];E=[]
    for n,fr in FR:
        W=[G[p,c]for c,p in enumerate(fr)];L=sum(W,[]);dims=list(map(len,W));R=[]
        for v in ker(L):
            z=[xor(x for j,x in enumerate(U)if v>>(sum(dims[:i])+j)&1)for i,U in enumerate(W)]
            assert xor(z)==0
            R.append(z);C.append(ten(fr[0],z[1],m))
        E.append(R)
    return E,C

def lattice(L,n):
    Q={tuple(W)for W in L if W};todo=list(Q)
    while todo:
        A=todo.pop()
        for W in L:
            if not W:continue
            H=canonical(inter(A,W,n))
            if H and H not in Q:Q.add(H);todo.append(H)
    return Q

def gain(D,G,c,m):
    L=[canonical(red(ten(fr[c],x,m),D[c])for d,p in enumerate(fr)if d!=c for x in G[p,d])for n,fr in FR]
    H=lattice(L,3*m);h=Counter();witness=None
    for A in H:
        I=tuple(i for i,W in enumerate(L)if all(not red(a,W)for a in A))
        h[len(I)]+=1
        # Direct membership control for every nonzero vector of all tiny lattice spaces.
        if len(A)<=10:
            for z in range(1,1<<len(A)):
                v=xor(a for j,a in enumerate(A)if z>>j&1)
                assert all(not red(v,L[i])for i in I)
        if witness is None or len(I)>len(witness[0]):witness=(I,A)
    return h,witness

def certificate(T,m):
    brent(T,m);D,G,O,Z,Y=spaces(T,m);D0=basis(sum(D,[]))
    d=sum(map(len,D));pd=sum(map(len,G.values()))
    assert pd==d==len(D0)
    E,C=frameparams(G,m);assert len(C)==3*m-d and rank(D0+C)==3*m
    print('Brent m,r,d,frame dimension:',m,len(T),d,len(C))
    tests=0
    for key,U in G.items():
        p,c=key;I=[i for i,(n,fr)in enumerate(FR)if fr[c]==p]
        for j in I:
            H=[z[c]for i in I if i!=j for z in E[i]]
            assert rank(H)==len(U)
            tests+=1
    print('deletion tests',tests)
    best=[]
    for c in range(3):
        h,w=gain(D,G,c,m);best.append(max(h,default=0))
        print('colour',c,'intersection histogram',sorted(h.items()),'max',best[-1])
    assert max(best)<=3
    return D,G,E

def nonminimal():
    m,T=load('c_positive.json');brent(T,m);D,G,O,Z,Y=spaces(T,m)
    d0=basis(sum(D,[]));o=len(O)
    A=[ten(row[0][0],row[1][1],m)for row in O]
    H=[sum(x<<((3*(p-1)+c)*m)for c,(p,x)in enumerate(row))for row in O]
    lam=ker(H)
    R=[xor(x for j,x in enumerate(A)if h>>j&1)for h in lam]
    c=len(lam)+len(d0)-rank(d0+R)
    assert c>0 and sum(map(len,D))==len(d0)
    theta=sum(map(len,D))-rank(Z)
    assert rank([sum(b<<(2*m*i)for i in range(6)if a>>i&1)for a,b,w in T])==len(T)
    sig1=o-(3*m-len(d0));sig3=len(T)-6*m+o-theta
    assert sig3==0
    print('nonminimal Brent control m,r,sigma1,theta,sigma3,c',m,len(T),sig1,theta,sig3,c)

if __name__=='__main__':
    for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json'):
        m,T=load(p);D,G,E=certificate(T,m)
        shared=[]
        for c in range(3):
            A=[canonical(red(ten(p,1<<i,m),D[c])for i in range(m))for p in range(1,8)]
            shared.append(sum(bool(inter(U,W,3*m))for U,W in combinations(A,2)))
        assert any(shared)
        print('pairs with shared new quotient line',shared)
    # Negative test 1: a general arrangement can have more than three frame gains.
    m=1;D=[[],[1,2,4],[1,2,4]]
    G={(p,c):([1]if c else [])for p in range(1,8)for c in range(3)}
    h,_=gain(D,G,0,m);assert max(h)==6
    print('counterprobe arbitrary arrangement: gain',max(h))
    # Negative test 2: one frame supports all of its three nonzero boxes.
    m=2;G={(p,c):[]for p in range(1,8)for c in range(3)}
    G[1,0]=[1];G[2,1]=[2];G[3,2]=[3]
    E,C=frameparams(G,m);assert len(C)==1 and sum(bool(R)for R in E)==1
    print('counterprobe single frame: no robust deletion')
    nonminimal()
    print('OK')
