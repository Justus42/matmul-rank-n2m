#!/usr/bin/env python3
"""Exakte Aufzählung der lokalen 3-Koordinaten-Büschel; kein Brent-Test."""
from collections import Counter
from itertools import combinations, permutations

def bspan(vs):
    s = {0}
    for v in vs:
        s |= {x ^ v for x in s}
    return frozenset(s)

def spaces():
    cur = {frozenset({0})}
    for _ in range(7):
        yield from cur
        cur = {s | frozenset(x ^ v for x in s) for s in cur
               for v in range(1,64) if v not in s}

def basis(s):
    out = []
    b = bspan(out)
    for x in sorted(s):
        if x not in b:
            out.append(x)
            b = bspan(out)
    return out

def mul(a,b):
    c = 0
    while b:
        if b & 1:
            c ^= a
        a <<= 1
        b >>= 1
    return c

def prod(vs):
    out = 1
    for v in vs:
        out = mul(out,v)
    return out

def coord(p,i):
    return ((p>>i)&1) | (((p>>(i+3))&1)<<1)

def rankp(b):
    for k in range(min(3,len(b)),0,-1):
        for cols in combinations(b,k):
            for rows in combinations(range(3),k):
                d = 0
                for perm in permutations(rows):
                    d ^= prod(coord(p,i) for p,i in zip(cols,perm))
                if d:
                    return k
    return 0

def rawrank(b):
    return len(bspan([p&7 for p in b]+[p>>3 for p in b])).bit_length()-1

c = Counter()
for s in spaces():
    b = basis(s)
    r, k = rawrank(b), rankp(b)
    c[r,k] += 1
    if r == 2 and k == 1:
        assert len(b) == 1
assert sum(c.values()) == 2825
print("r_raw r_q Anzahl")
for (r,k),n in sorted(c.items()):
    print(r,k,n)

for name, ps, ann in [
        ("raw2_q1", [2+8], [1,2,0]),
        ("raw3_q2_Grad1", [2+8,4], [1,2,0]),
        ("raw3_q2_Grad2", [2+8,4+16], [1,2,4])]:
    b = basis(bspan(ps))
    for p in b:
        val = 0
        for i in range(3):
            val ^= mul(ann[i],coord(p,i))
        assert not val
    # Der Annullator hat erste Komponente 1; damit ist er primitiv.
    print(name, "Paare", ps, "Ränge", rawrank(b), rankp(b), "Annullator",ann)
