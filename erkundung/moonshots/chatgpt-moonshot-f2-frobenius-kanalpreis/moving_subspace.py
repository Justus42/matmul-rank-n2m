from moving_universal import *
def sub_model(n,R,X,build=False,random_order=None):
 D=kernel(trans(R,3*n));d=len(D);m=len(X);mask=(1<<d)-1
 E0=[lin(D,x&mask)for x in X];E1=[lin(D,x>>d)for x in X]
 # generic E(s) full? use GF4/s etc optional; E0 or E1 often full but pencil may.
 P=[];terms=[]
 def crossbits(p,Z):
  out=0
  for i,k in ((0,1),(0,2),(1,2)):
   x=((Z>>(i*n))&((1<<n)-1))if p>>k&1 else 0
   y=((Z>>(k*n))&((1<<n)-1))if p>>i&1 else 0
   out|=(x^y)<<({(0,1):0,(0,2):1,(1,2):2}[i,k]*n)
  return out
 for a in range(1,64):
  u,v=cols(a);bits=[]
  for k in range(2):
   j=1-k;shift=3*n*j
   for x,y in zip(E0,E1):
    zc=crossbits(u,x)^(crossbits(v,x)<<(3*n))^(crossbits(u,y)<<(3*n))^(crossbits(v,y)<<(6*n));bits.append(zc<<shift)
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for i in range(3)for k in range(m)]
 fail=rank([reduce(t,B)for t in tars])
 if fail or not build:return (m,len(P),len(B),fail),None
 ix=[];V=[];B={};J=list(range(len(P)))
 if random_order:random_order.shuffle(J)
 for j in J:
  v=reduce(P[j],B)
  if v:B[v.bit_length()-1]=v;ix.append(j);V.append(P[j])
 C=[0]*len(ix)
 for i,t in enumerate(tars):
  q=coords(V,t);assert q is not None
  for j in range(len(ix)):
   if q>>j&1:C[j]|=1<<i
 return (m,len(P),len(V),fail),[(*terms[j],c)for j,c in zip(ix,C)if c]
def run(N=250):
 R=[1|(2<<3)|(4<<6)];n=3;d=8;rng=Random(139);best={}
 for m in range(8,17):
  hist=Counter();maxr=0
  for i in range(N if m<16 else 1):
   X=basis([rng.randrange(1,1<<16)for j in range(m)])
   if len(X)!=m:continue
   S,T=sub_model(n,R,X,True,rng);hist[S[-1]]+=1
   if T and (m not in best or len(T)<best[m][0]):
    best[m]=(len(T),X,T);print('FOUND',m,len(T),S,'i',i,flush=True)
  print('width',m,'hist',sorted(hist.items()),flush=True)
  json.dump(best,open('subspace_hits.json','w'))
if __name__=='__main__':run(1000)
