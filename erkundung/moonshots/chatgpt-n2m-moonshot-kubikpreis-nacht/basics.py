#!/usr/bin/env python3
"""Exact certificate checker: standard library only. GF(2) vectors as ints."""
import itertools,json
from collections import Counter
from math import comb
from functools import lru_cache

NAMES=('s0','s2','s3','s4','s5')
def pivot(X):
 P={}
 for x in X:
  while x:
   i=x.bit_length()-1
   if i in P:x^=P[i]
   else:P[i]=x;break
 return P
def basis(X):return list(pivot(X).values())
def rank(X):return len(pivot(X))
def reduce(x,P):
 for j in sorted(P,reverse=True):
  if x>>j&1:x^=P[j]
 return x
def kernel(X):
 P={};K=[]
 for j,x in enumerate(X):
  y=1<<j
  while x:
   i=x.bit_length()-1
   if i in P:a,b=P[i];x^=a;y^=b
   else:P[i]=x,y;break
  if not x:K.append(y)
 return K
def lin(X,k):
 v=0
 while k:i=(k&-k).bit_length()-1;v^=X[i];k&=k-1
 return v
def coords(X,y):
 K=kernel(list(X)+[y])
 return next((k^1<<len(X)for k in K if k>>len(X)&1),None)
def ten(x,y,w):
 v=0
 while x:i=(x&-x).bit_length()-1;v^=y<<(i*w);x&=x-1
 return v
def span(B):
 X=[0]
 for b in B:X += [x^b for x in X]
 return X
def trans(X,h):
 R=[0]*h
 for j,x in enumerate(X):
  while x:i=(x&-x).bit_length()-1;R[i]|=1<<j;x&=x-1
 return R
def validspace(F):
 F=set(F);assert 0 in F and len(F)==1<<rank(F) and all(x in set(span(basis(F)))for x in F)
def spaces(dmax=5,n=6):
 S={0:{frozenset([0])}}
 for d in range(1,dmax+1):
  S[d]={frozenset(W|{x^v for x in W})for W in S[d-1]for v in range(1,1<<n)if v not in W}
 return S
def load(f):
 J=json.load(open(f+'.json'))
 def mask(x):return sum(int(v)<<i for i,v in enumerate(sum(x,[])))
 return [tuple(mask(t[k])for k in ('u','v','w'))for t in J]
def literal_tensor(T,b,c):
 v=0
 for a,x,y in T:v^=ten(a,ten(x,y,c),b*c)
 return v
def check_brent(T,m):
 assert len(T)==79*(m//16) and m%16==0 and all(a and x and y for a,x,y in T)
 for a in set(t[0]for t in T):
  R=[t for t in T if t[0]==a]
  assert all(rank([t[z]for t in R])==len(R)for z in [1,2])
 b,c=2*m,3*m;target=0
 for i,j,k in itertools.product(range(3),range(2),range(m)):target^=1<<((2*i+j)*b*c+(j*m+k)*c+i*m+k)
 assert literal_tensor(T,b,c)==target
