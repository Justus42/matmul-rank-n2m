"""Verify the finite rank-inequality certificate over the Singer weight lattice.
No LP solver, pure Python integer/rational arithmetic."""
import json
from fractions import Fraction
from collections import Counter
from functools import lru_cache
from pathlib import Path
from scalar import *
# String of seven digits in {0(empty),1..3 slopes,4(plus),5(minus),6(full)}.
pw=[7**i for i in range(7)]
def dec(a):return tuple((a//p)%7 for p in pw)
def enc(A):return sum(x*p for x,p in zip(A,pw))
@lru_cache(None)
def can(a):
 A=dec(a);o=[]
 for d in range(7):
  for c in range(3):
   for f in (1,2,4,8,16,32):
    for s in (0,1):
     T=[0]*7
     for i,x in enumerate(A):
      if 1<=x<=3:x=1+(((1 if not s else -1)*f*(x-1)+c)%3)
      elif s and x in (4,5):x=9-x
      T[(f*i+d)%7]=x
     o.append(enc(T))
 return min(o)
def dim(a):return sum(0 if x==0 else 2 if x==6 else 1 for x in dec(a))
def meet(a,b):return enc(x if x==y or y==6 else y if x==6 else 0 for x,y in zip(dec(a),dec(b)))
def join(a,b):return enc(x if x==y or y==0 else y if x==0 else 6 for x,y in zip(dec(a),dec(b)))
# actual scalar code weight components; normalizing common slope gives a lattice representative.
LOG={poww(2,i):i for i in range(63)}
def code(F):
 ret=[]
 for w in range(7):
  B=base(coeff(F,w));r=len(B)
  if r==2:ret.append(6)
  elif r==0:ret.append(0)
  else:
   x=next(iter(B.values()));assert val(x,0) and val(x,1)==1
   ret.append(7+LOG[val(x,0)])
 assert sum(2 if x==6 else int(x>=7)for x in ret)==len(F)
 c=next(x-7 for x in ret if x>=7)
 assert all((x-7-c)%21==0 for x in ret if x>=7)
 return enc(x if x<7 else 1+((x-7-c)%63)//21 for x in ret)
Pcode=code(P);Mcode=code(M);Qcode=code(Q)
D=json.loads(Path('singer_axes_exact.json').read_text())
assert can(Pcode)==can(D['P'])
# M target from reported scalar rank data.
Mtarget=enc((0,6,6,1,6,1,1))
assert can(Mcode)==can(Mtarget)
assert can(Qcode)==can(enc((0,1,2,2,3,1,3)))
swap=tuple(range(7,14))+tuple(range(7))
def sw(F):return [en(val(f,j)for j in swap)for f in F]
assert rank([pm(f,f)for f in P]+sw(P))==8
assert rank(M+sw(M))==9
assert rank([pm(f,f)for f in Q]+sw(Q))==6
print('actual scalar weights and orbit-swap invariance verified')
def verify(terms,goal=True):
 C=Counter();rhs=Fraction(0)
 for v,(tag,rep),h in terms:
  x=Fraction(v);assert x>=0
  if tag=='diamond':
   a,b,i,j=rep
   assert i==meet(a,b) and j==join(a,b) and h==0
   assert dim(a)==dim(b)==dim(i)+1 and dim(j)==dim(i)+2
   dd=Counter([can(a),can(b)]);dd.subtract([can(i),can(j)])
  elif tag=='cover+':
   i,j=rep;assert meet(i,j)==i and dim(j)==dim(i)+1 and h==1
   dd=Counter([can(j)]);dd.subtract([can(i)])
  elif tag=='cover-':
   i,j=rep;assert meet(i,j)==i and dim(j)==dim(i)+1 and h==0
   dd=Counter([can(i)]);dd.subtract([can(j)])
  else:raise AssertionError(tag)
  for a,y in dd.items():C[a]+=x*y
  rhs+=x*h
 C={a:v for a,v in C.items()if v}
 expect={can(Pcode):Fraction(1),can(Mcode):Fraction(-1)}
 return C==expect and rhs==Fraction(23,17)
assert verify(D['terms'])
print('105 local diamonds/covers exactly give f(P)-f(M) <= 23/17 t')
assert not verify(D['terms'][1:])
print('negative: dropping first positive certificate term fails')
bad=json.loads(json.dumps(D['terms']));bad[0][0]=str(Fraction(bad[0][0])+1)
assert not verify(bad)
print('negative: corrupted coefficient fails')
