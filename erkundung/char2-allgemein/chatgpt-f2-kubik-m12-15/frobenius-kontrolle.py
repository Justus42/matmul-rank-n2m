"""Kontrolle des Frobenius-Restbüschels an kleinen binären Brent-Daten."""
from itertools import product

def mul(a,b):
    s=0
    while b:
        if b&1:s^=a
        b>>=1
        a<<=1
        if a&16:a^=19   # x^4 + x + 1
    return s

inv={a:next(b for b in range(1,16) if mul(a,b)==1) for a in range(1,16)}

def rank(cols):
    piv={}
    for col in cols:
        a=list(col)
        for i in range(len(a)):
            t=a[i]
            if not t:continue
            if i not in piv:
                piv[i]=[mul(inv[t],x) for x in a]
                break
            a=[x^mul(t,y) for x,y in zip(a,piv[i])]
    return len(piv)

def xorvec(vv,n):
    out=[0]*n
    for v in vv:out=[a^b for a,b in zip(out,v)]
    return out

def naive(m):
    return [(1<<(i+3*j),1<<(k+m*j),1<<(i*m+k))
            for i,j,k in product(range(3),range(2),range(m))]

def brent(terms,m):
    x=[[0]*(2*m) for _ in range(6)]
    for a,b,c in terms:
        for i,j in product(range(6),range(2*m)):
            if (a>>i)&(b>>j)&1:x[i][j]^=c
    assert x==[[(1<<((i%3)*m+j%m)) if i//3==j//m else 0
                for j in range(2*m)] for i in range(6)]

def matrices(terms,m):
    r=len(terms)
    # Kernel der binaeren Ausgabematrix, als Liste von Stellenvektoren.
    piv={}
    K=[]
    for i,(_,_,c) in enumerate(terms):
        f=1<<i
        while c:
            j=c.bit_length()-1
            if j not in piv:
                piv[j]=(c,f)
                break
            cc,ff=piv[j]
            c^=cc
            f^=ff
        if not c:K.append([(f>>k)&1 for k in range(r)])
    def gamma(col):
        return xorvec(([c*((t[2]>>i)&1) for i in range(3*m)]
                       for c,t in zip(col,terms)),3*m)
    def ev(u,v):
        L=[[(u*((a>>i)&1))^(v*((a>>(i+3))&1)) for a,b,c in terms]
           for i in range(3)]
        Q=[[(v*((b>>k)&1))^(u*((b>>(k+m))&1)) for a,b,c in terms]
           for k in range(m)]
        M=[[mul(c,f) for c,f in zip(Li,k)] for Li in L for k in K]
        D=[[mul(mul(c,c),f) for c,f in zip(Li,q)] for Li in L for q in Q]
        kappa=mul(mul(u,v),u^v)
        assert [gamma(d) for d in D]==[[kappa*(i==j) for j in range(3*m)]
                                       for i in range(3*m)]
        G=[gamma(a) for a in M]
        E=[]
        for a,b in zip(M,G):
            C=xorvec(([mul(c,x) for x in d] for c,d in zip(b,D)),r)
            E.append([mul(kappa,x)^y for x,y in zip(a,C)])
        assert all(not any(gamma(e)) for e in E)
        assert rank(M+D)==rank(M)
        if kappa:assert rank(E)==rank(M)-3*m
        return rank(D),rank(G),rank(E),rank(M), G
    return ev

if __name__=="__main__":
    for m in (1,2):
        terms=naive(m)
        for label,alg in [("naiv",terms),("redundant",terms+[(27,3,7)]*2)]:
            brent(alg,m)
            ev=matrices(alg,m)
            b=[ev(*v) for v in [(1,0),(0,1),(1,1)]]
            for i,j in [(0,1),(0,2),(1,2)]:
                assert rank(b[i][4]+b[j][4])==3*m
            t=[ev(1,z)[:4] for z in range(2,11)]
            print(m,label,"binär (D,G,E,M):",[f[:4] for f in b],
                  "GF16, 9 nichtbinäre Werte:", sorted(set(t)))

