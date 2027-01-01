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
def Fv(P,h,i):
 X,Y,Zz=P;f,g=h
 if i==0:return mul(f,add(sub(smul(3,mul(X,X)),smul(3,mul(X,Zz))),mul(Zz,Zz)))
 return add(neg(mul(f,mul(Y,Y))),mul(g,sub(mul(X,X),mul(X,Zz))))
# Full 21 coords, remove duplicated off-diagonals for symmetric H components.
# Keep all 21 to maintain independent certificate using explicit tensor rows.
mu=[ONE,W,mul(W,W)]
lines=[((ONE,Z,Z),(Z,ONE)),((neg(ONE),Z,ONE),(Z,ONE))]
for a,b in [(a,b) for a in mu for b in mu if a!=b]:
 lines.append(((sub(a,b),ONE,b),(ONE,smul(-3,mul(a,b)))))
def path(N,h):
 u,v,w=N;assert norm(u)
 a=(neg(v),u,Z);b=(neg(w),Z,u);hs=[mul(u,x) for x in h]
 x=Fv(a,h,0);y=neg(Fv(b,h,1))
 q=tens(a,hs)+[x];p=[neg(v) for v in tens(b,hs)]+[y]
 z=tens(a,q);l=minus(tens(b,q),tens(a,p));n=[neg(x) for x in tens(b,p)]
 # independently check all six binary coeffs from F; no division by 2
 for j in range(2):
  fa=Fv(a,hs,j);fb=Fv(b,hs,j);fab=sub(sub(Fv(plus(a,b),hs,j),fa),fb)
  assert fa==mul(a[j+1],x) and fb==neg(mul(b[j+1],y)) and fab==sub(mul(b[j+1],x),mul(a[j+1],y))
 return [z,l,n]
paths=[path(*L) for L in lines]
sets=set()
for i,j in combinations(range(8),2):
 P=cross(lines[i][0],lines[j][0]);assert any(norm(x) for x in P)
 sets.add(tuple(k for k in range(8) if dot(lines[k][0],P)==Z))
# For a field of characteristic not 3 the incidences do not change:
# check every nonzero determinant of three lines has norm supported at 3.
def only3(v):
 while v and v%3==0:v//=3
 return v==1
nt=0
for i,j,k in combinations(range(8),3):
 d=dot(lines[k][0],cross(lines[i][0],lines[j][0]));
 if d!=Z:assert only3(norm(d));nt+=1
assert sorted(map(len,sets))==[2]*4+[3]*8
print('eight ordinary lines, incidences 4 doubles / 8 triples; nonzero triple determinants:',nt)
# reduction mod p in F_p or F_p[w] (where w primitive cubic root).
def mod(a,p):return (a[0]%p,a[1]%p)
def ops(p,w=None):
 if w is None:
  cv=lambda a:mod(a,p)
  m=lambda a,b:mod(mul(a,b),p)
  s=lambda a,b:mod(sub(a,b),p)
  inv=lambda a:mod(smul(pow(norm(a)%p,-1,p),conj(a)),p)
 else:
  cv=lambda a:(a[0]+a[1]*w)%p
  m=lambda a,b:a*b%p;s=lambda a,b:(a-b)%p;inv=lambda a:pow(a,-1,p)
 return cv,m,s,inv

def pivots(rows,p,w=None):
 cv,m,s,inv=ops(p,w);A=[[cv(x) for x in r] for r in rows];ids=list(range(len(A)));R=[];C=[];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A)) if A[i][j]!=cv(Z)),None)
  if i is None:continue
  A[i],A[r]=A[r],A[i];ids[i],ids[r]=ids[r],ids[i]
  R.append(ids[r]);C.append(j);t=inv(A[r][j]);A[r]=[m(t,x) for x in A[r]]
  for i in range(r+1,len(A)):
   t=A[i][j]
   if t!=cv(Z): A[i]=[s(x,m(t,y)) for x,y in zip(A[i],A[r])]
  r+=1
  if r==len(A):break
 return R,C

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

def certify(rows,target):
 R,C=pivots(rows,7,2);assert len(R)==target
 d=det([[rows[i][j] for j in C] for i in R]);assert d!=Z
 P=primes(norm(d));bad=[]
 for p in P:
  if p==3:continue
  roots=[i for i in range(p) if (i*i+i+1)%p==0]
  for w in roots or [None]:
   if len(pivots(rows,p,w)[0])!=target:bad.append((p,w))
 return d,P,bad
for I in sorted(sets):
 rows=sum((paths[i] for i in range(8) if i not in I),[])
 d,P,bad=certify(rows,13)
 print('omit',I,'det',d,'norm prime factors',P,'exceptional failures',bad)
 assert not bad
# Counterprobe: omitting three lines in a nonconcurrent triple CAN lower the rank.
vals={}
for I in combinations(range(8),3):
 r=len(pivots(sum((paths[i] for i in range(8) if i not in I),[]),7,2)[0]);vals[r]=vals.get(r,0)+1
print('arbitrary three omitted:',sorted(vals.items()));assert vals.get(12)==48 and vals.get(13)==8
# Counterprobe: the two classes through P* are not part of this test;
# if just one genuine line is lost, uniform off-point saturation can fail.
for I in sorted(sets):
 for j in range(8):
  if j not in I:
   rows=sum((paths[i] for i in range(8) if i not in I and i!=j),[])
   r=len(pivots(rows,7,2)[0]);
   if r<13:print('loss of required line',j,'at',I,'rank',r);break
 else:continue
 break
assert r<13
