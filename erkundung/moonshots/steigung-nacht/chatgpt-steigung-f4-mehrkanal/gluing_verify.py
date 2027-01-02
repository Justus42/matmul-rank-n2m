from gluing import *
from fractions import Fraction
h=next(h for h in K if len(set((h>>(30*r))&((1<<30)-1)for r in range(len(G))))>1)
fs=[(h>>(30*r))&((1<<30)-1)for r in range(14)]
assert len(set(fs))==14
for j,row in enumerate(Frow):
 ix=[i for i,(_,S)in enumerate(G)if S>>j&1]
 if ix:
  # F4 dot product in packed representation
  def dot(f,q):
   p=prod(f,q);r=0
   for k in range(15):r^=val(p,k)
   return r
  assert len({dot(fs[i],row) for i in ix})==1
xs=[f^(1<<30)for f in fs]
maxrat=Fraction(0)
for mask in range(1,1<<14):
 s=mask.bit_count()
 if s<2:continue
 r=gf_rank(f for i,f in enumerate(xs)if mask>>i&1)
 maxrat=max(maxrat,Fraction(s-1,r-1))
assert maxrat==Fraction(13,9) and gf_rank(xs)==10
print('nonconstant section verified, distinct',len(set(fs)),'max density',maxrat)
