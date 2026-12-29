"""Finite exact normal-quotient relaxation; no ambient width enumeration."""
from functools import lru_cache
from itertools import product, permutations, combinations_with_replacement
from collections import Counter
import normal
P=range(1,8)
FRAMES=[(p,q) for p in P for q in P if p!=q]
KEYS=[(p,q,t) for p,q in FRAMES for t in (1,2,3)]
ALL=(1<<len(KEYS))-1
def dot(p,q):return normal.dot(p,q)
def rank(a):return normal.rank(a)
def inds(mask):
 while mask:
  b=mask&-mask;yield b.bit_length()-1;mask^=b
def xors(a,b):return tuple(x^y for x,y in zip(a,b))
def path(c,x,y):
 # c missing: c=0 (p=0,q=1), c=1 (1,0), c=2 (1,1)
 return (0,y,x^y) if c==0 else (x,0,x^y) if c==1 else (x,y,0)
def psi(c,x,y):return x^y if c!=1 else 0
def lift(a,b,V):
 if not(a or b):return (0,0,0) if not any(V) else None
 if a and b: c=2;x,y=V[:2]
 elif a: c=1;x,y=V[0],V[0]^V[2]
 else:c=0;x,y=V[1]^V[2],V[1]
 if path(c,x,y)!=V:return None
 return x,y,psi(c,x,y)
