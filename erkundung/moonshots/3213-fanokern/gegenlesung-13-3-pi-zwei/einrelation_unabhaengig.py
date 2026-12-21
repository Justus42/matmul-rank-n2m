#!/usr/bin/env python3
"""Independent model of one right relation (gap one) in one colour.
Support S (set of Fano points, |S| >= 3); right space R = F2^S / <sum e_P>;
pure tensors P (x) e_P (P in S); classes = (A (x) R) / pure span.
Points of a class z: all Q != 0 with z in Q (x) R + pure, Q (x) x not pure.
Checks: max points per class; for two distinct classes with >= 3 points the
point count of their sum; number of 3-point classes for collinear |S| = 3."""
from itertools import combinations, product
def vec(P,x,s):  # P in 1..7 (bits of A), x in F2^s as int; tensor as int (3*s bits)
    v=0
    for i in range(3):
        if P>>i&1: v|=x<<(i*s)
    return v
def span(gens):
    basis=[]
    for g in gens:
        for b in basis: g=min(g,g^b)
        if g: basis.append(g)
    return basis
def red(v,basis):
    for b in sorted(basis,reverse=True): v=min(v,v^b)
    return v
def model(S):
    s=len(S); one=(1<<s)-1
    rel=[vec(Q,one,s) for Q in range(1,8)]          # A (x) <1> is zero in R
    pure=[vec(P,1<<i,s) for i,P in enumerate(S)]
    base=span(rel+pure)                              # zero in class space
    pts={}
    for Q in range(1,8):
        for x in range(1,1<<s):
            z=red(vec(Q,x,s),base)
            if z: pts.setdefault(z,set()).add(Q)
    return pts
res={}
for k in range(3,8):
    for S in combinations(range(1,8),k):
        pts=model(S)
        big=[z for z,p in pts.items() if len(p)>=3]
        sums=set(len(pts.get(a^b,set())) for a,b in combinations(big,2))
        col = k==3 and (S[0]^S[1])==S[2]
        key=(k,col)
        r=res.setdefault(key,[0,set(),set(),set()])
        r[0]=max(r[0],max(len(p) for p in pts.values()))
        r[1]|=sums; r[2].add(len(big))
        r[3].add(sum(1 for p in pts.values() if len(p)==3))
for (k,col),(m,sums,nb,n3) in sorted(res.items()):
    print('|S|',k,'kollinear' if col else '', 'max Punkte',m,
          'Punkte der Summe zweier >=3-Klassen',sorted(sums),
          'Zahl >=3-Klassen',sorted(nb),'Zahl 3-Punkt-Klassen',sorted(n3))
