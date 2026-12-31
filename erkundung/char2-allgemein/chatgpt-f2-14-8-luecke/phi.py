from itertools import product
from collections import Counter
import json
from mu import basis,red,cross
from field import ker_col
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1
  if a&512:a^=0x211
  b>>=1
 return c
def rem(a,b):
 while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
assert all(rem(0x211,x) for x in range(2,32))
def inv(a):
 assert a
 r=1
 b=a
 n=510
 while n:
  if n&1:r=mul(r,b)
  b=mul(b,b);n>>=1
 return r
def fred(v,B):
 v=list(v)
 for i in sorted(B):
  a=v[i]
  if a:v=[x^mul(a,y) for x,y in zip(v,B[i])]
 return v
def fbas(xs):
 B={}
 for v in xs:
  v=fred(v,B)
  if any(v):
   i=next(i for i,x in enumerate(v) if x);a=inv(v[i]);B[i]=[mul(a,x) for x in v]
 return B
def evalv(w,m,d):
 return [sum((w>>(j*3*(d+1)+3*i+c)&1)<<i for i in range(d+1)) for j in range(m) for c in range(3)]
def polyspan(B,m,d):
 col=[]
 for i in range(3*m*(d+1)):
  r=fred(evalv(1<<i,m,d),B)
  col.append(sum(x<<(9*j) for j,x in enumerate(r)))
 return ker_col(col)
def scale(w,m,l):
 return sum((((w>>(6*j))&63)<<(3*l))<<(9*j) for j in range(m))
def make_rows(gen):
 return [sum(sum(cross((k>>(3*d))&7,a)<<(3*d) for d in range(3))<<(9*j) for j,k in enumerate(gen)) for a in (1,2,4)]
def transform(q,g):
 c=[q>>3*i&7 for i in range(3)]
 if g==0: c=[c[2],c[1],c[0]]
 if g==1: c=[c[0],c[1],c[0]^c[1]^c[2]] # substitute z0 -> z0+z1
 if g>=2:
  def perm(x):
   if g==2:return ((x&1)<<1)|((x&2)>>1)|(x&4)
   if g==3:return (x&1)|((x&2)<<1)|((x&4)>>1)
   if g==4:return x^((x&1)<<1)
  c=list(map(perm,c))
 return sum(x<<3*i for i,x in enumerate(c))
def check():
 spaces={tuple(map(int,l.split())) for l in open('phi-spaces.txt')}
 print('full target spaces',len(spaces))
 remain=set(spaces);orbits=[];C=Counter()
 while remain:
  root=min(remain);todo=[root];orb={root}
  for sp in todo:
   for g in range(5):
    t=tuple(sorted(transform(q,g) for q in sp))
    if t not in orb:orb.add(t);todo.append(t)
  assert orb<=spaces
  remain-=orb
  # basis rows for raw key coordinate space
  gen=list(basis(root).values());m=len(gen);assert m==4
  D=make_rows(gen)
  B=fbas([evalv(w,m,2) for w in D]);assert len(B)==3
  E=polyspan(B,m,1);K0=polyspan(B,m,0)
  Ep=basis(scale(w,m,l) for w in E for l in (0,1))
  Q=[red(w,Ep) for w in D]
  k=3-len(basis(Q))
  C[(len(K0),len(E),k)]+=len(orb)
  if k>=2:
   rows=[]
   for a in range(1,64):
    x,y=a&7,a>>3
    if not cross(x,y):continue
    for b in (1,2,3):
     q=(x if b&1 else 0)|(((x if b&2 else 0)^(y if b&1 else 0))<<3)|((y if b&2 else 0)<<6)
     if q in root:rows.append((cross(x,y),q))
   normal=[p for p in range(1,8) if len(basis(q for n,q in rows if n!=p))<4]
   print('candidate orbit',len(orb),'single-normal',normal,'active rows',len(rows))
  orbits.append([root,len(orb),len(K0),len(E),k])
 print('orbits',len(orbits),'(b,K1,allowed rank-one directions)',sorted(C.items()))
 print('orbit table',orbits)
 with open('phi-orbits.json','w') as f:json.dump(orbits,f)
if __name__=='__main__':check()
