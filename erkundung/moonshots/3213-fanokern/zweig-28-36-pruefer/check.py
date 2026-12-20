from models import *
from pathlib import Path
from functools import reduce
from itertools import combinations
def bs(W):
 B={}
 for v in W:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
def red(x,B):
 for p,v in B:
  if x>>p&1:x^=v
 return x
def bits(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x^=z
def tensor(a,b,e):return sum(b<<(e*i) for i in bits(a))
def reconstruct(O,U,m=13):
 E=[(a,1<<b) for a in (4,5) for b in range(2*m)]
 E+=list(product(range(4),U+[u<<m for u in U]))
 P=[sum(dot(q.left,1<<a)*dot(q.right,b)<<j for j,(a,b) in enumerate(E)) for q in O]
 B={}
 for i,v in enumerate(P):
  mask=1<<i
  while v:
   j=v.bit_length()-1
   if j not in B:B[j]=(v,mask);break
   x,z=B[j];v^=x;mask^=z
  assert v,'D nonzero'
 W=[brent(1<<a,b,m) for a,b in E];out=[0]*len(O)
 for i in range(3*m):
  v=sum(((w>>i)&1)<<j for j,w in enumerate(W));z=0
  while v:
   j=v.bit_length()-1
   if j not in B:return None
   w,x=B[j];v^=w;z^=x
  for k in bits(z):out[k]|=1<<i
 return [Term(t.j,t.left,t.right,w) for t,w in zip(O,out)]
def inner(O,U,m=13):
 V=list(U);W=[]
 for i in range(m):
  if rk(V+[1<<i])>len(V):V.append(1<<i);W.append(1<<i)
 b=W+[u<<m for u in W];e=len(b)
 F=[brent(1<<a,z,m)^evaluate(O,1<<a,z) for a,z in product(range(4),b)]
 S=[sum(((w>>o)&1)<<i for i,w in enumerate(F)) for o in range(3*m)]
 B=sorted(bs(S).items(),reverse=True);n=len(B)
 P=[];N=[]
 for a in range(1,16):
  M=[red(tensor(a,1<<j,e),B) for j in range(e)]
  N.append(M)
  P.extend((a,b,tensor(a,b,e)) for b in lin_kernel(M))
 rp=rk(t for a,b,t in P)
 if n>28 or n==28 and rp<28:return ['no',n,rp,'rank']
 if rp==n:
  T=[];BB=[]
  for a,b,t in P:
   if rk(BB+[t])>len(BB):T.append((a,b));BB.append(t)
  def coeff(v,vec):
   B={}
   for i,x in enumerate(vec):
    y=1<<i
    while x:
     j=x.bit_length()-1
     if j not in B:B[j]=(x,y);break
     w,z=B[j];x^=w;y^=z
   a=0
   while v:
    w,z=B[v.bit_length()-1];v^=w;a^=z
   return a
  UY=U+W
  XY=[coeff(1<<j,UY) for j in range(m)]
  out=[0]*len(T)
  for j,x in enumerate(S):
   for t in bits(coeff(x,BB)):out[t]|=1<<j
  L=list(O)
  for (a,b),c in zip(T,out):
   bz=0
   for row in range(2):
    lo=(b>>((e//2)*row))&((1<<(e//2))-1)
    bz|=sum(dot(lo,x>>len(U))<<j for j,x in enumerate(XY))<<(row*m)
   L.append(Term(-1,a,bz,c))
  for i,j in product(range(6),range(2*m)):
   assert evaluate(L,1<<i,1<<j)==brent(1<<i,1<<j,m)
  json.dump([list((q.j,q.left,q.right,q.out)) for q in L],open('full-64.json','w'))
  return ['Brent',len(L)]
 if n==27:
  need=28-rp
  if need>15:return ['no',n,rp,'coset budget']
  free=[j for j in range(4*e) if j not in dict(B)]
  M=[lin_kernel([sum(((v>>j)&1)<<i for i,v in enumerate(vals)) for j in free]) for vals in N]
  if all(rk(z for i in I for z in M[i])==len(free) for I in combinations(range(15),need)):
   return ['no',n,rp,'coset intersection']
 return ['open',n,rp]
if __name__=="__main__":
 P=profiles()
 for f in sorted(Path('.').glob('p*.outer')):
  ix=int(f.stem[1:]);R,U,K=canonical(P[ix])
  A,L=json.loads(f.read_text());O=list(map(lambda t:Term(*t),L))
  assert len(O)==36 and rk(group_product(t,13) for t in O)==36
  assert reconstruct(O,U)==O
  for i,b in product(range(6),range(26)):
   if i>=4:assert evaluate(O,1<<i,1<<b)==brent(1<<i,1<<b)
  for t in U:
   for i,z in product(range(6),(t,t<<13)):assert evaluate(O,1<<i,z)==brent(1<<i,z)
  print(ix,inner(O,U),flush=True)
