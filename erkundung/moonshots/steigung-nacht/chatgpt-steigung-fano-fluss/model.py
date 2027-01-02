from itertools import product
from collections import Counter
import json
# GF(2^64), irreducibility checked by Rabin below.
P=(1<<64)|0x1b
def deg(a):return a.bit_length()-1
def rem(a,b):
 while a and deg(a)>=deg(b):a^=b<<(deg(a)-deg(b))
 return a
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1
  if a>>64:a^=P
  b>>=1
 return r
def inv(a):
 b=P;x,y=1,0
 while a!=1:
  d=deg(a)-deg(b)
  if d<0:a,b=b,a;x,y=y,x;d=-d
  a^=b<<d;x^=y<<d
 return rem(x,P)
def gcd(a,b):
 while b:a,b=b,rem(a,b)
 return a
def gf_test():
 x=2
 for i in range(1,65):
  x=mul(x,x)
  if i==32:assert gcd(x^2,P)==1
 assert x==2
def gfrank(rows):
 piv={}
 for r in rows:
  r=list(r)
  for i in range(len(r)):
   a=r[i]
   if not a:continue
   if i not in piv:
    ai=inv(a)
    for j in range(i,len(r)):r[j]=mul(r[j],ai)
    piv[i]=r;break
   v=piv[i]
   for j in range(i,len(r)):r[j]^=mul(a,v[j])
 return len(piv)
def basis(rows):
 piv={}
 for x in rows:
  while x:
   b=x.bit_length()-1
   if b not in piv:piv[b]=x;break
   x^=piv[b]
 return list(piv.values())
def rank(rows):return len(basis(rows))
def null(rows,n):
 bs=basis(rows); piv={x.bit_length()-1:x for x in bs}
 out=[]
 for j in range(n):
  if j in piv:continue
  x=1<<j
  for i,y in sorted(piv.items()):
   if (x&y).bit_count()%2:x|=1<<i
  assert all((x&y).bit_count()%2==0 for y in bs)
  out.append(x)
 return out
def cross(a,b):
 return (((((a>>1)&1)*((b>>2)&1))^(((a>>2)&1)*((b>>1)&1)))<<0)|(((((a>>2)&1)*(b&1))^((a&1)*((b>>2)&1)))<<1)|(((((a&1)*((b>>1)&1))^(((a>>1)&1)*(b&1))))<<2)
A=[a|(b<<3) for a,b in product(range(1,8),repeat=2) if a!=b]
def profile1(S,s=2):
 assert S
 u=1
 M=rank(S)
 L=gfrank([[((a>>i)&1)^(s*((a>>(i+3))&1)) for i in range(3)] for a in S])
 t=int(len({cross(a&7,a>>3) for a in S})==1)
 B=null([z for a in S for z in [a&7,(a>>3)<<3,(a>>3)|((a&7)<<3)]],6)
 eta=len(B)-2*t
 # raw cross (col0 × w=E, col1 × w=E')
 W=[]
 for e in B:
  W.append([next(w for w in range(8) if cross(a&7,w)==(e&7) and cross(a>>3,w)==(e>>3)) for a in S])
 Q=gfrank([[1]*len(S)]+[[(((a>>i)&1)^(s*((a>>(i+3))&1)))*((w>>j)&1) for a,w in zip(S,ws)] for ws in W for i in range(3) for j in range(3)])-1
 return (u,L,M,t,eta,Q)
def spaces():
 cur={1}; seen=set(cur)
 while cur:
  nxt=set()
  for mask in cur:
   yield mask
   for a in A:
    if mask>>a&1:continue
    new=mask
    for b in range(64):
     if mask>>b&1:new|=1<<(a^b)
    if new not in seen:seen.add(new);nxt.add(new)
  cur=nxt
if __name__=='__main__':
 gf_test()
 C=Counter(); ex={}
 for mask in spaces():
  S=[a for a in A if mask>>a&1]
  if not S:continue
  p=profile1(S); C[p]+=1;ex[p]=S
 for p,n in sorted(C.items()):print(p,n,ex[p])
 print('types',len(C),'spaces',sum(C.values()))
 with open('types.json','w') as f:json.dump([[p,C[p],ex[p]] for p in sorted(C)],f)
