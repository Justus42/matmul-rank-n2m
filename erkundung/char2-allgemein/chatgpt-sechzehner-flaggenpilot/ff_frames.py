"""Finite field specializations; no claims of generic rank from these tests."""
from pathlib import Path
import json,itertools
D=Path(__file__).parent/'data'
def mul0(a,b):
    c=0
    while b:
        if b&1:c^=a
        b>>=1;a<<=1
        if a&256:a^=0x11b
    return c
M=[bytes(mul0(a,b) for b in range(256)) for a in range(256)]
I=[0]+[M[a].index(1) for a in range(1,256)]
def mul(a,b):return M[a][b]
def div(a,b): assert b;return M[a][I[b]]
def sq(a):return M[a][a]
def xp(a,n):
    r=1
    for _ in range(n):r=mul(r,a)
    return r
def dot(a,b):
    s=0
    for x,y in zip(a,b):s^=mul(x,y)
    return s
def scale(a,v):return [M[a][x] for x in v]
def vprod(a,b):return [M[x][y] for x,y in zip(a,b)]
def xor(a,b):return [x^y for x,y in zip(a,b)]
def lin(co,rows):
    z=[0]*len(rows[0])
    for c,r in zip(co,rows):
        if c:z=xor(z,scale(c,r))
    return z
def rref(rows,n):
    B={}
    for v in rows:
        v=list(v); assert len(v)==n
        for p,w in sorted(B.items()):
            if v[p]:v=xor(v,scale(v[p],w))
        p=next((i for i,x in enumerate(v) if x),None)
        if p is None:continue
        v=scale(I[v[p]],v)
        for q,w in list(B.items()):
            if w[p]:B[q]=xor(w,scale(w[p],v))
        B[p]=v
    return B
def rank(rows,n):return len(rref(rows,n))
def basis(rows,n):return list(rref(rows,n).values())
def ker(rows,n):
    B=rref(rows,n)
    out=[]
    for p in range(n):
        if p in B:continue
        v=[0]*n;v[p]=1
        for q,w in B.items():v[q]=w[p]
        assert all(dot(w,v)==0 for w in rows)
        out.append(v)
    return out
def transpose(a):return list(map(list,zip(*a)))
def poly(s,t):
    z=0
    for q in s.strip('()').split('+'):
        if q=='0':continue
        if q=='1':z^=1
        elif q=='t':z^=t
        elif q.startswith('t^'):z^=xp(t,int(q[2:]))
        else:raise ValueError(s)
    return z
def parse(s,t):
    if '/' in s:
        a,b=s.split('/');return div(poly(a,t),poly(b,t))
    if s.lstrip('-').isdigit():return int(s)%2
    return poly(s,t)
def load(f,t):
    d=json.loads(f.read_text());m=d['format'][2]
    return m,[(tuple(parse(x,t) for l in a['u'] for x in l),tuple(parse(x,t) for l in a['v'] for x in l),tuple(parse(x,t) for l in a['w'] for x in l)) for a in d['summanden']]
def brent(m,terms):
    for i in range(6):
        for j in range(2*m):
            v=[0]*(3*m)
            for a,b,c in terms:
                f=mul(a[i],b[j])
                if f:v=xor(v,scale(f,c))
            e=[0]*(3*m)
            if i%2==j//m:e[(i//2)*m+j%m]=1
            assert v==e,(i,j)
def school_split(m,t):
    # A_{i,1} = A_{0,0} + (A_{0,0}+A_{i,1}).
    # In characteristic two addition = subtraction. Each term outputs e_{ij}.
    terms=[]
    for i,j,p in itertools.product(range(3),range(m),range(2)):
        a=[0]*6;a[2*i+p]=1
        b=[0]*(2*m);b[p*m+j]=1
        c=[0]*(3*m);c[i*m+j]=1
        if p:
            a0=[1,0,0,0,0,0]
            ls=[a0,xor(a0,a)]
        else:ls=[a]
        for l in ls:
            # Transform A -> A M^T, B -> (M^T)^-1 B,
            # M=[[1,0],[t,1]]. Involution (char 2).
            aa=[x for i0 in range(3) for x in [l[2*i0]^mul(t,l[2*i0+1]),l[2*i0+1]]]
            bb=[b[k] for k in range(m)]+[b[m+k]^mul(t,b[k]) for k in range(m)]
            terms.append((aa,bb,c))
    return terms
