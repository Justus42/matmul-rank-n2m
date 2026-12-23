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
Ss=list(subspaces(4))
sub5={n:list(subspaces(n)) for n in range(6)}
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
   row=sum(dot(l,1<<(4*i+k))<<j for j,l in enumerate(L))|((m>>i&1)<<4)|((m>>(i+3)&1)<<5)
   t|=row<<(6*i)
  out.append(t)
 return out
# Verify all row-column equivalence classes of two-dimensional 2x2 subspaces.
def mul(a,b):
 return lift(b&3,[a&3,a>>2]) | (lift(b>>2,[a&3,a>>2])<<2)
G=[a for a in range(16) if rank([a&3,a>>2])==2]
all_qs={frozenset(span(b)) for b in subspaces(4) if len(b)==2}
reps=[(1,2),(1,4),(1,6),(1,8),(6,11)]
seen=set()
for b in reps:
 orbit={frozenset(mul(mul(a,x),c) for x in span(b)) for a,c in product(G,repeat=2)}
 assert seen.isdisjoint(orbit)
 seen |= orbit
 print('orbit',b,len(orbit))
assert seen==all_qs
open('models.txt','w').close()
for bs in reps:
 def contract(M,v):return ((M&3) if v&1 else 0)^((M>>2&3) if v&2 else 0)
 if all(rank([contract(M,v) for M in bs])<2 for v in (1,2,3)): 
  print('generisch unzulaessig',bs);continue
 Q=[4,32]+[(b&3)|((b>>2)<<3) for b in bs]
 opts=[]
 for p in range(1,8):
  opts.append([(K,tuple(tens(p,x) for x in K)) for K in Ss if len(K)<=2 and all(ev(lift(k,Q),p)==0 for k in K)])
 opts.sort(key=len)
 finals=set()
 def rec(i,S,c):
  if c+2*(7-i)<10:return
  if i==7:
   finals.add(S);return
  for K,vecs in opts[i]:
   T=S
   for x in vecs:T=add(T,x)
   rec(i+1,T,c+len(K))
 rec(0,(),0)
 ls=set()
 for S in finals:
  H=orth(S,12)
  assert len(H)<=5
  for L0 in sub5[len(H)]:
   if len(L0)>4:continue
   L=()
   for x in L0:L=add(L,lift(x,H))
   ls.add(L)
 print('Q',bs,'S',len(finals),'L',len(ls),flush=True)
 counts=Counter(); outs=[]
 for L in ls:
  T=form(Q,L)
  if not r3(T[0],T[1]):continue
  rows=[tuple(evalT(t,p) for t in T) for p in range(1,8)]
  ranks=[rank(r) for r in rows]
  if max(ranks)<2 or min(ranks)<2:continue
  B=36-sum(ranks)+rank(x for r in rows for x in r)
  if B<24:continue
  counts[B]+=1;outs.append(T)
 print('after',sorted(counts.items()),flush=True)
 with open('models.txt','a') as f:
  for T in outs:f.write(' '.join(map(str,T))+'\n')
