from check import *
from pathlib import Path
import json
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
def test(T,m):
 O=[];D=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  D.extend([ten(p,x,m),ten(q,y,m),ten(p^q,x^y,m)])
  if cross(p,q):O.append((p,q,x,y))
 D=basis(D)
 # relation of all point sums
 cols=[]
 for p,q,x,y in O:
  cols.append((x<<(m*(p-1)))^(y<<(m*(7+q-1)))^((x^y)<<(m*(14+(p^q)-1))))
 K=Bker(cols)
 def spin(N,i):
  rows=[N>>(m*j)&((1<<m)-1)for j in range(3)]
  return sum(rows[j]<<(m*k)for j in range(3)for k in range(3)if cross(1<<i,1<<j)&(1<<k))
 def isD(z):return rank(D+[z])==len(D)
 for u in K:
  NN=Blin([ten(p,y,m)for p,q,x,y in O],u)
  print('relation',u.bit_count(),'syzygy direct N',[isD(spin(NN,i))for i in range(3)],'class nonzero',not isD(NN))
 # find all class directions modulo D with property e_i×N∈D, and intersect full relation class basis with it
 Q=[Blin([ten(p,y,m)for p,q,x,y in O],u)for u in K]
 # exact syzygy dimension as kernel of cross maps
 def reduce(z):
  for f in sorted(D,reverse=True):
   if z>>(f.bit_length()-1)&1:z^=f
  return z
 W=Bker([sum(reduce(spin(1<<j,i))<<(3*m*i)for i in range(3))for j in range(3*m)])
 Z=basis(W)
 print('syzygy dim',len(Z),'full Lambda classes',len(Q),'intersection mod D',len(Q)+rank(D+Z)-rank(D+Z+Q))
test(T,16)
# uniform symbolic lift via local D terms and own-point cancellations.
AA=[(p,q)for p in range(1,8)for q in range(1,8)if p!=q]
for k in range(3):
 # vector equation 6 scalar bits per frame, unknown columns.
 cols=[]
 def col(func):
  return sum(func(p,q,i)<<(6*i)for i,(p,q)in enumerate(AA))
 for color in range(3):
  for P in range(1,8):
   for j in range(3):
    cols.append(col(lambda p,q,i: (1<<j) if color==0 and p==P else (1<<(j+3)) if color==1 and q==P else ((1<<j)|(1<<(j+3))) if color==2 and p^q==P else 0))
 for i,(p,q)in enumerate(AA):
  cols.extend([p<<(6*i),q<<(6*i+3),((p^q)|((p^q)<<3))<<(6*i)])
 rhs=sum(cross(1<<k,p)<<(6*i+3)for i,(p,q)in enumerate(AA))
 print(k,'universal spin solvable?',Bcoords(cols,rhs) is not None)
# solve common frame multiplier f making all cross tests universally valid modulo end-point terms and Lambda cancellations
AA=[(p,q)for p in range(1,8)for q in range(1,8)if p!=q]
def red(z,bs):
 for f in bs:
  if z>>(f.bit_length()-1)&1:z^=f
 return z
cols=[]
def col(func):return sum(func(p,q,i)<<(6*i)for i,(p,q)in enumerate(AA))
for color in range(3):
 for P in range(1,8):
  for j in range(3):
   cols.append(col(lambda p,q,i: (1<<j) if color==0 and p==P else (1<<(j+3)) if color==1 and q==P else ((1<<j)|(1<<(j+3))) if color==2 and p^q==P else 0))
for i,(p,q)in enumerate(AA):
 cols.extend([p<<(6*i),q<<(6*i+3),((p^q)|((p^q)<<3))<<(6*i)])
bs=sorted(basis(cols),reverse=True)
F=Bker([sum(red(cross(1<<k,p)<<(6*i+3),bs)<<(252*k)for k in range(3))for i,(p,q)in enumerate(AA)])
print('universal class multiplier syzygy code dim',len(F),'support',__import__('functools').reduce(int.__or__,F,0).bit_count())
# general N_t = v_t ⊗x_t + w_t⊗y_t, choose arbitrary per-label outer vectors (6 bits).
FF=Bker([sum(red(cross(1<<k,1<<j)<<(6*i+3*h),bs)<<(252*k)for k in range(3))for i,(p,q)in enumerate(AA)for h in range(2)for j in range(3)])
print('universal general representatives dim',len(FF))
# quotient out maps N identically zero modulo D and point cancellations
FFr=rank(red(f,bs)for f in FF)
print('general representatives mod endpoint/point cancellations dim',FFr)
