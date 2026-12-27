# Explicit integral certificate; deliberately independent of search and restoration code.
import json
from itertools import product
T=[0,0,1,2,3]
R=[
([1,1,0,0],[0,0,1,0,0,0,1,0,0,0],[-1,0,1,0,-1,0,0,1,0,1]),
([1,0,-1,0],[1,0,0,0,0,-1,-1,0,0,-1],[1,0,0,0,1,0,0,0,0,0]),
([1,1,-1,0],[0,0,1,0,0,1,1,0,0,1],[1,0,0,0,1,0,0,-1,0,-1]),
([1,1,-1,1],[0,0,0,0,0,1,0,0,0,1],[0,0,0,0,0,0,0,1,0,1]),
([0,0,1,0],[1,0,0,0,0,0,0,0,0,0],[1,1,0,0,1,0,0,0,0,0]),
([0,0,1,0],[0,0,1,0,0,0,0,0,0,0],[1,0,0,1,1,0,0,-1,0,-1]),
([0,0,0,1],[0,0,0,0,0,1,0,0,0,0],[0,0,0,0,0,1,0,-1,0,-1]),
([1,0,0,0],[0,0,0,0,0,0,1,0,0,0],[1,0,-1,0,1,0,1,0,0,0]),
([0,1,0,0],[0,0,0,0,0,0,0,0,0,1],[-1,0,0,0,-1,0,0,0,1,0]),
([0,1,0,0],[0,1,0,0,0,-1,0,0,0,0],[1,0,0,0,0,0,0,0,0,0]),
([0,1,0,0],[0,0,-1,1,0,0,-1,0,0,0],[0,0,1,0,0,0,0,0,0,0]),
([1,0,0,0],[-1,0,0,0,1,0,0,0,0,0],[0,0,0,0,1,0,0,0,0,0]),
([0,0,0,1],[0,0,0,0,0,0,0,1,0,-1],[0,0,0,0,0,0,0,1,0,0]),
([0,0,1,0],[0,0,0,0,0,0,-1,0,1,0],[0,0,0,0,0,0,0,0,0,1]),
]
def target(p,y,z):
    i,j=divmod(p,2); k,jj=divmod(y,2); l,ii=divmod(z,2)
    return int(k==l and j==jj and i==ii and p!=(T[k]^3))
def coeff(terms,p,y,z):return sum(a[p]*b[y]*c[z] for a,b,c in terms)
if __name__=="__main__":
    assert len(R)==14
    assert all(len(a)==4 and len(b)==len(c)==10 for a,b,c in R)
    assert all(v in (-1,0,1) for term in R for f in term for v in f)
    n=0
    for p,y,z in product(range(4),range(10),range(10)):
        a=coeff(R,p,y,z); b=target(p,y,z)
        assert a==b,(p,y,z,a,b)
        n+=b
    assert n==15
    print('integer certificate: 14 terms, 400 coefficients, 15 ones, exact')
    # Negative control: dropping each term leaves a different tensor.
    for i in range(len(R)):
        assert any(coeff(R[:i]+R[i+1:],p,y,z)!=target(p,y,z)
                   for p,y,z in product(range(4),range(10),range(10)))
    print('negative control: all 14 deletions detected')
    # Q7-free: every pair of layers carries exactly six points.
    for k,l in product(range(5),repeat=2):
        if k<l: assert sum(target(p,2*s+j,2*s+i) for s in (k,l) for p in range(4) for i in range(2) for j in range(2))==6
    print('all 10 two-layer cubes contain six points')
    # Verify constructive packing of five-layer gadgets.
    c=0
    for v in product(range(11),repeat=4):
        g=min(min(v),sum(v)//5); rest=[x-g for x in v]
        extras=[]
        for i,k in enumerate(rest):extras += [i]*k
        assert len(extras)>=g
        used=[g]*4
        for i in extras[:g]:used[i]+=1
        assert all(x<=y for x,y in zip(used,v)) and sum(used)==5*g
        c+=1
    print('packing control:',c,'multiplicity vectors')
