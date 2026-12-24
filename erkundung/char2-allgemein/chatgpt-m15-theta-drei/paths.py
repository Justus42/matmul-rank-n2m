# Exact rank over F2(z) of all allowed Y paths for the linear family.
from pathlib import Path
from collections import Counter
import sys
from itertools import product
def basis(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def ker(xs,n):
 b=basis(xs);out=[]
 for j in range(n):
  if j in b:continue
  x=1<<j
  for k in sorted(b):
   if (b[k]&x).bit_count()%2:x|=1<<k
  out.append(x)
 return out
def cross(a,b):return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((a>>((i+2)%3)&1)*(b>>((i+1)%3)&1)))<<i for i in range(3))
def ev(v,g):return sum(((v>>(6*i+g))&1)<<i for i in range(3))
def pre(p):
 eq=[0]*45
 for j in range(36):
  x=1<<j;x0=x&((1<<18)-1);x1=x>>18;k=0
  for g in range(4):
   for t in (cross(p,ev(x0,g)),cross(p,ev(x1,g))):
    for i in range(3):eq[k]|=x if t>>i&1 else 0;k+=1
  for t in (cross(p,ev(x0,4)),cross(p,ev(x1,4)^ev(x0,5)),cross(p,ev(x1,5))):
   for i in range(3):eq[k]|=x if t>>i&1 else 0;k+=1
 return eq
PRE={p:pre(p) for p in range(1,8)}
# GF(2^64) polynomial verified by Rabin's irreducibility criterion, 64 has one prime divisor.
def rem(a,b):
 while a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def gcd(a,b):
 while b:a,b=b,rem(a,b)
 return a
def pmul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return c
P=(1<<64)|27
def mul(a,b):return rem(pmul(a,b),P)
def inv(a):
 x,y=a,P;s,t=1,0
 while x!=1:
  k=x.bit_length()-y.bit_length()
  if k<0:x,y=y,x;s,t=t,s;k=-k
  x^=y<<k;s^=t<<k
 return rem(s,P)
v=2
for i in range(1,65):
 v=mul(v,v)
 if i==32:assert gcd(v^2,P)==1
assert v==2
def rfield(rows):
 B={}
 for row in rows:
  r=list(row)
  for i in range(len(r)):
   if r[i]:
    if i not in B:
     c=inv(r[i]);B[i]=[mul(c,x) for x in r];break
    c=r[i];r=[x^mul(c,y) for x,y in zip(r,B[i])]
 return len(B)
def yrank(T):
 rows=[]
 for p in range(1,8):
  for x in ker(PRE[p]+list(T)+[t<<18 for t in T],36):
   r=[((x>>j)&1)^(((x>>(j+18))&1)*2) for j in range(18)]
   rows.append([r[j] if p>>i&1 else 0 for i in range(3) for j in range(18)])
 # all minors have degree <= 54 <64, so specialization is exact
 return rfield(rows)
for u in (1,2):
 lines=[tuple(map(int,l.split())) for l in Path(f'mixed{u}-rest.txt').read_text().splitlines()]
 models=sorted({(l[0],*l[2:]) for l in lines})
 hist=Counter();rest=[]
 for B,*T in models:
  r=yrank(T);d=len(T);loss=3 if d==4 else 0
  hist[B,r]+=1
  if r+loss>=29-u:rest.append((B,*T))
 print('u',u,'hist',sorted(hist.items()),'pass',Counter(l[0] for l in rest))
 Path(f'path{u}-rest.txt').write_text(''.join(' '.join(map(str,x))+'\n' for x in rest))
