from check import *
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
# P n^T uses three row coordinates of P, columns of n.
PNS=[(n,p,ten(p,n,3))for n in range(1,8)for p in range(1,8)if not (p&n).bit_count()%2]
S=basis([x for n,p,x in PNS]);assert len(S)==8
assert all(XOR(x for nn,p,x in PNS if nn==n)==0 for n in range(1,8))
assert all(XOR(x for nn,p,x in PNS if p==P)==0 for P in range(1,8))
D=[ten(p,Bcoords(S,x),8)for n,p,x in PNS];assert rank(D)==14
def Q(v,M):
 c=[sum((M>>(3*i+j)&1)<<i for i in range(3))for j in range(3)]
 return sum(cross(v,x)<<(3*j)for j,x in enumerate(c))|((sum((v>>i&1)*(M>>(4*i)&1)for i in range(3))%2)<<9)
def ell(n):return ((n>>1&1)*(n>>2&1))|(((n&1)*(n>>2&1))<<1)|(((n&1)*(n>>1&1))<<2)
for n,p,x in PNS:
 for v in range(8):
  a=cross(v,p);assert Q(v,x)==sum(a<<(3*j)for j in range(3)if n>>j&1)|(((ell(n)&a).bit_count()%2)<<9)
assert rank(Q(1<<i,M)for M in S for i in range(3))==10
CN=[ten(n,n,3) | (((n==7)*1)<<9)for n in range(1,8)]
assert rank(CN)==7 and XOR(CN)==512
assert Bker([n|(ell(n)<<3)for n in range(1,8)])==[127]
print('canonical flow dims S,D,Q,C,normal-pair',len(S),rank(D),10,rank(CN),6)
