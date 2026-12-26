import sys
from sol import *
from itertools import combinations
from functools import lru_cache
def cross(a,b):
    a0,a1,a2=a&1,(a>>1)&1,(a>>2)&1;b0,b1,b2=b&1,(b>>1)&1,(b>>2)&1
    return ((a1&b2)^(a2&b1))|(((a2&b0)^(a0&b2))<<1)|(((a0&b1)^(a1&b0))<<2)
NSOL={}
for p in range(1,8):
    for q in range(1,8):
        if p==q:continue
        for n in range(8):NSOL[(p,q,cross(p,n),cross(q,n))]=n
KEYS=[(p,q,d) for p in range(1,8) for q in range(1,8) if p!=q for d in (1,2,3)]
def span(vs):
    s={0}
    for v in vs:
        if v not in s:s|={x^v for x in s}
    return frozenset(s)
def subspaces(basis):
    """all subspaces of span(basis) as frozensets, via canonical RREF enumeration"""
    out={frozenset([0])}
    frontier=[frozenset([0])]
    allv=sorted(span(basis))
    while frontier:
        nf=[]
        for S in frontier:
            for v in allv:
                if v in S:continue
                T=frozenset(S|{x^v for x in S})
                if T not in out:out.add(T);nf.append(T)
        frontier=nf
    return out
def basis_of(S):
    b=[];sp={0}
    for v in sorted(S):
        if v not in sp:b.append(v);sp|={x^v for x in sp}
    return b
def allowed(S,K):
    m=[]
    for (p,q,d) in KEYS:
        l=(p,q,p^q)
        if all(dot(wval(w,c,d),l[c])==0 for w in S for c in range(3)):m.append((p,q,d))
    return m
def common_normal(S):
    vals={wval(w,c,d) for w in S for c in range(3) for d in (1,2)}
    vals.discard(0)
    return len(vals)<=1
def capacity(keys):
    by={}
    for p,q,d in keys:by.setdefault((p,q),set()).add(d)
    return sum(min(2,len(span(v)).bit_length()-1) for v in by.values())
if __name__=="__main__":
    from collections import Counter
    tot=Counter()
    for u in (0,1,2):
        O=17+u
        for K,ds,th,ys in types(u):
            for pl,refs in refsets(u,K,ys):
                B=kernel(constraints(K,refs))
                for S in subspaces(B):
                    if len(S)==1 or common_normal(S):continue
                    ks=allowed(S,K)
                    cap=capacity(ks)
                    n=len(S).bit_length()-1
                    tot[(u,th,n,cap>=O-14)]+=1
    for k,v in sorted(tot.items()):print(k,v)
