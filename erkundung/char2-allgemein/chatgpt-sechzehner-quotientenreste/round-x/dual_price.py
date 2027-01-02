from base import *
from fast import *
def lift_check(T,m,tag):
 brent(T,m);assert rank(sum(b<<(2*m*i)for i in range(6)if a>>i&1)for a,b,c in T)==len(T)
 O=[];Pi=[];Y=[[],[],[]];Oidx=[];D=[[],[],[]]
 for i,(a,b,c0)in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)]
  Pi.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
  for c,(P,z)in enumerate(row):D[c].append(ten(P,z,m))
  if p and q and p!=q:O.append(row);Oidx.append(i)
  else:Y[next(d for d,(P,z)in enumerate(row)if not P)].append(i)
 o=len(O);v=rank(Pi);sig3=[v-rank(D[c])-len(Y[c])for c in range(3)]
 Pio=[Pi[i]for i in Oidx]
 L=fk([sum(z<<((3*(P-1)+c)*m)for c,(P,z)in enumerate(row))for row in O]);b=len(L)
 RO=fk(Pio);ea=len(RO)-b
 LL=[];M=[];deltas=[];actual=[];Tups=[]
 N=lambda w: xor(ten(row[0][0],row[1][1],m)for i,row in enumerate(O)if w>>i&1)
 for c in range(3):
  B=basis(l&sum(1<<i for i,row in enumerate(O)if row[c][0]==p)for l in L for p in range(1,8));LL.append(B)
  D0=basis(Pi[i]for i in Y[c]);Q=[red(xor(Pio[i]for i in range(o)if w>>i&1),D0)for w in B]
  K=fk(Q);W=[xor(w for i,w in enumerate(B)if h>>i&1)for h in K];deltas.append(len(B)-len(W));assert len(B)-len(W)<=sig3[c]
  M.append(W)
  N0=lambda w:xor(ten(row[c][0],row[(c+1)%3][1],m)for i,row in enumerate(O)if w>>i&1)
  A=[N0(w)for w in W];actual.append(basis(A));assert rank(A)==len(A)
  for w,u in zip(W,A):
   # validate actual output functional at every Omega and other Y label
   mask=sum(((T[i][2]&u).bit_count()%2)<<j for j,i in enumerate(Oidx))
   assert mask==w
   assert not any((T[i][2]&u).bit_count()%2 for d in range(3)if d!=c for i in Y[d])
  for l in L:assert rank(actual[-1]+[N(l)])==len(actual[-1])
 S=sum(map(len,LL));A=sum(actual,[]);H=rank(A);d0=sum(map(len,M))-H
 h=[len(fi(actual[c],actual[d]))for c,d in combinations(range(3),2)]
 tr=len(fi(fi(actual[0],actual[1]),actual[2]));assert tr==b
 R=[fi(B,RO)for B in LL]
 K0=sum(map(len,R))-rank(sum((list(U)for U in R),[]))
 assert d0==K0 and 2*b<=d0<=2*b+ea
 assert H>=S-2*b-ea-sum(sig3)
 print(tag,'m,r,b,ea,S,sigma3,delta,H,pair,trip,kernel',m,len(T),b,ea,S,sig3,deltas,H,h,tr,d0)
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','actual_pair_witness.json'):
  if (PTH/p).exists():
   m,T=load(p);lift_check(T,m,p)
