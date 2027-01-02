from check import *
def decode(x,n):return [(x>>i)&1 for i in range(n)]
def F4brent(T,m):
    total={}
    for A,B,C in T:
        for i,a in enumerate(A):
            if not a:continue
            for j,b in enumerate(B):
                if not b:continue
                ab=mc(a,b)
                for k,c in enumerate(C):
                    if c:
                        key=(i,j,k);total[key]=total.get(key,0)^mc(ab,c)
    total={k:v for k,v in total.items()if v}
    tar={(2*i+j,j*m+k,i*m+k):1 for i in range(3)for j in range(2)for k in range(m)}
    return total==tar
def restrict(T,m,unsafe=False):
    out=[]
    for A,B,C in T:
        if not unsafe:assert all(a in (0,1)for a in A)
        a=sum((v&1)<<i for i,v in enumerate(A))
        for t in (0,1):
            # coordinate t of B-linear form, values on e0,e1.
            b=sum(((mc(x,1<<u)>>t)&1)<<(2*i+u)for i,x in enumerate(B)for u in (0,1))
            # C-linear output on the t-th E-basis element
            c=sum(mc(x,1<<t)<<(2*i)for i,x in enumerate(C))
            out.append((a,b,c))
    return out
def main():
    m=16
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    X=[(decode(a,6),decode(b,2*m),decode(c,3*m))for a,b,c in T]
    for A,B,C in X:
        for j in range(2):B[j*m+1]^=mc(2,B[j*m])
        for i in range(3):C[i*m]^=mc(2,C[i*m+1])
    assert F4brent(X,m)
    assert any(v>1 for A,B,C in X for v in B+C)
    Z=restrict(X,m);assert len(Z)==158 and brent(Z,32)
    print('F4 genuinely nonbinary width shear: 79/16 descends to 158/32; full binary Brent')
    Y=[(A[:],B[:],C[:])for A,B,C in X]
    for A,B,C in Y:
        for k in (1,3,5):A[k]=mc(2,A[k])
        for k in range(m,2*m):B[k]=mc(3,B[k])
    assert F4brent(Y,m)
    assert any(len({v for v in A if v})>1 for A,B,C in Y)
    try:restrict(Y,m)
    except AssertionError:pass
    else:raise AssertionError
    assert not brent(restrict(Y,m,True),32)
    print('negative: nonbinary inner A-gauge preserves F4 Brent but unsafe restriction fails binary Brent')
if __name__=='__main__':main()
