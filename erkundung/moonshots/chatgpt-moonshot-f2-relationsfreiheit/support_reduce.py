from check import *
from universal import cols
from moving_reduce import generic_rank
from quadratic_univ import pmul
def model(allowed,l,X=None,make=False):
 n=3;R=[1|(2<<3)|(4<<6)]
 D=kernel(trans(R,3*n));d=len(D)
 if X is None:X=[1<<i for i in range((l+1)*d)]
 m=len(X)
 E=[[lin(D,(x>>(j*d))&((1<<d)-1))for x in X]for j in range(l+1)]
 P=[];terms=[]
 def cr(p,z):
  w=0
  for j,(i,k) in enumerate(((0,1),(0,2),(1,2))):
   x=((z>>(i*n))&7)if p>>k&1 else 0
   y=((z>>(k*n))&7)if p>>i&1 else 0
   w|=(x^y)<<(j*n)
  return w
 for a in range(1,64):
  u,v=cols(a);bits=[]
  val=a not in allowed
  for b in range(2*m):
   j=0 if b>=m else 1;w=0
   for q in range(l+1):
    z=E[q][b%m]
    w^=(cr(u,z)<<((j+q)*3*n))^(cr(v,z)<<((j+q+1)*3*n))
    if val:
     for row in range(3):
      zz=(z>>(row*3))&7
      if (zz&u).bit_count()%2:w^=1<<(3*n*(l+3)+3*(j+q)+row)
      if (zz&v).bit_count()%2:w^=1<<(3*n*(l+3)+3*(j+q+2)+row)
   bits.append(w)
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for k in range(m)]for i in range(3)]
 Y=[[reduce(t,B)for t in V]for V in tars]
 bad=rank([x for Z in Y for x in Z])
 F=[y[0]|(y[1]<<(12*m))|(y[2]<<(24*m))for y in zip(*Y)]
 K=kernel(F);Ynew=[lin(X,k)for k in K];assert len(Ynew)==rank(Ynew)
 if bad or not make:return (m,len(P),len(B),bad),Ynew,E,None
 ix=[];V=[];B={}
 for j,p in enumerate(P):
  v=reduce(p,B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(p)
 C=[0]*len(ix)
 for i,t in enumerate([t for W in tars for t in W]):
  q=coords(V,t);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 return (m,len(P),len(B),bad),Ynew,E,[(*terms[j],c)for j,c in zip(ix,C)if c]
def run(S,l):
 X=None;hist=[]
 while True:
  d,Y,E,T=model(S,l,X,True);m=d[0];r=generic_rank(E,3)if m else 0
  hist.append((d,len(Y),r))
  if len(Y)==m or len(Y)<8 or r<8:break
  X=Y
 return hist,T,X
if __name__=='__main__':
 from support_projection import LINES,OM
 # first a representative of sizes 4,5,7, then all size 7 if useful
 for size in (3,4,6):
  L=next(x for x in LINES if len(x)==size);a=next(x for x in OM if x not in L)
  S=set(L)|{a};print('S',sorted(S),flush=True)
  for l in (1,2,3,4):
   h,T,X=run(S,l);print(l,h,'length',len(T)if T else None,flush=True)
   if T and h[-1][-1]==8:
    json.dump([list(S),l,X,T],open('support_reduce_hit.json','w'));break
