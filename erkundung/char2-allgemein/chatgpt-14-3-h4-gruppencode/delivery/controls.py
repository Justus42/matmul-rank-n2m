import sys,json
from collections import Counter
from itertools import product
from functools import reduce
XOR=lambda it:reduce(int.__xor__,it,0)
def basis(A):
 b={}
 for x in A:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def red(x,b):
 for k in sorted(b,reverse=True):
  if x>>k&1:x^=b[k]
 return x
def rk(A):return len(basis(A))
def span(A):
 S={0}
 for x in A:S|={v^x for v in S}
 return S
def tn(p,x,d):return XOR(x<<(d*i)for i in range(3)if p>>i&1)
def prod(p,q,x,y):return tn(p,x,14)|(tn(p,y,14)<<42)|(tn(q,x,14)<<84)|(tn(q,y,14)<<126)
def pure(c,p,x):
 return [(prod(p,0,x,x),prod(p,p,x,0)),(prod(0,p,x,x),prod(p,p,0,x)),(prod(p,0,0,x),prod(0,p,x,0))][c]
def models():
 for l in open('orbitmodels.txt'):
  v=list(map(int,l.split()));yield v[0],list(zip(*[iter(v[1:])]*5))
def decode(row):
 G=[set()for _ in range(21)]
 for p,q,n,x,y in row:
  assert p and q and p!=q and n
  assert x&4095==tn(p,n,4) and y&4095==tn(q,n,4)
  for c,v in enumerate((p,q,p^q)):G[7*c+v-1].add((x,y,x^y)[c])
 return [span(S) for S in G]
def edrank(row):return rk([v for p,q,n,x,y in row for v in ((x&4095)|(n<<12),(y&4095)|(n<<16))])
if '--false' in sys.argv:
 _,row=next(models())
 assert edrank(row)==12,'false T(ker E)=0 detected'
 raise SystemExit
ct=Counter()
for s,row in models():
 G=decode(row);assert rk([v for S in G for v in S])==13
 assert edrank(row)==13
 assert [sum((len(S).bit_length()-1)for S in G[7*c:7*c+7])for c in range(3)]==[6,7,9]
 assert [rk(x for S in G[7*c:7*c+7]for x in S)for c in range(3)]==[6,7,8]
 P=[tn(i%7+1,x,13)for i,S in enumerate(G)for x in S]
 assert rk(P)==22 and rk(P+[tn(q,x,13)for p,q,n,x,y in row])==31
 assert sum(len(S)-1 for S in G)==len(set().union(*G))-1
 C=[]
 for p,q in product(range(1,8),repeat=2):
  if p==q:continue
  for x in G[p-1]-{0}:
   for y in G[7+q-1]-{0}:
    if x^y in G[14+(p^q)-1] and x!=y and (x&4095)>> (4*((p&-p).bit_length()-1))&15==(y&4095)>>(4*((q&-q).bit_length()-1))&15:C.append(tn(q,x,13))
 ct[len(C),rk(P+C)-22]+=1
print('Independent raw groups',sum(ct.values()),sorted(ct.items()))
# Independent column-elimination check of a raw Brent lift at a surviving image placement.
_,row=next(models());G=decode(row)
gdata=list(map(int,open('labkeys.txt').read().split()));it=iter(gdata)
while True:
 ids=[next(it)for _ in range(next(it))];nat=[next(it)for _ in range(6)]
 BR=[[next(it)for _ in range(22)]for _ in range(next(it))]
 keys=[[next(it)for _ in range(8)]for _ in range(next(it))]
 if 441 in ids:break
L=[XOR(a for j,a in enumerate((3,1,7))if i>>j&1)for i in range(8)];gam=1;P,Q,R=L[1],L[2],L[4]
def trans(x):
 z=0
 for a in range(3):
  v=x>>(5*a)&31;assert v<4
  y=(16 if v.bit_count()%2 else 0)^(gam if v&2 else 0)
  z^=tn(L[1<<a],y,5)
 return z
