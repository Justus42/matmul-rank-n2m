from itertools import product,combinations
from collections import Counter,defaultdict
import json
from field import fbas,fred,ker_col
def basis(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return b
def red(x,b):
 for i in sorted(b,reverse=True):
  if x>>i&1:x^=b[i]
 return x
def dot(x,y):return (x&y).bit_count()%2
def cross(a,b):
 return ((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1))|(((a>>2&1)*(b&1)^(a&1)*(b>>2&1))<<1)|(((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2)
def prod(a,b,n):return sum(b<<(2*n*i) for i in range(6) if a>>i&1)
def pm(l,t):return (t if l&1 else 0)^((t<<3) if l&2 else 0)
def lin(b,i,n):return (b>>i&1)|((b>>(n+i)&1)<<1)
def W(a,b,pts,ids,n):
 return sum(pm(lin(b,i,n),cross(a&7,p)|(cross(a>>3,p)<<3))<<(9*j) for j,(p,i) in enumerate(zip(pts,ids)))
def f4(l):return l # z=omega, 1,omega,1+omega
def m4(a,b):
 t=0
 if b&1:t^=a
 if b&2:t^=(a<<1)^(7 if a&2 else 0)
 return t
def minor(L,M):
 return all(m4(l,n)^m4(m,k) for (l,m),(k,n) in combinations(zip(L,M),2))
def gcoord(i,wb):return i
