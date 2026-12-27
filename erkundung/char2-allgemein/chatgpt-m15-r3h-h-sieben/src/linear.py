"""Exact F2 linear algebra, integer bit masks; GF(256) for bounded-degree polynomial ranks."""
from itertools import product, combinations

def basis(xs):
    b={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in b:x^=b[k]
            else:b[k]=x;break
    for k in sorted(b):
        for j in sorted(b):
            if j>k and b[j]>>k&1:b[j]^=b[k]
    return tuple(b[k] for k in sorted(b))
def red(x,b):
    for y in reversed(b):
        if x>>(y.bit_length()-1)&1:x^=y
    return x
def rk(xs):return len(basis(xs))
def span(B):
    out=[0]
    for b in B:out += [v^b for v in out]
    return out
def dot(x,y):return (x&y).bit_count()&1
def ker(rows,n):
    b=basis(rows); piv={x.bit_length()-1 for x in b}
    return tuple((1<<j)^sum((dot(x,1<<j)<<(x.bit_length()-1)) for x in b) for j in range(n) if j not in piv)
def lincomb(B,x):
    a=0
    for i,b in enumerate(B):
        if x>>i&1:a^=b
    return a
def mapker(cols): 
    n=len(cols); m=max((x.bit_length() for x in cols),default=0)
    return ker([sum(((x>>j)&1)<<i for i,x in enumerate(cols)) for j in range(m)],n)
def subspaces(n):
    S={()}
    for v in range(1,1<<n):
        S|={basis((*b,v)) for b in S}
    return sorted(S,key=lambda b:(len(b),b))
def gl(n):
    return [p for p in product(range(1,1<<n),repeat=n) if rk(p)==n]
def cross(a,b):
    a0=a&1;a1=(a>>1)&1;a2=a>>2;b0=b&1;b1=(b>>1)&1;b2=b>>2
    return (a1*b2^a2*b1)|((a2*b0^a0*b2)<<1)|((a0*b1^a1*b0)<<2)
def pt(p,x,h):
    return lincomb([x<<(h*i) for i in range(3)],p)

def mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        a<<=1
        if a&256:a^=0x11b
        b>>=1
    return z
M=tuple(tuple(mul(a,b) for b in range(256)) for a in range(256))
INV=[0]*256
for a in range(1,256):
    INV[a]=M[a].index(1) # aborts if modulus not irreducible
def gf_rref(rows,h):
    b={}
    for row in rows:
        v=list(row)
        for k,r in sorted(b.items()):
            if v[k]:v=[x^M[v[k]][y] for x,y in zip(v,r)]
        if any(v):
            k=next(i for i,x in enumerate(v) if x)
            v=[M[INV[v[k]]][x] for x in v]
            for j,r in list(b.items()):
                if r[k]:b[j]=[x^M[r[k]][y] for x,y in zip(r,v)]
            b[k]=v
    return tuple(tuple(b[k]) for k in sorted(b))
def polyrow(co,h):
    return tuple(lincomb([1,2,4,8,16,32,64,128],sum(((x>>j)&1)<<i for i,x in enumerate(co))) for j in range(h))
def gf_basis(rows,h):return gf_rref([polyrow(r,h) for r in rows],h)
def residual_field(row,B,h):
    a=list(row)
    for r in B:
        p=next(i for i,x in enumerate(r) if x)
        if a[p]:a=[x^M[a[p]][y] for x,y in zip(a,r)]
    return sum(v<<(8*i) for i,v in enumerate(a))
def degree_vectors(B,h,d):
    cols=[residual_field(polyrow([0]*j+[1<<i],h),B,h) for j in range(d+1) for i in range(h)]
    return mapker(cols)
def H_sections(rows,h,d):
    # polynomial dot products with exact binary coefficients (no field specialization)
    eq=[]
    for row in rows:
        for i in range(d+len(row)):
            eq.append(sum((row[i-j]<<(h*j)) for j in range(d+1) if 0<=i-j<len(row)))
    return (d+1)*h-rk(eq)
