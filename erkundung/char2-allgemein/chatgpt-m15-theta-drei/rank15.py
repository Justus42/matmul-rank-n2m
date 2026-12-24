from itertools import product
from collections import Counter
def span(bs):
  S=[0]
  for b in bs:S += [x^b for x in S]
  return S
def subspaces(n):
 for p in range(1<<n):
  piv=[i for i in range(n) if p>>i&1]
  pos=[(i,j) for i in piv for j in range(i) if not(p>>j&1)]
  for bits in range(1<<len(pos)):
   b=[1<<i for i in piv]
   for k,(i,j) in enumerate(pos):
    if bits>>k&1:b[piv.index(i)]^=1<<j
   yield tuple(b)
def add(b,x):
 b=list(b)
 for i in range(len(b)-1,-1,-1):
  if x>>(b[i].bit_length()-1)&1:x^=b[i]
 if not x:return tuple(b)
 k=x.bit_length()-1
 for i in range(len(b)):
  if b[i]>>k&1:b[i]^=x
 b.append(x);return tuple(sorted(b))
def rank(xs):
 b=()
 for x in xs:b=add(b,x)
 return len(b)
def ev(M,p):
 return ((M&7&p).bit_count()%2)|(((M>>3&p).bit_count()%2)<<1)
def tens(p,x):return sum(x<<(4*i) for i in range(3) if p>>i&1)
def lift(x,bs):
 return __import__('functools').reduce(int.__xor__,(b for i,b in enumerate(bs) if x>>i&1),0)
def dot(x,y):return (x&y).bit_count()%2
def orth(S,n):
 piv={x.bit_length()-1:x for x in S}
 return tuple((1<<i)|sum((1<<k) for k,x in piv.items() if x>>i&1)
              for i in range(n) if i not in piv)
def gm(a,b):
 return (a if b&1 else 0)^(((a<<1)^(7 if a&2 else 0)) if b&2 else 0)
def r3(r0,r1):
 a=[[(r0>>(6*i+j)&1)^2*(r1>>(6*i+j)&1) for j in range(6)] for i in range(3)]
 for p in range(1,64):
  if all((gm(p&3,a[0][j])^gm(p>>2&3,a[1][j])^gm(p>>4,a[2][j]))==0 for j in range(6)):return False
 return True
def evalT(t,p):return __import__('functools').reduce(int.__xor__,[(t>>(6*i))&63 for i in range(3) if p>>i&1],0)

def form(Q,L):
 out=[]
 for k,m in enumerate(Q):
  t=0
  for i in range(3):
   row=sum(dot(l,1<<(3*i+k))<<j for j,l in enumerate(L))|((m>>i&1)<<4)|((m>>(i+3)&1)<<5)
   t|=row<<(6*i)
  out.append(t)
 return out
def basis(xs):
 b=()
 for x in xs:b=add(b,x)
 return b
def gl(n):
 return [tuple(x) for x in product(range(1,1<<n),repeat=n) if rank(x)==n]
G3,G2=gl(3),gl(2)
Qs={tuple(basis(b)) for b in subspaces(6) if len(b)==3}
def trans(m,g,h):
 col=[lift(m&7,g),lift(m>>3,g)]
 return lift(h[0],col)|(lift(h[1],col)<<3)
reps=[]
while Qs:
 Q=min(Qs);orb={basis(trans(m,g,h) for m in Q) for g,h in product(G3,G2)}
 assert orb<=Qs
 Qs-=orb;reps.append(Q)
 print('Q orbit',Q,len(orb),flush=True)
def r4(bs):
 B={}
 for v in bs:
  v=list(v)
  for i in range(len(v)):
   if v[i]:
    if i in B:
     c=v[i];v=[x^gm(c,y) for x,y in zip(v,B[i])]
    else:
     c=next(x for x in (1,2,3) if gm(x,v[i])==1)
     B[i]=[gm(x,c) for x in v];break
 return len(B)
def relation_coeff(Q):
 for x in range(1,64):
  c=[(x>>(2*k))&3 for k in range(3)]
  if all(not __import__('functools').reduce(int.__xor__,[gm(c[k],2*(Q[k]>>i&1)^((Q[k]>>(3+i))&1)) for k in range(3)]) for i in range(3)):
   yield c

open('models.txt','w').close()
Ls=[L for L in subspaces(7) if len(L)<=4]
for Q in reps:
 rel=list(relation_coeff(Q))
 if len(rel)!=3:
  print('invalid F4 corank',Q,len(rel),flush=True);continue
 coeff=rel[0]
 qc=basis(sum(((m>>(3*j+i))&1)<<(3*i+k) for i in range(3) for k,m in enumerate(Q)) for j in (0,1))
 assert len(qc)==2
 piv={b.bit_length()-1 for b in qc}
 H=[1<<i for i in range(9) if i not in piv]
 counts=Counter(); outs=[]
 for L0 in Ls:
  L=[lift(x,H) for x in L0]
  T=form(Q,L)
  a=[[__import__('functools').reduce(int.__xor__,[coeff[k] if T[k]>>(6*i+j)&1 else 0 for k in range(3)]) for j in range(6)] for i in range(3)]
  if r4(a)!=3:continue
  rows=[tuple(evalT(t,p) for t in T) for p in range(1,8)]
  ranks=[rank(r) for r in rows]
  B=36-sum(ranks)+rank(x for r in rows for x in r)
  if B<25:continue
  counts[B]+=1;outs.append(T)
 print('after',Q,sorted(counts.items()),flush=True)
 with open('models.txt','a') as f:
  for T in outs:f.write(' '.join(map(str,T))+'\n')
