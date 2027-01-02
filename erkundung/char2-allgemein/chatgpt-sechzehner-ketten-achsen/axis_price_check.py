from common import *
def check(T,m,tag):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L)
 W=[(l,i)for i in range(3)for l in L];ww=[[sum(1<<j for j,row in enumerate(O)if row[c][0]>>i&1)&l for l,i in W]for c in range(3)]
 Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];C=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk([xor(Ccols[j]for j in range(o)if l>>j&1)for l in L])];cl=len(C)
 eb=o-rank(Pi[j]for j in I)-b
 Q=[[xor(Pi[I[j]]for j in range(o)if x>>j&1)for x in wc]for wc in ww]
 raw=rank(x|(y<<(9*m))for x,y in zip(Q[0],Q[1]))
 K=fk([red(x,L0)|(red(y,L0)<<o) for x,y in zip(ww[0],ww[1]) for L0 in (basis(L),)])
 V=[[xor(x for j,x in enumerate(ww[c])if z>>j&1)for z in K]for c in range(3)]
 d0=len(K)-rank(x|(y<<o)for x,y in zip(V[0],V[1]));assert d0<=cl
 K0=[fk(U)for U in V];Ls=[basis(xor(x for j,x in enumerate(V[(c+1)%3])if k>>j&1)for k in K0[c])for c in range(3)]
 cij=[fi(U,C)for U in Ls];ax=sum(len(U)-len(A)for U,A in zip(Ls,cij));d=b-len(K)
 for i in range(3):assert all(red(x,basis(C))==0 for x in fi(Ls[i],basis(V[i])))
 # choose sections / point projections exactly as in the direct proof
 R0=[];Ac=[]
 for i in range(3):
  b0=basis(cij[i]);S=[]
  for x in Ls[i]:
   if red(x,b0):b0=basis(b0+[x]);S.append(x)
  Ac.append(S);U0=basis(V[i]+list(cij[i]));B0=U0+S;assert rank(B0)==len(B0)
  # extend to basis of Λ, quotient projection onto S
  D0=basis(B0)
  for l in L:
   if red(l,D0):D0=basis(D0+[l]);B0.append(l)
  assert len(B0)==b
  j=(i+1)%3
  R0.append([ (coord(B0,x)>>len(U0))&((1<<len(S))-1)for x in V[j]])
 J=fk([sum(R0[i][j]<<(i*b)for i in range(3))for j in range(len(K))]);k=len(J);assert k==len(K)-ax
 Vr=[[xor(x for j,x in enumerate(U)if z>>j&1)for z in J]for U in V]
 # directly form chain space for the residual
 A,B=Vr[:2]
 Ch=fk([x for x in B]+[x|(y<<o)for x,y in zip(A,B)]+[x<<o for x in A])
 # z0,z1,z2 map to w1(z0)+w0(z1), w1(z1)+w0(z2)
 for z in Ch:
  y=(z>>k)&((1<<k)-1);v=xor(x for j,x in enumerate(Vr[2])if y>>j&1);assert red(v,basis(C))==0
 assert len(Ch)<=cl+3*d0+sum(map(len,cij))<=7*cl
 assert k<=2*d+7*cl and ax>=b-3*d-7*cl
 if cl==0:assert d>=0 and k<=2*d
 delta=sum(sum(rank(row[c][1]for row in O if row[c][0]==P)for P in range(1,8))-rank(ten(row[c][0],row[c][1],m)for row in O)for c in range(3))
 D0=min(2*eb,delta);assert raw>=2*b+d-D0
 assert 3*raw+ax>=7*b-3*D0-7*cl
 # pure axis equality: compute the actual joint projector operators over F2 from coefficient maps
 if cl==0 and len(K)==b and any(len(U)==b for U in Ls)and b:
  i=next(i for i,U in enumerate(Ls)if len(U)==b);j=(i+1)%3
  Z=[]
  for l in L:
   h=coord(V[j],l);assert h is not None
   z=xor(v for k,v in enumerate(K)if h>>k&1);Z.append(z)
  Zj=[[((u>>(i*b))&((1<<b)-1))for u in Z]for i in range(3)]
  def app(M,x):return xor(y for i,y in enumerate(M)if x>>i&1)
  assert all(app(A,app(A,1<<i))==app(A,1<<i)for A in Zj for i in range(b))
  assert all(app(A,app(B,1<<i))==app(B,app(A,1<<i))for A,B in combinations(Zj,2)for i in range(b))
  eig=[]
  for p0 in range(8):
   ker0=fk([sum((app(Zj[j],1<<i)^((1<<i)if p0>>j&1 else 0))<<(j*b)for j in range(3))for i in range(b)]);eig.append(len(ker0))
   if p0==0:assert not ker0
   for z in ker0:
    l=xor(v for i,v in enumerate(L)if z>>i&1)
    for t,row in enumerate(O):
     if l>>t&1:assert all(dot0==(1 if c!=next(i for i,U in enumerate(Ls)if len(U)==b) else 0)for c,(P,x)in enumerate(row)for dot0 in ((P&p0).bit_count()%2,))
  assert sum(eig)==b
 else:eig=[]
 print(tag,'m,r,b,c,raw,Kprime,goodaxes,residual,gap,chain',m,len(T),b,cl,raw,len(K),ax,k,d,len(Ch),'pure eigen',eig)
 if tag=='left2-positive.json':assert (b,cl,len(K),ax,k,d)==(3,0,2,0,2,1) and len(Ch)==0
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','left1-actual.json','left2-actual.json','left1-positive.json','left2-positive.json'):
  m,T=load(tag);check(T,m,tag)
