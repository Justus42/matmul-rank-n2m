# Normalized F4 H-space: a rank-three relation, 5 labels, X=tracefree hyperplane.
# Variables G in Hom(X,A)/H (37 coordinates).
from itertools import product
from collections import Counter
import sys
def xb_add(b,x):
 while x:
  i=x.bit_length()-1
  if i in b:x^=b[i]
  else:b[i]=x;return
def xb(xs):
 b={}
 for x in xs:xb_add(b,x)
 return b
def parity(x):return x.bit_count()&1
def nullbin(xs,n):
 b=xb(xs)
 out=[]
 for i in range(n):
  if i in b:continue
  x=1<<i
  for j in sorted(b):
   if parity(b[j]&x):x|=1<<j
  out.append(x)
 return out
def lift(x,bs):
 out=0
 for i,y in enumerate(bs):
  if x>>i&1:out^=y
 return out
def pack(x):
 y=0
 while x:
  i=(x&-x).bit_length()-1;x^=1<<i;y|=1<<(2*i)
 return y
MASK=sum(1<<(2*i) for i in range(100))
def m2(x):
 a=x&MASK;b=(x>>1)&MASK
 return b|((a^b)<<1)
def mul(s,x):return (x if s&1 else 0)^(m2(x) if s&2 else 0)
def inv(s):return (0,1,3,2)[s]
def add(B,x):
 while x:
  i=(x.bit_length()-1)//2
  v=(x>>(2*i))&3
  if i in B:x^=mul(v,B[i])
  else:B[i]=mul(inv(v),x);return
def rank(xs):
 b={}
 for x in xs:add(b,x)
 return len(b)
def extend(B,xs):
 b=dict(B)
 for x in xs:add(b,x)
 return b
def gf_dot(a,b):
 out=0
 while a and b:
  out^=mul(a&3,b&3);a>>=2;b>>=2
 return out
def null(B,n):
 out=[]
 for i in range(n):
  if i in B:continue
  x=1<<(2*i)
  for j in sorted(B):
   v=gf_dot(B[j],x)
   x^=v<<(2*j)
  out.append(x)
 return out
# block i, output row j, input col k
def pos(i,j,k):return 9*i+3*j+k
base=xb([sum(1<<pos(i,j,j) for j in range(3)) for i in range(5)]+[sum(1<<pos(i,j,i) for i in range(3)) for j in range(3)])
assert len(base)==8
free=[i for i in range(45) if i not in base];n=len(free)
def form(p,v,l):
 return pack(sum(1<<s for s,j in enumerate(free) if (l>>(j//9)&1) and (v>>(j//3%3)&1) and (p>>(j%3)&1)))
# points, normal quotient evaluated on basis of full p-label
pts=range(1,8)
Ls={p:nullbin([p],5) for p in pts}
Vs={p:nullbin([p],3) for p in pts}
F={p:[[form(p,v,l) for l in Ls[p]] for v in Vs[p]] for p in pts}
opts={}
for p in pts:
 r,s=F[p]
 opts[p]=[(0,r+s)]+[(1,[x^mul(t,y) for x,y in zip(r,s)]) for t in range(4)]+[(1,s),(2,[])]
def cells():
 # at least two full points, normalized to 1,2 by binary outer GL3
 B={}
 for p in (1,2):B=extend(B,opts[p][0][1])
 ps=[3,4,5,6,7]
 def rec(i,B,c):
  if i==len(ps):yield B;return
  for r,L in opts[ps[i]]:
   if c+r<=5:
    yield from rec(i+1,extend(B,L),c+r)
 yield from rec(0,B,0)
def values(bs):
 xs=[0]
 for v in bs:xs += [x^mul(a,v) for a in (1,2,3) for x in xs[:len(xs)]]
 return xs
def measure(G):
 # eval ranks and common label intersection; B* dimension = 28-loss-I.
 # Wp encoded by equations p dot label and two quotient rows (over F4).
 rows=[];loss=0
 for p in pts:
  E=[pack(p)]
  # use 5 standard labels, even if not individually in p-perp;
  # extend using quotient G, annihilate p separately
  E += [sum(gf_dot(form(p,v,1<<i),G)<<(2*i) for i in range(5)) for v in Vs[p]]
  b={}
  for e in E:add(b,e)
  rows+=list(b.values());loss+=len(b)-1
 I=5-rank(rows)
 return 28-loss-I,loss,I
if __name__=='__main__':
 hist=Counter();seen=set()
 for B in cells():
  S=tuple(null(B,n));hist[len(S)]+=1;seen.add(S)
 print('cell dims',sorted(hist.items()),'unique',len(seen),'upper candidates',sum(4**len(s) for s in seen))
 print('unique dims',sorted(Counter(map(len,seen)).items()))
