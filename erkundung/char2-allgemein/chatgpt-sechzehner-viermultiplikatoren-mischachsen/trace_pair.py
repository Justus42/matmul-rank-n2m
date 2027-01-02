import gf8 as F
from itertools import product
# For h in a pure color, compare own-color group sums in a lambda=a² mu.
# P·gamma_1=(v·P)(P·gamma_2) with v=(1,2,4), encoded points P=1..7.
V=list(product(range(8),repeat=3))
def ev(x,p):return F.xor(x[i]for i in range(3)if p>>i&1)
A={tuple(ev(x,p)for p in range(1,8)):x for x in V};J=[]
for y in V:
 z=tuple(F.mul(p,ev(y,p))for p in range(1,8))
 if z in A:J.append((A[z],y))
assert set(J)=={(tuple(F.mul(s,F.mul(v,v))for v in (1,2,4)),tuple(F.mul(s,v)for v in (1,2,4)))for s in range(8)}
print('pure trace pair: 512 second coefficients tested, kernel exactly dimension one over F8')
