from cubic_y import *
from dual_price import *
def calc_price(T,m):
 O,Pi,Y,I,D,L,LL,M,H=data(T,m)
 N,F=get_transport(T,m);o=len(O);b=len(L);v=rank(Pi)
 sigma=[v-rank(D[c])-len(Y[c])for c in range(3)]
 B=[basis(Pi[i]for i in Y[c])for c in range(3)]
 obs=[sum(red(xor(Pi[I[j]]for j,row in enumerate(O)if row[c][0]==p and l>>j&1),B[c])<<(9*m*(7*c+p-1))for c in range(3)for p in range(1,8))for l in L]
 V=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk(obs)]
 Z=[];W=[];hh=[];cc=[]
 for row in O:
  p,x=row[0];q,y=row[1];r,z=row[2];n=cross(p,q)
  h=(F(x)>>((p&-p).bit_length()-1)*N)&((1<<N)-1)
  hh.append(h);cc.append(ten(p,y,m))
 for l in V:
  Z0=[0]*42
  for i,row in enumerate(O):
   if l>>i&1:Z0[FR.index((cross(row[0][0],row[1][0]),tuple(P for P,x in row)))]^=hh[i]
  Z.append(sum(x<<(N*i)for i,x in enumerate(Z0)))
  W.append(sum(xor(z for i,z in enumerate(Z0)if C[i]>>k&1)<<(k*N)for k in range(108)))
 D0=basis(sum(D,[]));c=b-rank(red(xor(cc[i]for i in range(o)if l>>i&1),D0)for l in L)
 FD=[basis(sum(F((x>>(m*i))&((1<<m)-1))<<(3*N*i)for i in range(3))for x in U)for U in D]
 xiF=sum(map(len,FD))-rank(sum(FD,[]));xi=sum(rank(U)for U in D)-len(D0);dR=len(D0)-rank(sum(FD,[]))
 O0=[]
 for P in range(1,8):
  Hc=[basis(h for h,row in zip(hh,O)if row[c][0]==P)for c in range(3)]
  O0.append(fi(fi(Hc[0],Hc[1]),Hc[2]))
 w=rank(W);z=rank(Z);e=o-3*N
 assert e>=0 and 7*(len(V)-z-c)<=2*e
 assert 4*(z-w)<=xi+dR
 assert 12*sum(map(len,O0))<=7*xiF
 assert 28*(b-6*sum(sigma)-c-w)<=8*e+7*(xi+dR)
 print('m,r,N,b,bvalid,e,c,xi,dR,xiF,Zrank,visible',m,len(T),N,b,len(V),e,c,xi,dR,xiF,z,w)
if __name__=='__main__':
 G=[sum(1<<j for j,(n,fr) in enumerate(FR)if fr[c]==P)for P in range(1,8)for c in range(3)]
 K=null(G,42);assert len(K)==26
 N0=[sum(1<<j for j,(n,fr) in enumerate(FR)if n>>i&1)for i in range(3)]
 for psi in (1,2,3):
  V=[xor(C[i]for i in range(42)if z>>i&1)for z in K]
  R=[sum(((x>>j)&1)<<i for i,x in enumerate(V))for j,k in enumerate(KEY)if k[1]==psi]
  J=basis(xor(x for i,x in enumerate(K)if w>>i&1)for w in null(R,len(K)))
  assert tuple(canonical(J))==tuple(canonical(N0))
  print('color',psi,'rank',rank(R),'kernel exactly 3 normal-linear rows')
 for pn in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json'):
  m,T=load(pn);calc_price(T,m)
