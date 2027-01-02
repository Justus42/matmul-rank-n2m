from check import A,cross
from framebase import *
# multiplier g on F2^3, represented as F8 = F2[x]/(x^3+x+1).
def g(p):
 z=p<<1
 if p&4:z^=11
 return z
def G(a):return g(a&7)|(g(a>>3)<<3)
def project(a):
 p,q=a&7,a>>3
 return min(a,(q)|(p^q)<<3,(p^q)|(p)<<3)
O=[];unused={project(a)for a in A}
while unused:
 a=min(unused);orbit=[]
 for i in range(7):
  orbit.append(a);unused.remove(project(a));a=G(a)
 O.append(orbit)
assert len(O)==2
AA=sum(O,[])
l=[en(((a>>i)&1)^MU[omega][(a>>(3+i))&1]for a in AA)for i in range(3)]
b=[pm(x,x)for x in l]
N=[en((cross(a&7,a>>3)>>i)&1 for a in AA)for i in range(3)]
P=list(base(pm(x,y)for x in l for y in N).values())
M=list(base(pm(x,y)for x in l for y in b).values())
Q=list(base(pm(x,y)for i,x in enumerate(l)for y in l[i:]).values())
assert len(P)==8 and len(M)==9 and len(Q)==6
def coeff(F,w):
 return [en(xor(MU[val(f,7*j+i)][poww(rho,(7-w)*i)] for i in range(7))for j in range(2))for f in F]
print('weight ranks P,M,Q',[[rank(coeff(F,w))for w in range(7)]for F in (P,M,Q)])
best=[]
for d in range(7):
 for c in range(1,64):
  # diag multiplier χ^d, orbit 2 scaling c
  D=en(poww(rho,d*i)for i in range(7))
  D^=sc(D,c)<<(6*7)
  p=[pm(D,f)for f in P];i=17-rank(p+M)
  best.append((i,d,c))
print('best intersection',max(best), 'hist',__import__('collections').Counter(x[0]for x in best))
