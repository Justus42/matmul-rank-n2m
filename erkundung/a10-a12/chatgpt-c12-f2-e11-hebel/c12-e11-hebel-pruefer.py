#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, product

def span(vectors):
    values = {0}
    for v in vectors:
        values |= {v ^ w for w in values}
    return values

def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            i = v.bit_length() - 1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)

def mul(x, y):
    return (y if x & 1 else 0) ^ ((y << 1) if x & 2 else 0)

def block(X, Y, J):
    a = X | (Y << 2)
    beta = (J >> 1) | ((J & 1) << 1)   # J(v) is beta evaluated at J2 v
    return sum(beta << (2*i) for i in range(4) if (a >> i) & 1)

def linear_change(p, a, b):
    return (mul(a,a) if p & 1 else 0) ^ (mul(a,b) if p & 2 else 0) ^ (mul(b,b) if p & 4 else 0)

def transform_pattern(p, a, b, c, d):
    x, y = linear_change(p & 7, a, b), linear_change(p >> 3, a, b)
    v = [0, x, y, x ^ y]
    return v[c] | (v[d] << 3)

def one_point():
    terms = [set() for _ in range(64)]
    for X,Y,J in product(range(4),range(4),range(1,4)):
        if X or Y:
            terms[mul(X,J)|(mul(Y,J)<<3)].add(block(X,Y,J))
    planes = {tuple(sorted((p,q,p^q))) for p,q in combinations(range(1,64),2)}
    good = set()
    for P in planes:
        S = span(set().union(*(terms[p] for p in P)))
        if {9,144} <= S:
            good.add(P)
    todo, classes = set(good), []
    pairs = list(combinations(range(1,4),2))
    changes = pairs + [p[::-1] for p in pairs]
    while todo:
        seed = min(todo)
        orb = {tuple(sorted(transform_pattern(p,a,b,c,d) for p in seed))
               for a,b in changes for c,d in changes}
        assert orb <= todo
        todo -= orb
        classes.append((seed,len(orb)))
    assert len(planes)==651 and classes==[((2,16,18),3),((2,24,26),18)]
    print("Ein Punkt", len(planes), len(good), classes)

def two_points(same):
    terms = {}
    for X,Y,Z,J,K in product(range(4),repeat=5):
        if len({X,Y,Z}-{0})<2: continue  # Omega: full raw left rank two
        V=Y if same else Z
        p = mul(X,J)|(mul(Y,J)<<3)|(mul(X,K)<<6)|(mul(V,K)<<9)
        t = block(X,Y,J)|(block(X,V,K)<<8)
        if t:
            assert p
            terms.setdefault(p,set()).add(t)
    planes = {tuple(sorted((p,q,p^q))) for p,q in combinations(terms,2)}
    targets = {9,144,9<<8,144<<8}
    best = 0
    for P in planes:
        S = span(set().union(*(terms.get(p,set()) for p in P)))
        best = max(best,len(targets&S))
        assert not targets <= S
    # Covers patterns of rank one as well: every realized nonzero pattern
    # belongs to some enumerated plane, since there is more than one such pattern.
    assert (len(terms),len(planes),best)==((198,17259,2) if same else (429,79052,3))
    print("Zwei Formen, gleicher Punkt",same,len(terms),len(planes),best)

def fano():
    def row(p, ds):
        return sum(1<<j for j,es in enumerate(ds)
                   if all(e==0 or (p>>i)&1 for i,e in enumerate(es)))
    for d,want in [(2,6),(3,7)]:
        mon=[(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
        vals=[row(p,mon) for p in range(1,8)]
        assert rank(vals)==want
        if d==2:
            assert all(rank(s)==6 for s in combinations(vals,6))
            for X,Y in combinations(range(1,8),2):
                support={p for p in range(1,8)
                         if (p&X).bit_count()%2 and (p&Y).bit_count()%2}
                assert len(support)==2
            assert len({tuple(p for p in range(1,8)
                              if (p&X).bit_count()%2 and (p&Y).bit_count()%2)
                        for X,Y in combinations(range(1,8),2)})==21
    print("Fano: Grad 2 Rang 6, Grad 3 Rang 7; alle Zweierstützen spalten")

if __name__=="__main__":
    fano()
    one_point()
    two_points(True)
    two_points(False)
