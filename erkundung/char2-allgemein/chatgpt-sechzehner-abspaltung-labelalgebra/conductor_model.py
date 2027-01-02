from conductor_cut import *
# Explicit nonminimal model realizing homogeneous conductor. All frame endpoints x=P.
def model():
 m=3;G=[];R=RREF();A=[]
 for n,fr in FR:
  p,q,r=fr;z=sum(1<<((P-1)*3+c)for c,P in enumerate(fr))
  if R.add(z):
   a=sum(((p>>i)&1)<<(2*i)for i in range(3))^sum(((q>>i)&1)<<(2*i+1)for i in range(3))
   b=(p<<m)|q;A.append((a,b))
 # use full ambient extension by rank-one A coordinate products
 prod=lambda a,b:sum(b<<(2*m*i)for i in range(6)if a>>i&1)
 R=RREF()
 print('homogeneous model selected Omega',len(A), 'product rank',rank(prod(a,b)for a,b in A),flush=True)
 assert all(R.add(prod(a,b))for a,b in A)
 for i in range(6):
  for j in range(2*m):
   if R.add(prod(1<<i,1<<j)):A.append((1<<i,1<<j))
 P=[prod(a,b)for a,b in A];assert len(P)==12*m
 C=[0]*len(A)
 for i in range(3):
  for j in range(m):
   z=sum(1<<((2*i+q)*2*m+q*m+j)for q in range(2));u=coord(P,z);assert u is not None
   for k in range(len(P)):
    if u>>k&1:C[k]^=1<<(m*i+j)
 T=[(a,b,c)for (a,b),c in zip(A,C)];brent(T,m)
 print('homogeneous model Brent',m,len(T),flush=True)
 cond(T,m)
 return m,T
def direct_test():
 m,T=model();n,Q=load('s0.json');brent(Q,n);w=m+n
 def lift(V,d,off):
  return [(a,sum(x<<(w*i+off)for i,x in enumerate(pieces(b,d,2))),sum(x<<(w*i+off)for i,x in enumerate(pieces(c,d,3))))for a,b,c in V]
 V=lift(T,m,0)+lift(Q,n,m);brent(V,w)
 print('genuine direct-sum control',w,len(V),flush=True);cond(V,w)
if __name__=='__main__':direct_test()
