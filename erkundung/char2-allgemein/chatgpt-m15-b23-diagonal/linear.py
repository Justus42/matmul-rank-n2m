from itertools import product, combinations
from functools import lru_cache
import json
from pathlib import Path
def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def bits(x):
    while x:
        a=x&-x;yield a.bit_length()-1;x^=a
def basis(xs):
    d={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in d:x^=d[k]
            else:d[k]=x;break
    return d
def red(x,d):
    for k in sorted(d,reverse=True):
        if x>>k&1:x^=d[k]
    return x
def canonical(xs):
    d=basis(xs)
    for k in sorted(d):
        for j in sorted(d):
            if j>k and d[j]>>k&1:d[j]^=d[k]
    return tuple(d[i] for i in sorted(d))
def rank(xs):return len(basis(xs))
def span(B):
    r=[0]
    for b in B:r += [x^b for x in r]
    return r
def kernel(rs,n):
    d=basis(rs)
    out=[]
    for j in range(n):
        if j in d:continue
        x=1<<j
        for k in sorted(d):
            if (x&d[k]).bit_count()%2:x|=1<<k
        out.append(x)
    return out
def mul(x,y):
    a=0
    while y:
        if y&1:a^=x
        x<<=1;y>>=1
    return a
def div(x,y):
    assert y
    q=0
    while x and x.bit_length()>=y.bit_length():
        k=x.bit_length()-y.bit_length();q^=1<<k;x^=y<<k
    return q if not x else None
def rem(x,y):
    while x and x.bit_length()>=y.bit_length():
        x^=y<<(x.bit_length()-y.bit_length())
    return x
def gcd(a,b):
    while b:a,b=b,rem(a,b)
    return a
def poly(e):
    q=1
    for v,n in zip((1,2,3),e):
        for _ in range(n):q=mul(q,v)
    return q
def col(a,i):return (a>>i&1)|((a>>(3+i)&1)<<1)
def rank2(a):return bool(a&7 and a>>3 and (a&7)!=(a>>3))
def pa(p,k):return (p if k&1 else 0)|((p<<3) if k&2 else 0)
def tp(a,b,n):return sum(b<<(n*i) for i in bits(a))
def wcross(a,s):
    return tuple(mul(col(a,(i+1)%3),col(s,(i+2)%3))^mul(col(a,(i+2)%3),col(s,(i+1)%3)) for i in range(3))
def enc(w):return sum(x<<(3*i) for i,x in enumerate(w))
def dec(w):return tuple((w>>(3*i))&7 for i in range(3))
def sym(a,b,n):
    x,y=a&7,a>>3;r,s=b&((1<<n)-1),b>>n
    return tp(x,r,n)|((tp(x,s,n)^tp(y,r,n))<<(3*n))|(tp(y,s,n)<<(6*n))
def prod(a,b,n):return tp(a,b,2*n)
def esym(v,n):return xor(sym(1<<(i//(2*n)),1<<(i%(2*n)),n) for i in bits(v))
def join(s): # packed 6-bit linear right columns, per label -> low and high halves
    n=3*len(s)
    return sum((x&7)<<(3*i) for i,x in enumerate(s))|(sum((x>>3)<<(3*i) for i,x in enumerate(s))<<n)
def trace(s):return xor(col(s[i],i) for i in range(3))
def signxi(a,s):
    # delta_i=(H_i rho)_i. Return Delta*xi, Delta=z(1+z)
    z=0
    for i in range(3):
        l=col(a,i);d=col(s[i],i)
        if not l and d:return None
        if l==2:z^=mul(3,d)
        if l==3:z^=mul(2,d)
    return z
