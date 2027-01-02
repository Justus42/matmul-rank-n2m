from itertools import product

def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
  if x&8:x^=11
 return z
MU=[[mul(x,y)for y in range(8)]for x in range(8)]
IV=[0]+[next(y for y in range(1,8)if MU[x][y]==1)for x in range(1,8)]
MASK=sum(1<<(3*i)for i in range(16384))
def xor(xs):
 z=0
 for x in xs:z^=x
 return z
def sc(x,a):
 if not a:return 0
 if a==1:return x
 return xor(((x>>i)&MASK)*MU[a][1<<i]for i in range(3))
def en(x):return sum(a<<(3*i)for i,a in enumerate(x))
def val(x,i):return (x>>(3*i))&7
def base(L):
 P={}
 for a in L:
  while a:
   i=(a.bit_length()-1)//3;b=val(a,i)
   if i in P:a^=sc(P[i],b)
   else:P[i]=sc(a,IV[b]);break
 return P
def rank(L):return len(base(L))
def red(x,P):
 for j in sorted(P,reverse=True):
  if val(x,j):x^=sc(P[j],val(x,j))
 return x
def ker(L):
 P={};K=[]
 for j,a in enumerate(L):
  h=1<<(3*j)
  while a:
   i=(a.bit_length()-1)//3;b=val(a,i)
   if i in P:
    x,y=P[i];a^=sc(x,b);h^=sc(y,b)
   else:P[i]=sc(a,IV[b]),sc(h,IV[b]);break
  if not a:K.append(h)
 return K
def lin(L,h):return xor(sc(x,val(h,i))for i,x in enumerate(L))
def bits(x,n):return en((x>>i)&1 for i in range(n))
