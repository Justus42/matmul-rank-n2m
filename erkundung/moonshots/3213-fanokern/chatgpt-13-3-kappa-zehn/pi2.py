#!/usr/bin/env python3
"""Necessary width-one check for pi'=2, kappa=11, j=12."""
from itertools import combinations
from collections import Counter

def spanrank(xs):
    b = {}
    for x in xs:
        while x:
            i = x.bit_length() - 1
            if i not in b:
                b[i] = x
                break
            x ^= b[i]
    return len(b)

def path(a, b, x, y):
    return a*x | ((b*y) << 3) | (((a^b)*(x^y)) << 6)

def main():
    H = Counter()
    ok = 0
    survivors = Counter()
    strict_survivors=0
    beststrict=0
    best = 0
    D = sorted({tuple(sorted((u,v,u^v))) for u,v in combinations(range(1,256),2)})
    assert len(D)==10795
    for ds in D:
        B = {0,1}
        V = {d<<1|x for d in (0,*ds) for x in B}
        products, omega, ypsilon = [],set(),set()
        for a in range(8):
            for b in range(8):
                if not (a or b):continue
                for x,y in ((1,0),(0,1),(1,1)):
                    z = path(a,b,x,y)
                    if z not in V: continue
                    L,R = a|(b<<3), y|(x<<1)
                    products.append(sum(R<<(2*i) for i in range(6) if L>>i&1))
                    if z>>1:
                        (omega if a and b and a!=b else ypsilon).add((L,z>>1))
        if spanrank(products)!=6: continue
        O,Y = len(omega),len(ypsilon)
        H[O,Y] += 1
        score=O+min(4,Y)
        best=max(best,score)
        beststrict=max(beststrict,O+min(3,Y))
        strict_survivors += O+min(3,Y)>=7
        ok += score>=7
        if score>=7:
            pure = [z for z in V if sum(bool((z>>k)&7) for k in (0,3,6)) == 1]
            shapes=tuple(sum(bool((z>>k)&7) for z in pure) for k in (0,3,6))
            survivors[spanrank(pure),shapes]+=1
    print("Zweiebenen modulo Paarraum:",len(D))
    print("Produktspannrang 6:",sum(H.values()))
    for (O,Y),n in sorted(H.items()):
        print(f"Omega {O}, Y {Y}: {n}")
    print("Maximalzahl aktiver Formen/Defektpaare mit hoechstens vier Y:",best)
    print("Mindestens sieben Paare:",ok)
    print("Hoechstens drei Y: Maximum",beststrict,"mindestens sieben Paare",strict_survivors)
    for (r,shapes),n in sorted(survivors.items()):
        print(f"  Reiner Rang {r}, Nichtnullvektoren der Farben {shapes}: {n}")

if __name__=="__main__":main()
