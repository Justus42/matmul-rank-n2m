"""Independent explicit V_K test on every emitted terminal graph triple."""
from itertools import product
from collections import Counter
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent.parent/'work'
T=[[sum(k<<(2*i) for i in range(3) if p>>i&1) for k in range(4)] for p in range(8)]
O=[(T[p][x],T[q][y],T[p^q][x^y]) for p in range(1,8) for q in range(1,8) if p!=q for x in range(4) for y in range(4) if x or y]
def binaryspace(s):
    if 0 not in s or len(s)&(len(s)-1):return False
    return all(x^y in s for x in s for y in s)
def vals(mask):
    return [i for i in range(64) if mask>>i&1]
def dim(s):assert len(s)>0 and len(s)&(len(s)-1)==0;return len(s).bit_length()-1
def check(line):
    theta,os,*v=map(int,line.split());D=v[:3];n=v[3];classes=set(v[4:4+n]);tail=v[4+n:];G=[tail[4*c:4*c+4] for c in range(3)]
    Omax,z=tail[-2:]
    lookup=[{} for _ in range(3)]; aug=[]
    for c in range(3):
        for l,g in enumerate(G[c]):
            for x in vals(g):
                assert x not in lookup[c]
                lookup[c][x]=l
        s={x|(l<<6) for x,l in lookup[c].items()}
        assert binaryspace(s)
        aug.append(s)
    k=tuple(dim(g) for g in aug);u=tuple(D[c]-k[c] for c in range(3))
    assert sum(k)==theta+3 and sum(u)==24 and min(u)>=6
    # V_K: explicitly enumerate all tuples in the three graphs.
    V=[(x,y,w) for x,y,w in product(*(list(g) for g in lookup)) if (lookup[0][x]|lookup[1][y]<<2|lookup[2][w]<<4) in classes]
    assert len(V)<=8 and len(V)&(len(V)-1)==0
    for a in range(1,4):
        t=set(T[p][a] for p in range(8))
        assert sum(x in t and y in t and w in t for x,y,w in V)<=2
    B=[vals(G[c][0]) for c in range(3)]
    assert len({x^y^w for x,y,w in product(*B)})==len(B[0])*len(B[1])*len(B[2])
    # Explicitly test every K-only Ω, not just quotient dimension.
    count=sum(x in lookup[0] and y in lookup[1] and w in lookup[2] and (lookup[0][x]|lookup[1][y]<<2|lookup[2][w]<<4) in classes for x,y,w in O)
    assert count==z==0
    # verify the arithmetic of B' without using the same floor formula
    caps=[]
    for uc in u:
        s=max(t for t in range(5) if 9*t<=2*uc-12)
        caps.append(2*(uc+s))
    assert min(16,*caps)==Omax and Omax<os
    return theta,k,Omax,count
if __name__=='__main__':
    for name in ('h4','h5','u1'):
        rows=(ROOT/(name+'.cert')).read_text().splitlines()
        C=Counter()
        for line in sorted(set(rows)):
            C[check(line)]+=1
        print(name,len(rows),'unique',sum(C.values()),'hist',sorted(C.items()))
