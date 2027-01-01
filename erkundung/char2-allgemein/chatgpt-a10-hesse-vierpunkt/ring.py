# Arithmetic extracted from merged earlier Hesse verifier (Z[w]).
#!/usr/bin/env python3
# Exact arithmetic in Z[w], w^2+w+1=0; fraction-free determinant.
from itertools import combinations
from fractions import Fraction
from math import gcd,isqrt
Z=(0,0);ONE=(1,0);W=(0,1)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 x,y=a;u,v=b;return (x*u-y*v,x*v+y*u-y*v)
def smul(n,a):return (n*a[0],n*a[1])
def norm(a):x,y=a;return x*x-x*y+y*y
def conj(a):x,y=a;return (x-y,-y)
def div(a,b):
 t=norm(b);assert t
 x,y=mul(a,conj(b));assert x%t==0 and y%t==0
 return (x//t,y//t)
def dot(a,b):
 r=Z
 for x,y in zip(a,b):r=add(r,mul(x,y))
 return r
def cross(a,b):return tuple(sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3))
def tens(a,b):return [mul(x,y) for x in a for y in b]
def plus(a,b):return [add(x,y) for x,y in zip(a,b)]
def minus(a,b):return [sub(x,y) for x,y in zip(a,b)]
def det(A):
 A=[r.copy() for r in A];n=len(A);prev=ONE;sign=1
 for k in range(n-1):
  i=next((i for i in range(k,n) if A[i][k]!=Z),None)
  if i is None:return Z
  if i!=k:A[i],A[k]=A[k],A[i];sign=-sign
  d=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):A[i][j]=div(sub(mul(d,A[i][j]),mul(A[i][k],A[k][j])),prev)
   A[i][k]=Z
  prev=d
 return smul(sign,A[-1][-1])
def primes(n):
 a=2;out=[]
 while a*a<=n:
  if n%a==0:
   out.append(a)
   while n%a==0:n//=a
  a+=1
 if n>1:out.append(n)
 return out