def inspect(m,terms,z,x0,verbose=True):
    r=len(terms); assert x0[0]
    # v=(1,z), w=(z,1), outer basis (x0,e1,e2).
    raw=[[a[2*i]^mul(z,a[2*i+1]) for a,_,_ in terms] for i in range(3)]
    lam=lin(x0,raw)
    if 0 in lam:return None
    aa=[[div(x,y) for x,y in zip(v,lam)] for v in raw]
    a=[ [1]*r,aa[1],aa[2] ]
    J=[[mul(z,b[j])^b[m+j] for _,b,_ in terms] for j in range(m)]
    assert rank(J,r)==m
    F=rank([vprod([sq(x) for x in w],j) for w in a for j in J],r)
    ann=ker(J,r)
    Hb=[lin(y,J) for y in ker([[dot(w,vprod(av,j)) for j in J] for w in ann for av in a[1:]],m)]
    n=len(Hb)
    # H∩a1^-1 H∩a2^-1 H
    Ha=ker(Hb,r)
    s=len(ker([[dot(w,vprod(av,h)) for h in Hb] for w in Ha for av in a[1:]],n))
    pairs=[vprod(w,h) for w in aa for h in Hb]
    kh=rank(pairs,r);rho=3*n-kh
    Q=[]
    for rel in ker(transpose(pairs),3*n) if n else []:
        Q.append(lin(rel,[vprod([sq(x) for x in w],h) for w in aa for h in Hb]))
    support=sum(any(v[i] for v in Q) for i in range(r))
    Y=[]
    for t,(left,_,_) in enumerate(terms):
        col0=left[::2];col1=left[1::2]
        if rank([col0,col1],3)==1:Y.append(t)
    off=sum(any(v[t] for v in Q) for t in Y)
    ns=rank([vprod(w,v) for w in aa for v in Q],r)
    squares=[vprod(w,w) for w in aa]
    cub=[xor(vprod(squares[i],aa[j]),vprod(aa[i],squares[j])) for i,j in [(0,1),(0,2),(1,2)]]
    cubrank=rank([vprod(w,h) for w in cub for h in Hb],r)
    L=rank([vprod(vprod(a[i],a[j]),h) for i in range(3) for j in range(i,3) for h in Hb],r)
    # S=JP1, calculate g; C=JP2 only equals K'P1 if g=0.
    S=rank([vprod(w,j) for w in a for j in J],r)
    g=r-3*m-S
    C=rank([vprod(vprod(a[i],a[j]),j0) for i in range(3) for j in range(i,3) for j0 in J],r)
    return dict(F=F,n=n,s=s,kh=kh,rho=rho,L=L,g=g,C=C,Qrank=rank(Q,r),QY=off,NS=ns,Kubik=cubrank)
def choose(m,terms,z):
    for x0 in ([1,2,4],[1,17,93],[1,91,224],[1,7,11],[1,89,101],[1,14,39],[1,3,7],[1,1,1]):
        d=inspect(m,terms,z,x0)
        if d is not None:return x0,d
    raise AssertionError('no normalization')
def main():
    t=next(t for t in range(2,256) if sq(t)^t^1==0)
    print('GF256 modulus 0x11b; GF4 root',t)
    m=2
    for p,z in [(0,0),(t,t)]:
        ts=school_split(m,p);brent(m,ts)
        d=inspect(m,ts,z,[1,1,1])
        print('negative control',p,z,'kappa',sq(z)^z,'Brent OK',d)
        assert d['F']==m and d['s']==m
    for f in sorted(D.glob('3x*.json')):
        m,ts=load(f,t);brent(m,ts)
        binary=all(x in (0,1) for a,b,c in ts for x in a)
        print(f.name,'Brent OK; alpha binary',binary)
        for z in (2,3,5,11):
            x0,d=choose(m,ts,z)
            print(' z',z,'x',x0,d)
            if binary:
                assert d['F']==3*m and d['s']==0
                assert d['Qrank']==d['rho'] and d['QY']==0 and d['NS']==3*d['rho'] and d['Kubik']==3*d['n']
if __name__=='__main__':main()
