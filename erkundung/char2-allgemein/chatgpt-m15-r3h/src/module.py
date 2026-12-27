from itertools import product
from collections import Counter
import json
from pathlib import Path
def rank(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return len(d)
def mons(n):return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
def mon(i):return tuple(int(j==i) for j in range(3))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def enc(v,d):
 keys=[(i,p) for i in range(6) for p in mons(d-(i==5))]
 return sum(1<<keys.index(x) for x in v)
def prod(v,i):return [(h,plus(p,mon(i))) for h,p in v]
R=[(i,mon(i)) for i in range(3)]
Q=[(i,plus(mon(i),mon(i))) for i in range(3)]
F=[(5,mon(2)),(3,(1,1,0))]
rel2=[enc(prod(R,i),2) for i in range(3)]+[enc(F,2)]
rel3=[enc([(h,plus(p,m)) for h,p in R],3) for m in mons(2)]+[enc(prod(F,i),3) for i in range(3)]
def item(h,p):return [(h,p)]
def syz(B):
 return 3*len(B)-(rank(rel3+[enc(prod(v,i),3) for v in B for i in range(3)])-rank(rel3))
assert len([(i,p) for i in range(6) for p in mons(2-(i==5))])-rank(rel2)==29
assert len([(i,p) for i in range(6) for p in mons(3-(i==5))])-rank(rel3)==47
# check the direct 45 square channels modulo relations. Choose 15 degree-one vectors.
J=[item(i,mon(j)) for i in range(5) for j in range(3) if (i,j)!=(2,2)]+[item(5,(0,0,0))]
sq=[enc(prod(prod(v,i),i),3) for v in J for i in range(3)]
assert rank(rel3+sq)-rank(rel3)==45
forms2=[item(4,(2,0,0)),item(4,(1,1,0)),item(4,(0,2,0))]
forms3=[item(4,(2,0,0)),item(4,(1,1,0)),item(4,(1,0,1))]
for B in [forms2,forms3]:
 L=[Q]+B
 out=(syz(L),syz([Q,B[0]]),syz([Q,B[0],B[1]]),syz([Q,B[0],B[-1]]))
 print('formal j(L), j(U2), j(U3 adjacent), j(U3 last)',out)
 assert out==(2,0,1,0) or out==(3,0,1,1)
# irreducibility check for x^64+x^4+x^3+x+1, and modulus x^8+x^4+x^3+x+1
def mod(a,b):
 while a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def mul(a,b):
 x=0
 while b:
  if b&1:x^=a
  a<<=1;b>>=1
 return x
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
for d,p in ((64,(1<<64)|27),(8,283)):
 x=2
 for i in range(1,d+1):
  x=mod(mul(x,x),p)
  if i==d//2:assert gcd(x^2,p)==1
 assert x==2
 print('Rabin',d,'OK')
rows=json.loads(Path('input/rows.json').read_text())
for i in [11,13,17,19,14,20,23]:
 r=rows[i];assert (r['profile'],r['kh'])==('15.10',14)
 assert r['D']==r['do']+r['q'] and r['l0']==r['D']-r['u'] and r['b']==27-r['q']
 assert 2*r['b']+r['eps']==58-r['u']-r['D']
 print('row',i,tuple(r[k] for k in ('u','do','q','D','l0','b','eps')))
