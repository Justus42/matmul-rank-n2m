from universal import *
def moving(n,R,l=1):
 D=kernel(trans(R,3*n));d=len(D);m=(l+1)*d
 # E(s) independent coefficients in D. R constant. Allow right pairs whose transformed polynomial is parallel to u+s v.
 P=[];terms=[]
 for a in range(1,64):
  u,v=cols(a);bits=[]
  # each right vector is l+1 coefficients x_j in D, color polynomials r1+s*r2.
  for b in range(2*m):
   # r2 lower m, r1 upper m (B rows).
   # output degree 0..l+1 of transformed E(s)ρ(s)
   j=(b%m)//d + (0 if b>=m else 1);z=D[(b%m)%d]
   # coefficient of wedge with ℓ(s): degree j or j+1; evaluate each H coordinate cross product with u/v.
   def crossbits(p,Z):
    out=0
    for i,k in ((0,1),(0,2),(1,2)):
     x=((Z>>(i*n))&((1<<n)-1))if p>>k&1 else 0
     y=((Z>>(k*n))&((1<<n)-1))if p>>i&1 else 0
     out|=(x^y)<<({(0,1):0,(0,2):1,(1,2):2}[i,k]*n)
    return out
   bits.append((crossbits(u,z)<<(j*3*n))^(crossbits(v,z)<<((j+1)*3*n)))
  for b in kernel(bits):
   P.append(ten(a,b,2*m));terms.append((a,b))
 B=pivot(P);tars=[sum(1<<((2*i+j)*2*m+j*m+k)for j in range(2))for i in range(3)for k in range(m)]
 fail=rank([reduce(t,B)for t in tars])
 if fail:return (m,len(P),len(B),fail),None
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
 R=[1|(2<<3)|(4<<6)]
 for l in range(1,5):
  S,T=moving(3,R,l);print('I3 degree',l,S,'length',len(T)if T else None,flush=True)
 for n in range(4,8):
  for r in range(1,4):
   rng=Random(n*10+r);done=0;C=Counter()
   for _ in range(200):
    R=basis([rng.randrange(1,1<<(3*n))for _ in range(r)])
    if len(R)!=r or not all(outer_rank(x,n)==3 for x in span(R)[1:]):continue
    D,T=moving(n,R);C[D]+=1;done+=1
    if T:
     print('FOUND',n,r,D,len(T));json.dump({'Hdim':n,'relations':R,'terms':T},open('moving_hit.json','w'));break
    if done>=5:break
   print(n,r,sorted(C.items()),flush=True)
