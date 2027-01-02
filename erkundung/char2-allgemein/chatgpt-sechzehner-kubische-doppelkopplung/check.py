from cubic_y import *
from cubic_price import calc_price
from cubic_colors import check
from collections import Counter
from itertools import product
# each single color's map on box code has exactly the normal-linear kernel
G=[sum(1<<j for j,(n,fr) in enumerate(FR)if fr[c]==P)for P in range(1,8)for c in range(3)]
K=null(G,42);assert len(K)==26
N0=[sum(1<<j for j,(n,fr) in enumerate(FR)if n>>i&1)for i in range(3)]
for psi in (1,2,3):
 V=[xor(C[i]for i in range(42)if z>>i&1)for z in K]
 R=[sum(((x>>j)&1)<<i for i,x in enumerate(V))for j,k in enumerate(KEY)if k[1]==psi]
 J=basis(xor(x for i,x in enumerate(K)if w>>i&1)for w in null(R,len(K)))
 assert tuple(canonical(J))==tuple(canonical(N0))
 print('color',psi,'rank',rank(R),'kernel exactly 3 normal-linear rows')
assert all(xor(x for i,x in enumerate(N0)if k>>i&1).bit_count()==24 for k in range(1,8))
print('counterprobe: seven nonzero invisible normal-linear arrays, support 24')
H=Counter()
for c in product(range(4),repeat=7):
 o,d,r,n=check(c);H[d,r]+=1
assert H=={(0,0):16216,(1,1):168}
print('counterprobe scalar aligned assignments',sorted(H.items()))
for pn in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json'):
 m,T=load(pn);brent(T,m);calc(T,m);calc_price(T,m)
print('OK')
