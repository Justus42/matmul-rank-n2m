from check import *
from universal import cols
from quadratic_univ import pmul
def model(allowed,l,make=False):
 n=3;R=[1|(2<<3)|(4<<6)]
 D=kernel(trans(R,3*n));d=len(D);m=(l+1)*d
 P=[];terms=[]
 def cr(p,z):
  w=0
  for j,(i,k) in enumerate(((0,1),(0,2),(1,2))):
   x=((z>>(i*n))&7)if p>>k&1 else 0
   y=((z>>(k*n))&7)if p>>i&1 else 0
   w|=(x^y)<<(j*n)
  return w
 for a in range(1,64):
  u,v=cols(a);AA=[(u>>i&1)|((v>>i&1)<<1) for i in range(3)]
  val = a not in allowed
  bits=[]
  for b in range(2*m):
   j=(b%m)//d+(0 if b>=m else 1);z=D[(b%m)%d]
   w=(cr(u,z)<<(j*3*n))^(cr(v,z)<<((j+1)*3*n))
   if val:
    for row in range(3):
     zz=(z>>(row*3))&7
     if (zz&u).bit_count()%2:w^=1<<(3*n*(l+3)+3*j+row)
     if (zz&v).bit_count()%2:w^=1<<(3*n*(l+3)+3*(j+2)+row)
   bits.append(w)
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for i in range(3)for k in range(m)]
 fail=rank([reduce(t,B)for t in tars])
 if fail or not make:return (m,len(P),len(B),fail),None
 ix=[];V=[];B={}
 for j,p in enumerate(P):
  v=reduce(p,B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(p)
 C=[0]*len(ix)
 for i,t in enumerate(tars):
  q=coords(V,t);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 return (m,len(P),len(B),fail),[(*terms[j],c)for j,c in zip(ix,C)if c]

if __name__=='__main__':
 line={a for a in range(1,64) if all(not(p&1)for p in cols(a))}
 om={a for a in range(1,64) if all(cols(a)) and cols(a)[0]!=cols(a)[1]}
 for n in (1,2,3):
  C=Counter()
  for a in sorted(om-line):
   S,T=model(line|{a},n,True);C[S[-1]]+=1
   if T:print('FOUND',a,n,S,len(T),flush=True);json.dump([a,n,T],open('frobsupport_hit.json','w'));break
  print(n,sorted(C.items()),flush=True)
