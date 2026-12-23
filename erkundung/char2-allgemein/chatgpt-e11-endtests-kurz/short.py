#!/usr/bin/env python3
"""Exact finite checks for the two E11 short reductions, no external modules."""
from itertools import product, combinations
from collections import Counter

def exponent(r,j,x,b):
    # The three distinct homogeneous irreducibles s, t, s+t.
    return tuple(int(i==r)+int(i==j)-int(i==x)-int(i==b) for i in (1,2,3))
def tensor(a,b,w):
    return sum(b<<(i*w) for i in range(a.bit_length()) if a>>i&1)
def row(x,y,j,b,c):
    return tensor(x^y,j,2)|(tensor(x,b,2)<<4)|(tensor(y,c,2)<<8)
# Fixed certificate, ordered lexicographically by (seed j, B, C).
CERT=[
 (0x415,0x82a),(0x815,0),(0xc15,0),
 (0x245,0x425),(0x825,0),(0xa43,0xc25),
 (0x435,0x453),(0x835,0x853),(0xc35,0xc53),
 (0x41a,0),(0x81a,0),(0xa1c,0xc1a),
 (0x24a,0x42a),(0x415,0x82a),(0xa2c,0xc2a),
 (0x25c,0x43a),(0x83a,0),(0xa3c,0xc3a),
 (0x41f,0),(0x81f,0),(0xc1f,0),
 (0x24f,0x42f),(0x82f,0),(0xc2f,0),
 (0x43f,0),(0x83f,0),(0x415,0x82a)]
def project():
    hist=Counter()
    for (a,b,c),(v,w) in zip(product(range(1,4),repeat=3),CERT):
        f=exponent(3,a,1,b);g=exponent(3,a,2,c)
        # 6 * 3^3 cases; no rank computation or field extension.
        R=set()
        for x,y,j,B,C in product(range(1,4),repeat=5):
            if x!=y and exponent(x^y,j,x,B)==f and exponent(x^y,j,y,C)==g:
                r=row(x,y,j,B,C)
                assert r in (0,v,w,v^w)
                R.add(r)
        assert v in R and (w==0 or w in R)
        assert R
        hist[len(R)]+=1
        print('seed',a,b,c,'rows',len(R),'certificate',f'{v:03x}',f'{w:03x}')
    assert hist=={1:13,2:11,3:3}
    print('projection certificate count',len(CERT),'row-count histogram',sorted(hist.items()))

# GF(2) polynomial arithmetic and exact Gaussian rank over its fraction field.
# No evaluation at a finite field element.
def pmul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1;b>>=1
    return r
def prank(rows):
    B={}
    for vv in rows:
        v=list(vv)
        for k in range(len(v)):
            if not v[k]:continue
            if k not in B:B[k]=v;break
            w=B[k];a,b=w[k],v[k]
            v=[pmul(a,x)^pmul(b,y) for x,y in zip(v,w)]
    return len(B)
def dot(a,b):return (a&b).bit_count()%2
def normal(p,q):
    return next(n for n in range(1,8) if not dot(n,p) and not dot(n,q))
def pcols(p,q):return [((p>>k)&1)|(((q>>k)&1)<<1) for k in range(3)]
def moment(p,q):
    n=normal(p,q)
    return [v if n>>k&1 else 0 for k in range(3) for v in [1]+pcols(p,q)]
frames=list((p,q) for p,q in product(range(1,8),repeat=2) if p!=q)
def primitive_planes():
    # Normal d0+z*d1+z^2*d2; primitive over F2[z].
    # d0!=0, d0+d1+d2!=0 exclude z and z+1.
    # A common quadratic factor would force all components proportional.
    for d0 in range(1,8):yield (0,(d0,0,0))
    for d0,d1 in product(range(1,8),repeat=2):
        if d0!=d1:yield (1,(d0,d1,0))
    for d0,d1,d2 in product(range(1,8),range(8),range(1,8)):
        if not (d0^d1^d2) or (d0==d2 and d1 in (0,d0)):continue
        yield (2,(d0,d1,d2))
def geometry():
    hist=Counter()
    for degree,(d0,d1,d2) in primitive_planes():
        I=[(p,q) for p,q in frames if dot(d0,p)==0 and dot(d1,p)==dot(d0,q)
           and dot(d2,p)==dot(d1,q) and dot(d2,q)==0]
        M=prank(moment(p,q) for p,q in I)
        hist[(degree,len(I),M)]+=1
        if degree==0:
            assert len(I)==6 and len({normal(p,q) for p,q in I})==1
            for J in combinations(I,3):
                assert prank([1]+pcols(p,q) for p,q in J)==3
        else:
            assert M==len(I)
            if degree==1:assert len(I)==4
            if degree==2:assert len(I)<=3
    print('primitive normals (degree, frames, moment rank) histogram',sorted(hist.items()))
if __name__=='__main__':
    project()
    geometry()
