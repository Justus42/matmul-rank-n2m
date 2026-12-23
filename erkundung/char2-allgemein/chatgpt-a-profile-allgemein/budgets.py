#!/usr/bin/env python3
"""Integer arithmetic for the profile and pure-three-point relation tests."""
from itertools import combinations_with_replacement
from math import comb

for m in (10,11,12,13):
    j=m-9
    # Formal presentation and maximum-minor compatibility degree.
    print('A',m,'Omega',m+1,'Y',4*m-2,'H',3,'HP1',9,'complement',j,
          'S',2*m-1,'C',3*m,'dimR',j+1,'deg3 kernel',3*(j+1),
          'L18 primitive compatibility degree',j+2)
    lo=(m+2)//2
    triples=[x for x in combinations_with_replacement(range(lo,2*m),3) if sum(x)==2*m-1]
    print(' three-root d triples',triples)
    if m==10:
        # A10 no local proportional pair: each nonzero relation has >=8 active slots.
        # All nonzero plane coordinate classes have size <= n0-8 <=3.
        # A rank-one active node uses all 3 slots of one class, at most one per class.
        for n0 in range(8,12):
            Mmax=n0//3 if n0>=11 else 0
            feasible=[(N,M) for N in range(8,n0+1) for M in range(Mmax+1)
                      if not(N==8 and M>0) and M<=N and 2*N-M<=14]
            assert not feasible
            print(' no-parallel node test active slots',n0,'Mmax',Mmax,'survivors',feasible)
# Degree budgets in B10, h graded degree 0, h' degree 1, supplement degree 2.
for k in (8,9):
    c=10-k
    D=[comb(i+2,2)+comb(i+1,2)+c*comb(i,2) for i in (2,3,4)]
    K=[a-b for a,b in zip(D,[10,19,31])]
    assert K==([1,3,6] if k==8 else [0,0,0])
    print('B10 k',k,'formal dims',D,'kernels',K)
