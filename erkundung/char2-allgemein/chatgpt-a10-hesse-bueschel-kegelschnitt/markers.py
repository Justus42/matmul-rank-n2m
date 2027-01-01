# Explicit fixed Hesse geometry, uniform in char !=3. Imported from earlier
# uniform caps normal form, no enumeration of points of an ambient finite field.
from itertools import combinations
from ring import Z,ONE,W,mul,neg,dot,cross,norm,primes
mu=[ONE,W,mul(W,W)]
B=[(ONE,Z,neg(u)) for u in mu]+[(ONE,neg(u),Z) for u in mu]+[(Z,ONE,neg(u)) for u in mu[1:]]
D=[(ONE,Z,Z)]+[(u,ONE,ONE) for u in mu]
L=[(Z,ONE,Z),(Z,Z,ONE)]+[(ONE,u,v) for u in mu for v in mu if u!=v]
S=[(ONE,Z,Z)]+[(ONE,u,u) for u in mu]
Pstar=(Z,ONE,neg(ONE));M=B+D
mask=lambda p,n:sum(1<<i for i,x in enumerate(p) if dot(x,n)==Z)
true=[mask(M,l) for l in L]; non=sorted({mask(M,cross(p,q)) for p,q in combinations(M,2)}-set(true))
non+= [1<<i for i in range(12)]+[0]
cls=[0,0]+[1+mu.index(mul(u,v)) for u in mu for v in mu if u!=v]
assert len(true)==8 and len(non)==26
