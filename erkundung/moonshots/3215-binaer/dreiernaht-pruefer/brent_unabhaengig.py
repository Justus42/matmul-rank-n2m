#!/usr/bin/env python3
"""Koeffiziententest direkt in den Indizes (i,k),(k',j),(i',j')."""
import json,sys
for p in sys.argv[1:]:
    q=json.load(open(p))
    assert len(set(map(tuple,q)))==len(q)
    m=13
    assert all(0<a<64 and 0<b<1<<(2*m) and 0<c<1<<(3*m) for a,b,c in q)
    n=0
    for i,k in ((i,k) for i in range(3) for k in range(2)):
        for f,j in ((f,j) for f in range(2) for j in range(m)):
            for h,l in ((h,l) for h in range(3) for l in range(m)):
                actual=sum((a>>(2*i+k)&b>>(m*f+j)&c>>(m*h+l))&1 for a,b,c in q)%2
                assert actual==int(i==h and k==f and j==l),(p,i,k,f,j,h,l)
                n+=1
    print(p,'Produkte=',len(q),'Brent-Koeffizienten=',n)
