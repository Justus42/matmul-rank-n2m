"""Finite two/one-relation Fano point capacities."""
from itertools import combinations
from collections import Counter

def echelon(Z):
    P={}
    for x in Z:
        while x:
            i=x.bit_length()-1
            if i in P:x^=P[i]
            else:P[i]=x;break
    return tuple(sorted(P.items(),reverse=True))

def rem(x,P):
    for i,r in P:
        if x>>i&1:x^=r
    return x

def t(p,x,n):
    return sum(x<<(i*n) for i in range(3) if p>>i&1)

def reps(T):
    n=len(T)
    B=echelon([t(p,1<<i,n) for i,p in enumerate(T)]
              +[t(p,(1<<n)-1,n) for p in (1,2,4)])
    Q={}
    for p in range(1,8):
        for x in range(1,1<<n):
            q=rem(t(p,x,n),B)
            if q:Q.setdefault(q,set()).add(p)
    return Q

if __name__=='__main__':
    found=[]
    for n in range(2,8):
        H=Counter();maximum=0
        for T in combinations(range(1,8),n):
            Q=reps(T)
            for P in Q.values():
                maximum=max(maximum,len(P));H[len(P)]+=1
                if len(P)==4:
                    assert n==2 and P==set(range(1,8))-set((*T,T[0]^T[1]))
        found.append(maximum)
        print('Traeger der Einrelation =',n,'Punktmaximum =',maximum,'Histogramm:',dict(sorted(H.items())))
    assert found==[4,3,2,2,2,2]
