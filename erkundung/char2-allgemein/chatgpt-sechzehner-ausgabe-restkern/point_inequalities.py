"""Exact scalar symbol and independent finite checks of point rank inequalities."""
import weighted as K,verify as B
from itertools import combinations,product
import random
h=[1,3,4,4,0,0,7];M=[K.pack(K.XOR(h[P-1]for P in range(1,8)if P>>k&1 and(j==0 or P>>(j-1)&1))for k in range(3))for j in range(4)];L=K.ker(M);assert len(L)==1
x=K.unpack(L[0],4);f=[x[0]^K.XOR(x[j+1]for j in range(3)if P>>j&1)for P in range(1,8)];assert all(f)
print('symbol',M,'kernel',x,'affine values',f)
def spaces(n):
 for r in range(n+1):
  for piv in combinations(range(n),r):
   free=[(i,j)for i,p in enumerate(piv)for j in range(p)if j not in piv]
   for h in range(1<<len(free)):
    D=[1<<p for p in piv]
    for k,(i,j)in enumerate(free):
     if h>>k&1:D[i]|=1<<j
    yield D
def test(m,W):
 d=B.rank(B.ten(P,x,m)for P,U in enumerate(W,1)for x in U);a=len(B.null(sum((B.null(U,m)for U in W),[]),m));L=B.null([B.ten(P,y,m)for P,U in enumerate(W,1)for y in B.null(U,m)],3*m);h=len(L);j=B.rank((x>>(k*m))&((1<<m)-1)for x in L for k in range(3));assert sum(map(len,W))<=2*d+a;assert h+j<=d+a
for W in product(list(spaces(1)),repeat=7):test(1,W)
for W in product(list(spaces(2)),repeat=7):test(2,W)
print('point rank tested all 128 and 78125 arrangements for widths 1,2')
rng=random.Random(67)
for m in (3,4,6,9,13):
 for z in range(500):test(m,[B.basis(rng.randrange(1,1<<m)for j in range(rng.randrange(m+1)))for P in range(7)])
print('higher width controls 2500; both inequalities hold')
