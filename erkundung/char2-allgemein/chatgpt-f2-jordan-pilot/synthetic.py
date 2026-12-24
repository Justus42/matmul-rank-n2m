"""Nonvacuous algebra tests. These models are NOT multiplication algorithms."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from frames import *
import random
def build(groups):
    rng=random.Random(226410+groups)
    z=2;x0=[1,4,16]
    left=[[(u>>i)&1 for i in range(6)] for u in range(1,64)]*(groups+2)
    raw=[[l[2*i]^mul(z,l[2*i+1]) for l in left] for i in range(3)]
    lam=lin(x0,raw)
    assert all(lam)
    aa=[[div(x,y) for x,y in zip(v,lam)] for v in raw]
    a=[[1]*len(left),aa[1],aa[2]]
    R=len(left);H=[]
    for group in range(groups):
        rr=[[rng.randrange(256) for i in range(R)] for j in range(3)]
        H += [xor(vprod(aa[(i+1)%3],rr[(i+2)%3]),vprod(aa[(i+2)%3],rr[(i+1)%3])) for i in range(3)]
    n=3*groups
    J=basis([vprod(w,h) for w in aa for h in H],R)
    m=len(J)
    assert rank(H,R)==n
    ann=ker(J,R)
    HH=[lin(y,J) for y in ker([[dot(w,vprod(av,j)) for j in J] for w in ann for av in a[1:]],m)]
    assert len(HH)==n and rank(HH+H,R)==n
    F=rank([vprod([sq(x) for x in w],j) for w in a for j in J],R)
    assert F==3*m
    HAnn=ker(H,R)
    assert not ker([[dot(w,vprod(av,h)) for h in H] for w in HAnn for av in a[1:]],n)
    rel=ker(transpose([vprod(w,h) for w in aa for h in H]),3*n)
    rho=len(rel)
    assert rho==groups
    def Q(rel,A,mutate=None):
        co=rel
        if mutate=='square coefficients':co=[sq(x) for x in co]
        return lin(co,[vprod(w if mutate=='no square' else [sq(x) for x in w],h) for w in A for h in H])
    qq=[Q(r,aa) for r in rel]
    Y=[i for i,l in enumerate(left) if rank([l[::2],l[1::2]],3)==1]
    normal=rank([vprod(x,h) for i,j in [(0,1),(0,2),(1,2)] for x in [xor(vprod(vprod(aa[i],aa[i]),aa[j]),vprod(aa[i],vprod(aa[j],aa[j])))] for h in H],R)
    assert normal==3*n
    assert rank(qq,R)==rho and not any(q[t] for q in qq for t in Y)
    ns=rank([vprod(w,q) for w in aa for q in qq],R)
    assert ns==3*rho
    print('synthetic model',groups,'|slots|',R,'dim J',m,'H',n,'rho',rho,'F',F,'normal',normal,'NS',ns)
    nosq=rank([Q(r,aa,'no square') for r in rel],R)
    assert nosq==0
    print(' mutant no square Q rank',nosq,'<',rho)
    # Exact same relation-space, now expressed in nonbinary outer coordinates.
    # A=(1,a1,a2), and aa = lin inverse: aa0=1+x0[1]*a1+x0[2]*a2.
    relA=[r[:n]+xor(r[n:2*n],scale(x0[1],r[:n]))+xor(r[2*n:],scale(x0[2],r[:n])) for r in rel]
    assert all(not any(lin(r,[vprod(w,h) for w in a for h in H])) for r in relA)
    ybad=sum(any(q[t] for q in [Q(r,a) for r in relA]) for t in Y)
    print(' mutant square in arbitrary normalized basis: nonzero Y positions',ybad,'of',len(Y))
    assert ybad>0
    # Frob map is linear over the extension; squaring relation coefficients is not equivalent.
    r=rel[0];scalar=188
    assert Q(scale(scalar,r),aa)==scale(scalar,Q(r,aa))
    qa=Q(r,aa,'square coefficients');qb=Q(scale(scalar,r),aa,'square coefficients')
    assert any(qa) and qb!=scale(scalar,qa)
    print(' mutant square relation coefficients: fails extension-linearity at scalar',scalar)
if __name__=='__main__':
    build(1);build(2)
