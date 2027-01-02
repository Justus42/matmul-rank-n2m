from cuts import *
from output_geometry import data
def packed(U,m):
 D=canonical(U);N=null(D,m)
 return [sum(((v>>j)&1)<<i for i,v in enumerate(N))for j in range(m)],len(N)
def mapvec(A,x):return xor(A[i]for i in range(len(A))if x>>i&1)
def projection_B(T,m,U):
 # only B projected; build product rank using global saturation and reconstruct outputs on quotient.
 # choose complementary B basis vectors e_j and matching C restriction columns via independent quotient rows
 P,j=packed(U,m)
 # nullspace basis rows gives map X->new X, C must use chosen right inverse of P 
 R=RREF();idx=[]
 for i,p in enumerate(P):
  if R.add(p):idx.append(i)
 assert len(idx)==j
 Q=[P[i]for i in idx];Ws=[xor(1<<idx[k]for k in range(j)if coord(Q,1<<i)>>k&1)for i in range(j)]
 assert all(mapvec(P,w)==1<<i for i,w in enumerate(Ws))
 def cproj(c):return sum(((c&w).bit_count()%2)<<i for i,w in enumerate(Ws))
 T1=[(a,sum(mapvec(P,b0)<<(j*i)for i,b0 in enumerate(pieces(b,m,2))),sum(cproj(c0)<<(j*i)for i,c0 in enumerate(pieces(c,m,3))))for a,b,c in T]
 brent(T1,j)
 # use all projected products basis and reconstruct by rewriting old products + C
 return compress_products(T1,j),j
def compress_products(T,m):
 D={};ix=[];out=[]
 for a,b,c in T:
  x=sum(b<<(2*m*i)for i in range(6)if a>>i&1);z=0
  while x:
   k=x.bit_length()-1
   if k in D:v,h=D[k];x^=v;z^=h
   else:D[k]=(x,z^(1<<len(ix)));ix.append((a,b));out.append(0);z=1<<(len(ix)-1);break
  while z:
   k=(z&-z).bit_length()-1;z^=1<<k;out[k]^=c
 T1=[(a,b,c)for (a,b),c in zip(ix,out)]
 brent(T1,m)
 return T1
class RREF:
 def __init__(self):self.R={}
 def add(self,x):
  while x:
   k=x.bit_length()-1
   if k in self.R:x^=self.R[k]
   else:self.R[k]=x;return x
  return 0
def cond(T,m):
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L);BX=[(P,c)for P in range(1,8)for c in range(3)]
 G={B:basis(row[B[1]][1]for row in O if row[B[1]][0]==B[0])for B in BX}
 off={};g=0
 for B in BX:off[B]=g;g+=len(G[B])
 ph=[sum(coord(G[P,c],x)<<off[P,c]for c,(P,x)in enumerate(row))for row in O];W=basis(ph);assert len(W)==o-b
 Pm=[sum(((1<<len(G[P,c]))-1)<<off[P,c]for P,c in BX if P>>i&1)for i in range(3)]
 dcols=[sum(red((1<<j)&Pm[i],W)<<(g*i)for i in range(3))for j in range(g)]
 DC=fk(dcols);E=len(DC)
 A=[]
 for h in DC:
  ds=[xor(x for j,x in enumerate(G[B0])if h>>(off[B0]+j)&1)for B0 in BX]
  assert xor(t(P,x,m,3)for (P,c),x in zip(BX,ds))==0
  A.append(ds)
 # colour relation map to kernel of sum
 L=[sum(xor(t(P,x,m,3)for (P,d),x in zip(BX,ds)if d==c)<<(3*m*c)for c in range(3))for ds in A]
 D=list(map(basis,D));sig2=sum(map(len,D))-rank(sum(D,[]));theta=sum(map(len,D))-rank(Pi)
 v=fk(L);BA=[[xor(A[k][j]for k in range(E)if z>>k&1)for j in range(21)]for z in v]
 assert E-len(BA)<=sig2
 def get_const(ds,c):return ds[BX.index((1,c))]^ds[BX.index((2,c))]^ds[BX.index((3,c))]
 LM=[];C=[]
 for ds in BA:
  C.append(sum(get_const(ds,c)<<(m*c)for c in range(3)))
  M=[]
  for c in range(3):
   a=get_const(ds,c);V=[ds[BX.index((P,c))]^a for P in (1,2,4)]
   assert all(ds[BX.index((P,c))]==a^xor(V[i]for i in range(3)if P>>i&1)for P in range(1,8))
   M+=V
  LM.append(M)
 h=fk(C);e=len(h);HL=[[xor(LM[k][j]for k in range(len(LM))if z>>k&1)for j in range(9)]for z in h]
 U=[canonical(M[3*c+i]for M in HL for i in range(3))for c in range(3)];J=canonical(sum((list(V)for V in U),[]));j=len(J)
 S=[canonical(t(P,xor(M[3*c+i]for i in range(3)if P>>i&1),m,3)for M in HL for P in range(1,8))for c in range(3)]
 assert all(all(not red(x,D[c])for x in V)and len(V)>=2*len(U[c])for c,V in enumerate(S))
 assert sum(map(len,S))>=e
 # path intersection and actual projected span dimension
 R=basis(Pi);Dcut=rank(R)-rank(sum(red(x,J)<<(m*i)for i,x in enumerate(pieces(v,m,9)))for v in R)
 assert Dcut>=sum(map(len,S))-theta
 print('E,aff,h,theta,sig2,local right supports,j,S,Dcut',E,len(BA),e,theta,sig2,list(map(len,U)),j,list(map(len,S)),Dcut,flush=True)
 if j:
  T1,m1=projection_B(T,m,J)
  assert len(T1)==len(T)-3*j-Dcut
  print('projected genuine',m1,len(T1),'saving',len(T)-len(T1),flush=True)
 return E,len(BA),e,j,theta,sig2
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','left2-positive.json','eta-scalar13.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','aug1.json','aug3.json','mixed-mult.json','basis-bad.json','weight-counter.json'):
  m,T=load(tag);brent(T,m);print(tag,m,len(T),flush=True);cond(T,m)
