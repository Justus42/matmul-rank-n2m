import itertools
from fano import *
def mul(a,b):
 z=0
 while b:
  if b&1:z^=a
  b>>=1;a<<=1
  if a&8:a^=11
 return z
def pw(a,n):
 z=1
 for _ in range(n):z=mul(z,a)
 return z
def bxor(xs):
 z=0
 for x in xs:z^=x
 return z
def mat(rows):return sum(x<<(18*i)for i,x in enumerate(rows))
def mm(A,B):
 # columns packed 6 gf8 entries in 18 bits
 return mat(sum(bxor(mul(B>>(18*i+3*j)&7,A>>(18*j+3*k)&7)for j in range(6))<<(3*k)for k in range(6))for i in range(6))
def sc(A,c):return sum(mul(A>>(3*j)&7,c)<<(3*j)for j in range(36))
def gb(xs):
 p={}
 for x in xs:
  while x:
   i=(x.bit_length()-1)//3;a=x>>(3*i)&7
   if i in p:x^=sc(p[i],a)
   else:p[i]=sc(x,pw(a,6));break
 return p
def red(x,p):
 while x:
  i=(x.bit_length()-1)//3
  if i not in p:return x
  x^=sc(p[i],x>>(3*i)&7)
 return x
def proj(v):
 a=[bxor(v[i]for i in range(3)if p>>i&1)for p in range(1,8)]
 # Fourier coefficient by pairing a^{-k}; sum power k is 1 iff multiple7
 return mat(sum(bxor(mul(pw(a[p],j),pw(a[q],7-j)^pw(a[6],7-j))for j in (4,6))<<(3*p)for p in range(6))for q in range(6))
V=[(1,b,c)for b in range(2,8)for c in range(2,8)if rank([1,b,c])==3]
Es=[proj(v)for v in V];assert len(Es)==24
Id=mat(1<<(3*i)for i in range(6))
for v,E in zip(V,Es):
 assert mm(E,E)==E
 E1=proj(tuple(pw(x,2)for x in v));E2=proj(tuple(pw(x,4)for x in v))
 assert E^E1^E2==Id and mm(E,E1)==mm(E,E2)==0
# Scalar row span per fixed point.
def evalrow(E,p):
 return sum((bxor(E>>(18*q+3*j)&7 for j in range(6)) if p==6 else E>>(18*q+3*p)&7)<<(3*q)for q in range(6))
cycles=[];seen=set()
for v in V:
 if v in seen:continue
 cyc=[tuple(pw(x,j)for x in v)for j in (1,2,4)]
 seen.update(cyc);cycles.append(cyc)
print('cycles',len(cycles))

for I in itertools.combinations(range(8),2):
 ee=[proj(v)for i in I for v in cycles[i]]
 rs=[len(gb(evalrow(E,p)for E in ee))for p in range(7)]
 assert sorted(rs)==[3]+[5]*6
 for p in range(7):
  h=sum((p!=q)<<(3*q)for q in range(6))
  assert all(not bxor(mul(evalrow(E,p)>>(3*j)&7,h>>(3*j)&7)for j in range(6))for E in ee)
print('all 28 pairs of cycles: six rows rank 5, one rank 3; all row spans annihilate 1+delta_P')
print('first pair',cycles[:2])
# counterprobe: one cycle insufficient at each point
assert all(len(gb(evalrow(proj(v),p)for v in cycles[0]))==3 for p in range(7))
print('negative: one cycle has row rank 3 at all seven points')