def raw(x):
 s=0;e=0
 for a in range(3):
  v=x>>(5*a)&31;s|=(v&15)<<(4*a)
  if v&16:e|=1<<a
 assert e in (0,R)
 return s|(8192 if e else 0)
nat0=[raw(trans(x))for x in nat]
acts=[]
for k in keys:
 p,q=L[k[1]],L[k[2]];x,y=trans(k[5]),trans(k[6])
 for a in (0,1):
  X=x^tn(p,16*a,5);Y=y^tn(q,16*a,5)
  e=lambda v:sum((v>>(5*j+4)&1)<<j for j in range(3))
  if e(X)in(0,R) and e(Y)in(0,R):acts.append((p,q,k[3],k[4],raw(X),raw(Y)))
assert len(acts)==8
B=[basis(tn(i%7+1,x,14)for i in range(7*c,7*c+7)for x in G[i])for c in range(3)]
def vals(w):
 nat=[]
 for c in range(3):
  nat.append(nat0[c]^tn(P,w>>(10*c)&15,4)^((w>>(10*c+4)&1)<<12))
 for c in range(3):
  nat.append(nat0[c+3]^tn(Q,w>>(10*c+5)&15,4)^((w>>(10*c+9)&1)<<12))
 slot=8192^tn(R,w>>30&15,4)
 active=[]
 for i,(p,q,t,u,x,y) in enumerate(acts):
  d=w>>(34+6*i)&63
  active.append((x^tn(p,d&15,4)^((d>>4&1)<<12),y^tn(q,d&15,4)^((d>>5&1)<<12)))
 return nat,slot,active
def resid(w):
 nat,slot,active=vals(w);v=[]
 for (p,q,t,u,x,y),(x,y)in zip(acts,active):
  for c,(p0,t0,x0)in enumerate(zip((p,q,p^q),(t,u,t^u),(x,y,x^y))):
   z=tn(p0,x0,14)^(tn(P,nat[c],14)if t0&1 else 0)^(tn(Q,nat[c+3],14)if t0&2 else 0)
   e=z&tn(7,8192,14)
   if e:assert c==2 and e==tn(R,8192,14);z^=tn(R,slot,14)
   v.append(red(z,B[c]))
 return XOR(x<<(42*i)for i,x in enumerate(v))
z=resid(0); cols=[resid(1<<j)^z for j in range(82)]
# column elimination produces base solution plus kernel
D={};K=[]
for j,x in enumerate(cols):
 y=1<<j
 while x:
  k=x.bit_length()-1
  if k in D:x^=D[k][0];y^=D[k][1]
  else:D[k]=(x,y);break
 if not x:K.append(y)
root=0
while z:
 k=z.bit_length()-1;x,y=D[k];z^=x;root^=y
assert resid(root)==0 and all(resid(root^k)==0 for k in K)
def extra(w):
 nat,slot,active=vals(w);v=list(pure(2,R,slot))
 for j,p in enumerate((P,Q)):
  x,y,z=nat[3*j:3*j+3];v.extend((prod(0,p,y^z,y),prod(p,0,x,x^z),prod(p,p,x,y)))
 for (p,q,*_),(x,y)in zip(acts,active):v.append(prod(p,q,x,y))
 return v
base=[v for i,S in enumerate(G)for x in S for v in pure(i//7,i%7+1,x)]
for p,q in product(range(1,8),repeat=2):
 if p==q:continue
 for x in G[p-1]-{0}:
  for y in G[7+q-1]-{0}:
   if x!=y and x^y in G[14+(p^q)-1] and (x&4095)>> (4*((p&-p).bit_length()-1))&15==(y&4095)>>(4*((q&-q).bit_length()-1))&15:base.append(prod(p,q,x,y))
A=extra(root);B0=basis(base+A+[x^y for k in K for x,y in zip(A,extra(root^k))])
bad=sum(bool(red((1<<(42+j))|(1<<(84+j)),B0))for j in range(42))
assert (len(K),rk(base),len(B0),bad)==(10,53,68,8)
print('Independent Brent lift',len(K),rk(base),len(B0),bad)
