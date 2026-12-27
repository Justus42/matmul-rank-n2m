"""Exact pure-lift stress test, no alleged 74er. A rank-14 common image with h=7."""
from itertools import product
from functools import reduce
from operator import xor
def rank(xs):return len(basis(xs))
def basis(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return d
def red(x,d):
 for k in sorted(d,reverse=True):
  if x>>k&1:x^=d[k]
 return x
def ker(rows,n):
 d=basis(rows);out=[]
 for j in range(n):
  if j in d:continue
  x=1<<j
  for k in sorted(d):
   if (x&d[k]).bit_count()%2:x|=1<<k
  out.append(x)
 return out
def span(bs):
 out=[0]
 for b in bs:out += [x^b for x in out]
 return out
def tp(p,x,n):return reduce(xor,(x<<(n*i) for i in range(3) if p>>i&1),0)
def cross(a,b):return sum((((a>>j&1)*(b>>k&1))^((b>>j&1)*(a>>k&1)))<<i for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def col(x,j):return sum((x>>(5*i+j)&1)<<i for i in range(3))
def isdiag(p):return p in (1,2,4)
def pure(p,x):return all(cross(p,col(x,j))==0 for j in range(5)) and all(cross(p,col(x,3)&(1<<j))==0 for j in range(3))
R=sum(1<<(5*i+i) for i in range(3))
X=ker([R],15);assert len(X)==14
# coordinate X' is in F2^15, original X adds missing k at bit15
Xset=span(X); L={p:[x for x in Xset if pure(p,x)] for p in range(1,8)}
L={p:list(basis(v).values()) for p,v in L.items()}
print('h7 pure dims',[len(L[p]) for p in range(1,8)])
# select independent projected pure directions, with a vector at each p=1,2
A=[]
for p in range(1,8):
 for x in L[p]:
  if red(tp(p,x,15),basis(tp(q,y,15) for q,y,c in A)):
   A.append((p,x,2)) # pair-colour z0z1
assert len(A)==23
assert rank(tp(p,x,15) for p,x,c in A)==23
for p in [1,2]:
 x=next(x for q,x,c in A if q==p)
 A.append((p,x^1<<15,3)) # different pair-colour z0(z0+z1)
def raw(p,x,c,n):
 v=tp(p,x,n)
 return reduce(xor,(v<<(3*n*i) for i in range(3) if c>>i&1),0)
assert len(A)==25
v=[tp(p,x,16) for p,x,c in A];vp=[tp(p,x&32767,15) for p,x,c in A]
r=[raw(p,x,c,16) for p,x,c in A];rp=[raw(p,x&32767,c,15) for p,x,c in A]
assert rank(v)==25 and rank(vp)==23 and rank(r)==rank(rp)==25
# l=e2 functional: every lifted tau has coefficient on k only in ker l.
assert not any((x>>15&1) and p&4 for p,x,c in A)
# No transporter preserving these directions and nonzero on k (linear equations, all F2).
rows=[]
for p,x,c in A:
 for n in range(1,8):
  if (n&p).bit_count()%2==0:rows.append(tp(n,x,16))
K=ker(rows,48)
assert all(not ((z>>15&1)|(z>>31&1)|(z>>47&1)) for z in K)
print('lift model: B',rank(v),'B*',rank(vp),'raw loss',rank(r)-rank(rp),'G* space',len(K),'nonzero on k',0)
print('tau blocks',A)
# Deliberate false same-colour identification exposes both lost directions in raw.
r0=[raw(p,x,2,16) for p,x,c in A];r0p=[raw(p,x&32767,2,15) for p,x,c in A]
assert rank(r0)-rank(r0p)==2
print('same-colour false control: raw loss 2')
# Universal product check on projected h7 model: H(v) with D=diag(1,z,z^2),
# four other H generators constant. Direct polynomial coefficient constraints.
def lift(b,bs):return reduce(xor,(x for i,x in enumerate(bs) if b>>i&1),0)
def polynomial(a,b):
 x0=lift(b&((1<<14)-1),X); x1=lift(b>>14,X)
 a0=a&7;a1=a>>3; out=0;sh=0
 for j in [0,1,2,4,3]:
  w0=col(x0,j);w1=col(x1,j)
  if j==3:
   W=[0]*4
   for i in range(3):
    W[i]^=w0&(1<<i);W[i+1]^=w1&(1<<i)
  else:W=[w0,w1]
  cs=[0]*(len(W)+1)
  for i,v in enumerate(W):cs[i]^=cross(a0,v);cs[i+1]^=cross(a1,v)
  for c in cs:out|=c<<sh;sh+=3
 return out
def prod(a,b):
 # b rho rows swapped for target
 b=(b>>14)|((b&((1<<14)-1))<<14)
 return reduce(xor,(b<<(28*i) for i in range(6) if a>>i&1),0)
P=[]
for a in range(1,64):
 cols=[polynomial(a,1<<j) for j in range(28)]
 rows=[sum(((c>>i)&1)<<j for j,c in enumerate(cols)) for i in range(max(c.bit_length() for c in cols))]
 for b in ker(rows,28):P.append(prod(a,b))
goals=[(1<<(28*i+j))^(1<<(28*(i+3)+14+j)) for i in range(3) for j in range(14)]
D=basis(P);z=len(D)+42-rank(list(D.values())+goals)
print('h7 projected universal Brent target dimension',z,'of 42')
# This is only an abstract pure-lift stress case; even a full upper span is not a length-74 procedure.
# The formal extra relation l*j = x0*x1*h3 is compatible with all the pure
# lifted blocks above, and all 45 direct square channels in the formal module.
for p,x,c in A:
    lam=col(x&32767,3)
    # h3 on y = scalar at p, provided h3(y) parallel p
    if p&3==3:
        assert lam==0
    assert (not (p&4)) or not (x>>15&1)
def mons(d):return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
e=[(1,0,0),(0,1,0),(0,0,1)]
def module(d):
 keys=[(h,m) for h in range(5) for m in mons(d)]+[(5,m) for m in mons(d-1)]
 idx={k:i for i,k in enumerate(keys)}
 R=[]
 for m in mons(d-1):
  R.append(sum(1<<idx[i,plus(m,e[i])] for i in range(3)))
 if d>=2:
  for m in mons(d-2):
   R.append((1<<idx[5,plus(m,e[2])])^(1<<idx[3,plus(m,(1,1,0))]))
 return idx,R
for deg,n in [(1,15),(2,29),(3,47)]:
 idx,rr=module(deg);assert len(idx)-rank(rr)==n
idx,rr=module(3);i1,_=module(1)
squares=[1<<idx[h,plus(m,plus(e[i],e[i]))] for h,m in i1 for i in range(3)]
assert rank(rr+squares)-rank(rr)==45
print('formal module and square channels: 15 29 47; 45 direct')
# Actual theta-drei T model at the NEW threshold 23. Universal projected
# Brent span passes, but the complete polynomial/line filter later rejects it.
T=(17,1152,65825,131072)
local={p:ker([reduce(xor,[(t>>(6*i))&63 for i in range(3) if p>>i&1],0) for t in T],6) for p in range(1,8)}
L={p:[tp(p,x,6) for x in local[p]] for p in range(1,8)}
a=[]
for p in range(1,8):
 for x in L[p]:
  if red(tp(p,x,18),basis(tp(q,y,18) for q,y,c in a)):a.append((p,x,2))
assert len(a)==23
pp=sorted({p for p,x,c in a})[:2]
assert len(pp)==2
for p in pp:
 x=next(x for q,x,c in a if q==p);a.append((p,x^1<<18,3))
assert rank(tp(p,x,19) for p,x,c in a)==25
assert rank(tp(p,x&((1<<18)-1),18) for p,x,c in a)==23
assert rank(raw(p,x,c,19) for p,x,c in a)==rank(raw(p,x&((1<<18)-1),c,18) for p,x,c in a)==25
# if a transporter preserved all pairs, the two differences force G(k)=0
for p in pp:
 y0,y1=[x for q,x,c in a if q==p][:1]+[x for q,x,c in a if q==p and x>>18&1]
 assert y0^y1==1<<18
assert pp[0]!=pp[1]
print('actual T stress model',T,'local loss points',pp,'B=25, B*=23, raw_loss=0, G*(k)=0')
print('T blocks',a)
