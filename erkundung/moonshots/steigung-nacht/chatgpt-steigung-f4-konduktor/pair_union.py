from model import A,cross
from itertools import product
# F64 x^6+x+1
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
  if x&64:x^=67
 return z
def poww(x,n):
 z=1
 for _ in range(n):z=mul(z,x)
 return z
def rank(X):
 P={}
 for a in X:
  a=list(a)
  for i in range(len(a)):
   s=a[i]
   if not s:continue
   if i in P:a=[x^mul(s,y)for x,y in zip(a,P[i])]
   else:
    iv=poww(s,62);P[i]=[mul(iv,x)for x in a];break
 return len(P)
def xor(seq):
 a=0
 for x in seq:a^=x
 return a
def dot(x,y):return xor(mul(a,b)for a,b in zip(x,y))
omega=next(x for x in range(2,64)if mul(x,x)^x^1==0)
L=[[(a>>i&1)^mul(omega,a>>(i+3)&1)for i in range(3)]for a in A]
Lb=[[mul(x,x)for x in l]for l in L]
N=[[(cross(a&7,a>>3)>>i)&1 for i in range(3)]for a in A]

assert poww(2,63)==1 and poww(2,21)!=1 and poww(2,9)!=1
assert omega in (58,59) or (mul(omega,omega)^omega^1)==0
assert len({poww(2,i) for i in range(63)})==63

def kercomb(rows):
 P={};K=[]
 for j,a in enumerate(rows):
  a=list(a);c=[0]*len(rows);c[j]=1
  for i in range(len(a)):
   s=a[i]
   if not s:continue
   if i in P:
    p,d=P[i];a=[u^mul(s,z)for u,z in zip(a,p)];c=[u^mul(s,z)for u,z in zip(c,d)]
   else:
    iv=poww(s,62);P[i]=[mul(iv,z)for z in a],[mul(iv,z)for z in c];break
  if not any(a):K.append(c)
 return K
def inter(X,Y):
 return [[xor(mul(c[j],X[j][i])for j in range(len(X)))for i in range(42)]for c in kercomb(X+Y)]
def pm(x,y):return [mul(a,b)for a,b in zip(x,y)]
def div(x,y):return pm(x,[poww(a,62)for a in y])
Q=[[mul(l[i],l[j])for l in L]for i in range(3)for j in range(i,3)]
QB=[[mul(l[i],l[j])for l in Lb]for i in range(3)for j in range(i,3)]
M=[[mul(l[i],b[j])for l,b in zip(L,Lb)]for i in range(3)for j in range(3)]
P=[[mul(l[i],n[j])for l,n in zip(L,N)]for i in range(3)for j in range(3)]
PB=[[mul(l[i],n[j])for l,n in zip(Lb,N)]for i in range(3)for j in range(3)]

pairs=[([31,17,56],[55,42,56]),([3,9,21],[45,30,17]),([41,56,34],[57,24,31]),([34,57,27],[51,22,46]),([47,63,38],[30,5,28])]
J2=[];J0=[]
C_N=[[n[i]for n in N]for i in range(3)]
# use same explicit g identities, now over F64
coeff=[[omega,0,0,0,1,1,0,1,0],[1,0,1,omega,0,1,1,0,0],[1,1,0,1,0,0,omega^1,1,0]]
G=[]
for j,l in enumerate(L):
 f=[xor(mul(c,z[j])for c,z in zip(row,P))for row in coeff]
 i=next(i for i,a in enumerate(l)if a);g=mul(f[i],poww(l[i],62));assert all(mul(g,a)==b for a,b in zip(l,f));G.append(g)
CN=C_N+[G]
for v,w in pairs:
 x=[dot(v,l)for l in L];y=[dot(w,l)for l in L]
 xb=[dot(v,l)for l in Lb];yb=[dot(w,l)for l in Lb]
 q=[mul(a,d)^mul(b,c)for a,b,c,d in zip(x,y,xb,yb)]
 assert all(q) and all(x) and all(y)
 xy=pm(x,y)
 I2=inter([pm(x,f)for f in P],[pm(y,f)for f in P])
 I0=inter([pm(x,f)for f in PB],[pm(y,f)for f in PB])
 j2=[div(f,xy)for f in I2];j0=[div(f,xy)for f in I0]
 assert rank(j2)==5 and rank(j0)==3
 assert rank(j2+CN)==5
 J2+=j2;J0+=j0
 print("valid pair",v,w,"ranks",rank(j2),rank(j0))
f=[dot([1,4,16],n)for n in N];assert all(f)
j2=[pm(f,z)for z in J2];j0=[pm(f,z)for z in J0]
s2=rank(j2)+rank(M)-rank(j2+M)
s0=rank(j0)+rank(QB)-rank(j0+QB)
assert s2+s0==10
# independent check by computing an explicit intersection basis
assert rank(inter(j2,M))==s2 and rank(inter(j0,QB))==s0
assert rank(inter(j2,M)+inter(j0,QB))==10
print("five-pair union phase ranks",rank(J2),rank(J0),"mixed and conjugate quad intersections",s2,s0,"total 10")
# counterprobe: bad pair x=y gives no valid q0.
v=pairs[0][0];x=[dot(v,l)for l in L];xb=[dot(v,l)for l in Lb]
assert all(a==0 for a in [mul(xj,bj)^mul(xj,bj)for xj,bj in zip(x,xb)])
print("dependent pair rejected")
