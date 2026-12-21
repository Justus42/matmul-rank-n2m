#!/usr/bin/env python3
from collections import Counter
from itertools import product
from quot4 import basis, ten

dot=lambda a,b:(a&b).bit_count()%2
P=1
F=[(a,b,a^b) for a in range(1,8) for b in range(1,8) if a!=b]
forms=[f for f in range(1,8) if not dot(f,P)]
line=lambda a,b:tuple(sorted((a,b,a^b)))
def local(T):
    """Minimum forced relations from transverse components of T=P⊗x."""
    if not T:return 0
    K={tuple(t for t in T if dot(forms[i],t[2])) for i in range(3)}-{()}
    if any(len({line(t[0],t[1]) for t in row})<2 for row in K):
        return None
    return (0,1,1,2)[len(K)]
def subsets(L):
    for bits in range(1<<len(L)):
        yield tuple(t for i,t in enumerate(L) if bits>>i&1)
def marked(U,V,N):
    opts=[]
    for a in range(1,8):
        if a==P:continue
        L=[t for t in F if t[0]==a and t[1]!=P]
        opts.append([(T,r) for T in subsets(L) if (r:=local(T)) is not None])
    def dfs(i,T,r):
        if r>U or len(T)>N:return
        if i<len(opts):
            for S,d in opts[i]:yield from dfs(i+1,T+S,r+d)
            return
        if len({t[2] for t in T})<6:return
        rs=[local(tuple(t for t in T if t[1]==b)) for b in range(1,8)]
        if None not in rs and sum(rs)<=V: yield T,r,sum(rs)
    yield from dfs(0,(),0)

def test(T):
    n=len(T)
    # Formal (x_t,y_t). The enforced off-P components of the two tensors
    # are local. The exceptional endpoint relation is explicitly imposed.
    K=[]
    for c in range(2):
      for a in range(1,8):
        for f in forms:
          K.append(sum(1<<(c*n+i) for i,t in enumerate(T) if t[c]==a and dot(f,t[2])))
    for f in (1,2,4):K.append(sum((1<<i)|(1<<(i+n)) for i,t in enumerate(T) if dot(f,t[2])))
    K=basis(K)
    x=[red(1<<i,K) for i in range(n)]
    y=[red(1<<(i+n),K) for i in range(n)]
    E=[];C=[];Bs=[[],[],[]]
    for i,(a,b,c) in enumerate(T):
        for j,(p,u) in enumerate(((a,x[i]),(b,y[i]),(c,x[i]^y[i]))):
            X=ten(p,u,2*n);E.append(X);Bs[j].append(X)
        C.append(ten(b,x[i],2*n))
    rE=len(basis(E))
    if len(basis(E+C))!=rE+n:return False
    if sum(len(basis(B)) for B in Bs)!=rE:return False
    # Lemma H implies at least six nonzero exceptional point contributions.
    nz={p for p in range(1,8) if xors(x[i]^y[i] for i,t in enumerate(T) if t[2]==p)}
    return len(nz)>=6
def red(x,B):
    for i,b in B.items():
        if x>>i&1:x^=b
    return x
def xors(xs):
    a=0
    for x in xs:a^=x
    return a
if __name__=='__main__':
    for U,V in [(11,11),(5,3),(4,4)]:
        H=Counter();G=Counter()
        for T,r,s in marked(U,V,11):
            H[len(T),r,s]+=1
            if test(T):G[len(T),r,s]+=1
        print((U,V),'nach lokal',sorted(H.items()),'nach universell',sorted(G.items()),flush=True)
