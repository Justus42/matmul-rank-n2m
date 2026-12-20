from itertools import product
from functools import reduce
from operator import xor
from collections import Counter
import json,sys
def bits(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x^=z
def B(v):
 s={}
 for x in v:
  while x:
   k=x.bit_length()-1
   if k not in s:s[k]=x;break
   x^=s[k]
 return sorted(s.items(),reverse=True)
def R(x,b):
 for k,v in b:
  if x>>k&1:x^=v
 return x
def ker(vs):
 B={};K=[]
 for i,x in enumerate(vs):
  h=1<<i
  while x:
   j=x.bit_length()-1
   if j not in B:B[j]=x,h;break
   a,b=B[j];x^=a;h^=b
  if not x:K.append(h)
 return K
def span(B):
 R=[0]
 for x in B:R += [y^x for y in R]
 return R
def pack(a):return sum(int(x)<<i for i,x in enumerate(a))
def inputs():
 A=[tuple(pack(sum(p[x],[])) for x in 'uvw') for p in json.load(open('in69.json'))['products']]
 f=open('in65.txt');assert tuple(map(int,f.readline().split()))==(13,2,65)
 C=[tuple(pack(x) for x in l.split()) for l in f if l.strip()]
 return A,C
def embed(a,b,e):return sum(b<<(e*i) for i in bits(a))
def target():
 return [((1<<j)<<(26*(2*i)))^((1<<(13+j))<<(26*(2*i+1))) for i in range(3) for j in range(13)]
T=target()
def verify(P):
 Q=[0]*39
 for a,b,c in P:
  assert 0<a<64 and 0<b<1<<26 and 0<c<1<<39
  z=embed(a,b,26)
  for i in bits(c):Q[i]^=z
 assert Q==T
def fibre(P):
 S=[0]*64
 for a,b,c in P:S[a]^=embed(b,c,39)
 return S
def Mat(M):
 return [(M>>(39*i))&((1<<39)-1) for i in range(26)]
def rm(M):return len(B(Mat(M)))
def comp(a,M):
 # Factor by Gaussian elimination on the rows, tracking their coefficients.
 B={}
 for i,x in enumerate(Mat(M)):
  a0=1<<i
  while x:
   j=x.bit_length()-1
   if j not in B:B[j]=[a0,x];break
   B[j][0]^=a0;x^=B[j][1]
 return [(a,u,v) for u,v in B.values()]
def strat(A,D):
 FA,FD=fibre(A),fibre(D)
 I=[a for a in range(1,64) if FA[a]!=FD[a]]
 H=ker([embed(a,FA[a]^FD[a],26*39) for a in I])
 assert reduce(xor,H,0)>=0
 if len(H)>20:return None
 costA=[rm(FA[a]) for a in range(64)];costD=[rm(FD[a]) for a in range(64)]
 best=100;which=None
 for n in span(H):
  active={I[i] for i in bits(n)}
  count=sum(costD[a] if a in active else costA[a] for a in range(64))
  if count<best:best=count;which=active
 Hres=sum((comp(a,FD[a] if a in which else FA[a]) for a in range(1,64)),[])
 verify(Hres);assert len(Hres)==best
 common=set(a for a,b,c in A)&set(a for a,b,c in D)
 return dict(n=len(I),nullity=len(H),best=best,switched=len(which),best_terms=Hres,shared=len(common),intersections=sum(len(B(b for u,b,c in A if u==a))+len(B(b for u,b,c in D if u==a))-len(B(b for u,b,c in A+D if u==a)) for a in common),same_products=len({(a,b) for a,b,c in A}&{(a,b) for a,b,c in D}))
def GL(n):
 return [tuple(x) for x in product(range(1,1<<n),repeat=n) if len(B(x))==n]
def transform(P,X,Y):
 # U -> X U Y^T; V -> Y^{-T} V; W -> X^{-T} W.
 def matrix(cols,n):return [reduce(xor,[cols[j] for j in bits(i)],0) for i in range(1<<n)]
 mx=matrix(X,3);my=matrix(Y,2)
 def dual(m,n):return [next(x for x in range(1<<n) if all((x&m[1<<i]).bit_count()%2==((c>>i)&1) for i in range(n))) for c in range(1<<n)]
 nx=dual(mx,3);ny=dual(my,2)
 def wide(v,nn,dm):return sum(sum(((nn[sum(((v>>(13*r+j))&1)<<r for r in range(dm))]>>i)&1)<<(13*i+j) for i in range(dm)) for j in range(13))
 def left(a):return reduce(xor,[sum((my[1<<(k%2)]<<(2*x)) for x in bits(mx[1<<(k//2)])) for k in bits(a)],0)
 M=[(left(a),wide(v,ny,2),wide(w,nx,3)) for a,v,w in P]
 return M
if __name__=="__main__":
 A,D=inputs();verify(A);verify(D)
 r=strat(A,D);print('baseline',{k:v for k,v in r.items() if k!='best_terms'},flush=True)
 Shape=[];P=[]
 for X,Y in product(GL(3),GL(2)):
  Q=transform(A,X,Y)
  verify(Q)
  ans=strat(Q,D)
  if ans is None:raise AssertionError('too many kernel vectors')
  best=ans.pop('best_terms')
  if len(best)<65:
   verify(best);json.dump(best,open('candidate.json','w'));print('HIT',X,Y,len(best),flush=True);exit()
  Shape.append([X,Y,ans])
 print('transformations',len(Shape),'best',Counter(r[-1]['best'] for r in Shape),'nullity',Counter(r[-1]['nullity'] for r in Shape),'common products',Counter(r[-1]['same_products'] for r in Shape),flush=True)
 print('max right intersection',max(r[-1]['intersections'] for r in Shape),flush=True)
 json.dump(Shape,open('whole.json','w'))
