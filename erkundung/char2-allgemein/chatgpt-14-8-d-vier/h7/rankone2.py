from itertools import product
from collections import Counter
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1;b>>=1
 return r
def div(q,k):
 return next((b for b in range(4) if mul(k,b)==q),None)
def bas(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def red(x,b):
 for k in sorted(b,reverse=True):
  if x>>k&1:x^=b[k]
 return x
def tens(k,x,y):
 # inner left, B=(x1,y1),(x0,y0)
 b=(x>>1)|((y>>1)<<1)|((x&1)<<2)|((y&1)<<3)
 return sum(b<<(4*i) for i in range(2) if k>>i&1)
# target first right: left0 B0[0];left1 B1[0]; second similarly
hist=Counter();examples=[]
for a,b,c,d in product(range(8),repeat=4):
 if not (mul(a,d)^mul(b,c)):continue
 prod=[]
 for x,y in [(a,b),(c,d),(a^c,b^d)]:
  for k in (1,2,3):
   i,j=div(x,k),div(y,k)
   if i is not None and j is not None:prod.append(tens(k,i,j))
 B=bas(prod);ok=(red(1|(1<<6),B)==0 and red(2|(1<<7),B)==0)
 hist[len(B),ok]+=1
 if ok:examples.append((a,b,c,d))
print('same-point-two-rights',sorted(hist.items()),'pass',len(examples),'first',examples[:5])
# full quotient left dimension 2, key N⊗chi (normal covector of each projected point)
cnt=Counter();out=[]
for a,b,c,d in examples:
 rows=[]
 for chi,(x,y) in enumerate([(a,b),(c,d),(a^c,b^d)],1):
  for k in (1,2,3):
   i,j=div(x,k),div(y,k)
   if i is None or j is None:continue
   t=tens(k,i,j)
   for p in (1,2,3):
    q=sum(t<<(8*s) for s in (0,1) if p>>s&1)
    n=((p&1)<<1)|(p>>1)
    key=sum(chi<<(2*s) for s in (0,1) if n>>s&1)
    rows.append(q|(key<<16))
 B=bas(rows)
 ok=all(red(t<<(8*s),B)==0 for t in (1|(1<<6),2|(1<<7)) for s in (0,1))
 cnt[len(B),ok]+=1
 if ok:out.append((a,b,c,d))
print('normal key',sorted(cnt.items()),'pass',len(out))
