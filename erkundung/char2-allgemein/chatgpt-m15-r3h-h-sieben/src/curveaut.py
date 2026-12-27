import sys
from isotables import *
from random import Random
def Dlabels(T,n):
 A=mat_rows(T)
 return ker([sum(dot(n,sum(((m[k]>>j)&1)<<k for k in range(3)))<<i for i,m in enumerate(A)) for j in range(15)],7)
def autos(T,D):
    B=basis(T);cols=[]
    for i in range(7):
      for j in range(7):
        v=0
        for k,t in enumerate(T):
            x=sum((((t>>(7*r+i))&1)<<(7*r+j)) for r in range(3))
            v|=red(x,B)<<(21*k)
        for k,d in enumerate(D):
            if d>>i&1:v|=red(1<<j,D)<<(126+7*k)
        cols.append(v)
    K=mapker(cols);rng=Random(8823);G=set()
    for _ in range(2000):
        v=lincomb(K,rng.randrange(1<<len(K)));g=tuple((v>>(7*i))&127 for i in range(7))
        if rk(g)==7:
            assert basis(lincomb(g,d) for d in D)==basis(D)
            assert basis(sum(lincomb(g,t>>(7*j)&127)<<(7*j) for j in range(3)) for t in T)==B
            G.add(g)
    return list(sorted(G))[:40],len(K)
def comp(D):
    C=[]
    for i in range(7):
        v=1<<i
        if rk((*D,*C,v))>len(D)+len(C):C.append(v)
    return C
def reps(T,D):
    G,k=autos(T,D);C=comp(D);Bs=[basis(c^lincomb(D,(x>>(2*i))&3) for i,c in enumerate(C)) for x in range(1024)]
    seen=set();reps=[]
    for B in Bs:
        if B in seen:continue
        O={B};stack=[B]
        while stack:
            A=stack.pop()
            for g in G:
                S=basis(lincomb(g,a) for a in A)
                if S not in O:O.add(S);stack.append(S)
        seen|=O;reps.append(B)
    assert len(seen)==1024
    return reps,k
