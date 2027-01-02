from fano import *
from check import Bker,Blin
def mult(a,b):
 z=0
 while b:
  if b&1:z^=a
  b>>=1;a<<=1
  if a&8:a^=11
 return z
def pw(a,n):
 z=1
 for _ in range(n):z=mult(z,a)
 return z
def tr(a):return a^pw(a,2)^pw(a,4)
def coeff(a):return sum(tr(mult(a,1<<k))<<k for k in range(3))
def seed(cycle):
 for a in range(1,8):
  for g in (1,2,4):
   if cycle:x=mult(a,g^pw(g,4));y=mult(pw(a,3),g^pw(g,2))
   else:x=mult(pw(a,2),g);y=mult(pw(a,3),g)
   yield tensor(a,coeff(x)|(coeff(y)<<3),6)
S=allspaces(6)
assert len(S)==2825
for cycle,expected in [(False,[0,3,6,8,11,14,15]),(True,[0,2,4,6,8,10,11])]:
 D=basis(seed(cycle));mn=[99]*7
 for K in S:
  j=6-(len(K).bit_length()-1)
  kk=[tensor(1<<p,x,6)for p in range(3)for x in basis(K)]
  d=rank(D+kk)-len(kk);mn[j]=min(d,mn[j])
 assert mn==expected
 print('trace' if cycle else 'pair','seed rank',len(D),'quotient minima',mn)
 if not cycle:
  ann=null(D,18);assert len(ann)==3
  assert all(rank([(x>>(6*i))&63 for i in range(3)])==3 for x in range(1<<3) if x for x in [Blin(ann,x)])
  print('pair annihilator: all seven nonzero matrices rank 3')
 else:
  assert mn[6]<12
  print('negative: full six-coefficient trace seed violates 2j')
