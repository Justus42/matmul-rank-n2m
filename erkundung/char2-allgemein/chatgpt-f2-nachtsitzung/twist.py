import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from duals import cross
from collections import Counter
# Matrices in Sym_3(F2), basis diagonals and symmetric off-diagonals.
ES=((1,0,0),(0,2,0),(0,0,4),(2,1,0),(4,0,1),(0,4,2))
# rows; Z(w) = tuple of row dot products.
def mul(rows,w):return bits(dot(r,w)for r in rows)
def sqrows(v):return tuple(v if v>>a&1 else 0 for a in range(3))
def matrix(z):return tuple(reduce(xor,(ES[i][a]for i in range(6)if z>>i&1),0)for a in range(3))
def polmul(a,b):
    r=0
    while b:
        i=(b&-b).bit_length()-1;b^=1<<i;r^=a<<i
    return r
def deg(a):return a.bit_length()-1
def prem(a,b):
    while a and deg(a)>=deg(b):a^=b<<(deg(a)-deg(b))
    return a
def pdiv(a,b):
    r=0
    while a and deg(a)>=deg(b):
        i=deg(a)-deg(b);r^=1<<i;a^=b<<i
    assert a==0
    return r
def gcd(a,b):
    while b:a,b=b,prem(a,b)
    return a
def canonical(b):
    B=[sum(((x>>i)&1)<<j for j,x in enumerate(b))for i in range(3)]
    d=reduce(gcd,B)
    B=[pdiv(x,d)for x in B]
    return tuple(bits((x>>j)&1 for x in B)for j in range(3))
def polynomial_constraints(b,p,q):
    # For each of 3 column test vectors w, [ell]_x (Z0+s Z1) [b]_x w=0.
    # Encode polynomial coefficient equations (degrees 0..4, 3 coords).
    columns=[]
    for i in range(12):
        Z=ES[i%6];shift=i//6
        bitsout=0
        for w in (1,2,4):
            bb=[mul(Z,cross(bj,w))for bj in b]
            coef=[0]*5
            for j,x in enumerate(bb):
                coef[j+shift]^=cross(p,x);coef[j+shift+1]^=cross(q,x)
            bitsout|=sum(z<<(3*j)for j,z in enumerate(coef))<<(15*((w.bit_length()-1)))
        columns.append(bitsout)
    return tuple(bits(c>>j&1 for c in columns)for j in range(45))
def projection(b,W):
    ann=null(W,6);res=[];product=[]
    for p in range(8):
        for q in range(8):
            if not (p or q):continue
            R=null((*polynomial_constraints(b,p,q),*ann,*(x<<6 for x in ann)),12)
            if R:
                res.append((p,q,R))
                product.extend(tensor(p|(q<<3),x,12) for x in R) # need generic tensor for six coordinates, core.tensor handles all bits
    P=basis(product)
    N=null(P,72)
    # tau(A⊗w) = left e_a/right second + left second e_a/right first.
    # Constrain Wout⊆W directly.
    rows=list(ann)
    for n in N:
        for a in range(3):
            rows.append(((n>>(12*a+6))^(n>>(12*(a+3))))&63)
    return basis(null(rows,6)),len(P),res
def fixed(b):
    W=tuple(1<<j for j in range(6));hist=[]
    while True:
        V,r,res=projection(b,W);hist.append((len(W),r,len(V)))
        if len(V)==len(W):return V,hist,res
        W=V
# Exact criterion for all w in generic b-perp: if some w gives rank <3 under contraction W->A.
# We can use determinant of 3-column evaluations as homogeneous polynomials in two variables, gcd.
# For now direct dimension <=2 or generic constant common kernel already decisive.
def commonker(W):return null([r for z in W for r in matrix(z)],3)
def main():
    H=Counter();examples={}; survivors=[]
    bs=sorted({canonical(b)for b in product(range(8),repeat=3)if any(b)})
    for b in bs:
        W,hist,res=fixed(b);v=(rank(b),len(W),len(commonker(W)))
        H[v]+=1;examples.setdefault(v,(b,W,hist))
        if len(W)>=3 and not commonker(W):
            survivors.append((b,W,hist))
    print('primitive normals',len(bs));print('distribution')
    for a,v in sorted(H.items()):print(a,v,examples[a])
    print('surviving',len(survivors))
    for b,W,h in survivors:print('KEEP',b,W,h)
if __name__=='__main__':main()
