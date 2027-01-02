from itertools import product,combinations
from functools import reduce
from operator import xor
XOR=lambda L:reduce(xor,L,0)
# GF(8), polynomial x^3+x+1
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
  if x&8:x^=11
 return z
def inv(x):return next(y for y in range(1,8)if mul(x,y)==1)
def pack(x):return sum(a<<(3*i)for i,a in enumerate(x))
def unpack(x,n):return [(x>>(3*i))&7 for i in range(n)]
MASK=sum(1<<(3*i)for i in range(100000))
def sc(x,a):
 if not a:return 0
 if a==1:return x
 z=0
 for j in range(3):z^=((x>>j)&MASK)*mul(a,1<<j)
 return z
def bas(X):
 D={}
 for x in X:
  while x:
   i=(x.bit_length()-1)//3;a=(x>>(3*i))&7
   if i in D:x^=sc(D[i],a)
   else:D[i]=sc(x,inv(a));break
 return sorted(D.values())
def rank(X):return len(bas(X))
def ker(X):
 D={};K=[]
 for i,x in enumerate(X):
  a=1<<(3*i)
  while x:
   j=(x.bit_length()-1)//3;b=(x>>(3*j))&7
   if j in D:y,c=D[j];x^=sc(y,b);a^=sc(c,b)
   else:D[j]=sc(x,inv(b)),sc(a,inv(b));break
  if not x:K.append(a)
 return K
def combine(X,h):return XOR(sc(x,a)for x,a in zip(X,unpack(h,len(X))))
def inter(A,B):return bas(combine(A,h)for h in ker(A+B))
def weighted(v):
 c=[XOR(a for i,a in enumerate(v)if p>>i&1)for p in range(1,8)]
 return bas(pack([a if j==3 or p>>j&1 else 0 for p,a in enumerate(c,1)])for j in range(4))
vs=[(1,a,b)for a in range(2,8)for b in range(1,8)if b not in (0,1,a,a^1)];Es=[weighted(v)for v in vs];assert len(vs)==24 and set(map(len,Es))=={4}
tri=[]
for i,j,k in combinations(range(len(Es)),3):
 A,B,C=[Es[t]for t in (i,j,k)];AB,AC,BC=inter(A,B),inter(A,C),inter(B,C)
 if list(map(len,(AB,AC,BC)))==[2,2,2] and rank(AB+AC+BC)==6:tri.append((i,j,k))
print('generic v',len(vs),'triple decomposition count',len(tri));print([vs[t]for t in tri[0]] if tri else None)
v=(1,2,4);D=[pack([x for i in range(3)for x in ((1 if p>>i&1 else 0),(XOR(a for j,a in enumerate(v)if p>>j&1) if p>>i&1 else 0))])for p in range(1,8)];print('GF8 pair-template rank',rank(D));
V=[(1,2,4),(1,4,6),(1,6,2)];assert rank([pack(v)for v in V])==3
c=[pack(XOR(x for i,x in enumerate(v)if P>>i&1)for P in range(1,8))for v in V]
assert all(set(unpack(t,7))==set(range(1,8))for t in c)
def pm(a,b):return pack(mul(x,y)for x,y in zip(unpack(a,7),unpack(b,7)))
assert all(pm(c[i],c[i])==c[(i+1)%3]for i in range(3))
assert rank(c+[pm(c[i],c[j])for i,j in combinations(range(3),2)])==6
E=[weighted(v)for v in V];P=[inter(E[i],E[j])for i,j in combinations(range(3),2)]
assert list(map(len,P))==[2,2,2] and rank(sum(P,[]))==6
assert all(rank(E[i]+[c[(i+1)%3],pm(c[i],c[(i+1)%3])])==4 for i in range(3))
# D_v annihilator rank two (two independent outer rows), directly check all 9 lines in GF8^2.
assert rank(D)==5
DK=ker([pack(unpack(r,6)[j]for r in D)for j in range(6)]);assert len(DK)==1
z=unpack(DK[0],6);assert rank([pack(z[::2]),pack(z[1::2])])==2
for x,y in [(1,t)for t in range(8)]+[(0,1)]:
 assert rank([pack(mul(u,x)^mul(v,y)for u,v in zip(unpack(r,6)[::2],unpack(r,6)[1::2]))for r in D])==3
print('Frobenius pair: 3 pair intersections direct; template codim1, rank2 annihilator; all 9 scalar right quotients full')
