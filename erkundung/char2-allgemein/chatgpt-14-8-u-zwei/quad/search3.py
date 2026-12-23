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


def basis(xs):
 b=()
 for x in xs:b=add(b,x)
 return b
from functools import reduce
from operator import xor
def qev(M,p):
 return sum(((M>>(3*i)&7&p).bit_count()%2)<<i for i in range(3))
def form3(Q,L):
 out=[]
 for k,m in enumerate(Q):
  t=0
  for i in range(3):
   row=sum(dot(l,1<<(4*i+k))<<j for j,l in enumerate(L))|sum(((m>>(3*j+i))&1)<<(3+j) for j in range(3))
   t|=row<<(6*i)
  out.append(t)
 return out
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
# all surjective binary evaluation vectors (1,z,z² after GL3); normalize by F4 scalar
qs=[]
for q in product(range(4),repeat=3):
 if len(set(q)-{0})<2:continue
 if q!=min(tuple(gm(x,a) for x in q) for a in (1,2,3)):continue
 qs.append(q)
assert len(qs)==14
def rels(Q):
 out=[]
 for q in qs:
  matrix=[[reduce(xor,[q[j] if m>>(3*j+i)&1 else 0 for j in range(3)],0) for i in range(3)] for m in Q]
  if r4(matrix)!=3:continue
  for cs in product(range(4),repeat=4):
   if not any(cs):continue
   if all(not reduce(xor,[gm(c,row[i]) for c,row in zip(cs,matrix)],0) for i in range(3)):
    out.append(cs);break
 return out
open('models3.txt','w').close()
Qs=[tuple(map(int,l.split()[:4])) for l in open('q3.txt')]
for Q in Qs:
 # H moving kernel eval on 3, not contracted by annihilator like 2
 rr=rels(Q)
 if not rr:continue
 opts=[]
 for p in range(1,8):
  opts.append([(K,tuple(tens(p,x) for x in K)) for K in Ss if len(K)<=2 and all(qev(lift(k,Q),p)==0 for k in K)])
 opts.sort(key=len)
 finals=set()
 def rec(i,S,c):
  if c+sum(max(len(k) for k,_ in o) for o in opts[i:])<10:return
  if i==7:
   finals.add(S);return
  for K,vecs in opts[i]:
   T=S
   for x in vecs:T=add(T,x)
   rec(i+1,T,c+len(K))
 rec(0,(),0)
 ls=set()
 qc=basis(sum(((m>>(3*j+i))&1)<<(4*i+k) for i in range(3) for k,m in enumerate(Q)) for j in range(3))
 def red(x):
  for b in reversed(qc):
   if x>>(b.bit_length()-1)&1:x^=b
  return x
 for S in finals:
  HH=orth(S,12);H=basis(red(x) for x in HH);assert len(H)==len(HH)-len(qc)
  if len(H) not in sub5:sub5[len(H)]=list(subspaces(len(H)))
  for L0 in sub5[len(H)]:
   if len(L0)>3:continue
   ls.add(basis(lift(x,H) for x in L0))
 counts=Counter(); outs=[]
 for L in ls:
  T=form3(Q,L)
  rows=[tuple(evalT(t,p) for t in T) for p in range(1,8)]
  ranks=[rank(r) for r in rows]
  if min(ranks)<2:continue
  B=36-sum(ranks)+rank(x for r in rows for x in r)
  if B<24:continue
  if not any(r4([[reduce(xor,[coeff[k] if T[k]>>(6*i+j)&1 else 0 for k in range(4)],0) for j in range(6)] for i in range(3)])==3 for coeff in rr):continue
  counts[B]+=1;outs.append(T)
 print('Q3',Q,'S',len(finals),'L',len(ls),'after',sorted(counts.items()),flush=True)
 with open('models3.txt','a') as f:
  for T in outs:f.write(' '.join(map(str,T))+'\n')
