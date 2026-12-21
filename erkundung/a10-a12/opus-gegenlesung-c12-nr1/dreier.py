# Independent counter-check of the rank claims in chatgpt-c12-nr1-luecke.md section 2
# and chatgpt-c12-nr1-drei-rahmen.md section 3.
# Input: the line lists of zwei.cpp, dumped unchanged (one LINE record per hit and line):
#   LINE x y normal k samenull  a,b,q,p ...
# Everything else (eta, ell_z, ranks) is recomputed here.
# Ranks over F2(z) are computed at a generator alpha of GF(2^13): all minors have
# degree <= 4 < 13, so they vanish at alpha only if they vanish identically.
import sys
P=(1<<13)|(1<<4)|(1<<3)|(1<<1)|1
def gm(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a>>13&1:a^=P
    return r
def gi(a):
    r,e=1,(1<<13)-2
    while e:
        if e&1:r=gm(r,a)
        a=gm(a,a);e>>=1
    return r
AL=2
s=AL
for _ in range(13):s=gm(s,s)
assert s==AL
def lin(c0,c1):return (1 if c0 else 0)^(AL if c1 else 0)
def rank(cols):
    A=[list(c) for c in cols];r=0;m=len(A[0]) if A else 0
    for c in range(m):
        p=next((i for i in range(r,len(A)) if A[i][c]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r];iv=gi(A[r][c]);A[r]=[gm(x,iv) for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]:
                f=A[i][c];A[i]=[x^gm(f,y) for x,y in zip(A[i],A[r])]
        r+=1
    return r
def point(p,x):return (x if p&1 else 0)^(x<<5 if p&2 else 0)^(x<<10 if p&4 else 0)
def decompose(a,b,q,p,x,y):
    sol={(d,t) for d in range(8) for t in range(4) if q==point(d,x)^point(a,t) and p==point(d,y)^point(b,t)}
    return sol
def ellz(t,x,y):
    # ell(x)=z, ell(y)=1 on F2^2 (x,y independent): returns (c0,c1) meaning c0+c1 z
    for c in range(4):
        cx=(c>>0)&1;cy=(c>>1)&1
        # write t = cx*x + cy*y
        if (x if cx else 0)^(y if cy else 0)==t:
            return (cy, cx)
    raise AssertionError
stats={}
def inc(k):stats[k]=stats.get(k,0)+1
for line in open(sys.argv[1]):
    if not line.startswith('LINE'):continue
    f=line.split();x,y,n,k,same=map(int,f[1:6]);fr=[tuple(map(int,s.split(','))) for s in f[6:]]
    assert len(fr)==k
    inc(('lists',k,'samenull' if same else 'diffnull'))
    cols=[];aug=[]
    for a,b,q,p in fr:
        sol=decompose(a,b,q,p,x,y)
        assert sol, 'no raw form'
        etas={t for d,t in sol}
        assert len(etas)==1,'eta not unique'
        assert len(sol)==1,'d not unique'
        v=[lin(q>>i&1,p>>i&1) for i in range(15)]
        assert any(v)
        cols.append(v)
        if k==3:
            assert x and y and x!=y
            (t,)=etas;c0,c1=ellz(t,x,y);aug.append(v+[lin(c0,c1)])
    r=rank(cols)
    inc(('qrank',k,r))
    if k==3:inc(('augrank',rank(aug)))
for key in sorted(stats,key=str):print(key,stats[key])
