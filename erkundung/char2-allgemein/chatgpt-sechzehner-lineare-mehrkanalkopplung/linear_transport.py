from common import *
# direct linear weight approach -- no C polar needed

def calc(T,m,tag):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,LL,M,H=data(T,m);o=len(O);b=len(L);v=rank(Pi)
 sig=[v-rank(D[c])-len(Y[c])for c in range(3)]
 assert min(sig)>=0
 N,F=get_transport(T,m)
 W=[(l,i)for i in range(3)for l in L]
 weights=[[sum(((row[c][0]>>i)&1)<<j for j,row in enumerate(O))&l for l,i in W]for c in range(3)]
 TQ=[[xor(Pi[I[j]]for j in range(o)if w>>j&1)for w in ww]for ww in weights]
 B=[basis(Pi[i]for i in Y[c])for c in range(3)]
 assert all(len(B[c])==len(Y[c])for c in range(3))
 obs=[[red(q,B[c]) for q in TQ[c]]for c in range(3)]
 assert all(rank(obs[c])<=sig[c]for c in range(3))
 U=fk([sum(obs[c][i]<<(9*m*c)for c in range(3))for i in range(3*b)]);w=len(U);assert w>=3*b-sum(sig)
 WW=[[xor(x for j,x in enumerate(weights[c])if u>>j&1)for u in U]for c in range(3)]
 TQ2=[[xor(Pi[I[j]]for j in range(o)if x>>j&1)for x in ww]for ww in WW]
 DD=[[coord([Pi[i]for i in Y[c]],x)for x in Q]for c,Q in enumerate(TQ2)];assert all(x is not None for Q in DD for x in Q)
 # actual C verification of every weighted relation; derive target from A x B products on first input coordinate and matching right
 for c in range(3):
  for k,u in enumerate(U):
   mask=sum(1<<I[j]for j in range(o)if WW[c][k]>>j&1)^sum(1<<i for j,i in enumerate(Y[c])if DD[c][k]>>j&1)
   E=xor(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for t,(a,bb,cc)in enumerate(T)if mask>>t&1)
   targ=sum(((E>>((2*i)*2*m+j))&1)<<(i*m+j)for i in range(3)for j in range(m)) # extract matched inner bit0
   assert all(((cc&targ).bit_count()%2)==((mask>>t)&1)for t,(a,bb,cc)in enumerate(T))
 def outer(P,x):
  z=F(x);s=(z>>(((P&-P).bit_length()-1)*N))&((1<<N)-1);assert z==ten(P,s,N);return s
 Hpc={(P,c):[]for P in range(1,8)for c in range(3)};Ypc={(P,c,d):[]for P in range(1,8)for c in range(3)for d in range(3)if c!=d};Opc={key:[]for key in Hpc}
 Lpc={(P,c):[0]*w for P in range(1,8)for c in range(3)};Epc={key:[0]*w for key in Ypc};BD={(P,d):([],[])for P in range(1,8)for d in range(3)}
 for j,row in enumerate(O):
  for c,(P,x)in enumerate(row):
   h=outer(P,x);Opc[P,c].append(h)
   for k in range(w):
    if WW[(c+1)%3][k]>>j&1:Lpc[P,c][k]^=h
 for t,(a,bb,cc)in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));r=p^q
  x,y=bb>>m,bb&((1<<m)-1);row=[(p,x),(q,y),(r,x^y)]
  for c,(P,z)in enumerate(row):
   if P:Hpc[P,c].append(outer(P,z))
  if p and q and r:continue
  P=p or q;d=next(c for c,(Q,z)in enumerate(row)if not Q);c,e=[i for i in range(3)if i!=d];idx=Y[d].index(t)
  col=sum(((x>>idx)&1)<<j for j,x in enumerate(DD[d]));h0=outer(P,row[c][1]);h1=outer(P,row[e][1]);BD[P,d][0].append(h0|(h1<<N));BD[P,d][1].append(col)
  for c,(Q,z)in enumerate(row):
   if Q:
    h=outer(P,z);Ypc[P,c,d].append(h)
    for i in range(w):
     if col>>i&1:Epc[P,c,d][i]^=h
 Hpc={k:basis(U)for k,U in Hpc.items()};Ypc={k:basis(U)for k,U in Ypc.items()};Opc={k:basis(U)for k,U in Opc.items()}
 A=[]
 for c in range(3):
  H0=Hpc[1,c]
  for P in range(2,8):H0=list(fi(H0,Hpc[P,c]))
  A.append(basis(H0))
 gauge=[];interdim=0;locdim=0;sumh=0;lb=0
 for c in range(3):
  for d in range(3):
   if c==d:continue
   R=[u^v for u,v in zip(Epc[7,c,d],Lpc[7,c])];assert all(red(x,A[c])==0 for x in R)
   for P in range(1,8):assert [u^v for u,v in zip(Epc[P,c,d],Lpc[P,c])]==R
   gauge.append(rank(R))
  d,e=[i for i in range(3)if i!=c]
  for P in range(1,8):
   U0=[basis(red(x,A[c])for x in Ypc[P,c,f])for f in (d,e)];I0=fi(*U0)
   LL0=basis(red(x,A[c])for x in Lpc[P,c]);assert all(red(x,I0)==0 for x in LL0)
   interdim+=len(I0);locdim+=len(LL0)
   H0=rank(red(x,A[c])for x in Hpc[P,c]);O0=rank(red(x,A[c])for x in Opc[P,c]);lb+=H0-O0+2*len(LL0)
   sumh+=sum(map(len,U0));assert sum(map(len,U0))>=H0-O0+2*len(LL0)
 price=0;quot=0;oldrank=0;sylv=0;bu=dv=0;exc=0
 for P in range(1,8):
  for d in range(3):
   c,e=[i for i in range(3)if i!=d];B0,D0=BD[P,d];y=len(B0);u=rank(B0);v0=rank(D0)
   rq=rank(red(x,A[c])|(red(z,A[e])<<N) for x,z in zip(Lpc[P,c],Lpc[P,e]));rr=rank(x|(z<<N)for x,z in zip(Epc[P,c,d],Epc[P,e,d]))
   assert rq<=rr<=rq+len(A[c])+len(A[e]);assert y>=max(rr,u+v0-rr)
   lo=max(rq,u+v0-rq-len(A[c])-len(A[e]),u,v0);bu+=u;dv+=v0;exc+=v0-rq
   assert y>=lo;quot+=rq;oldrank+=rr;sylv+=max(rr,u+v0-rr,u,v0);price+=lo
 rD=rank(sum(DD[c][j]<<(len(T)*c)for c in range(3))for j in range(w))
 rW=rank(sum(TQ[c][j]<<(9*m*c)for c in range(3))for j in range(3*b))
 Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];cl=b-rank(xor(Ccols[j]for j in range(o)if l>>j&1)for l in L);ea=o-rank(Pi[j]for j in I)-b
 OG={(P,c):basis(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3)}
 OC=[basis(ten(P,x,m)for P in range(1,8)for x in OG[P,c])for c in range(3)]
 delta=sum(map(len,OG.values()))-sum(map(len,OC));dr=sum(len(Q)-rank(sum(F((x>>(m*i))&((1<<m)-1))<<(3*N*i)for i in range(3))for x in Q)for Q in OC)
 lower=2*b-2*cl-min(2*ea,delta);assert rW>=lower and rD>=lower-sum(sig)
 Lall=[sum(red(Lpc[P,c][j],A[c])<<((3*(P-1)+c)*N) for P in range(1,8)for c in range(3))for j in range(w)]
 vis=rank(Lall);vlower=lower-sum(sig)-dr-6*sum(map(len,A));assert vis>=vlower and len(T)-o>=2*vis
 oh=sum(rank(outer(fr[0],row[0][1])for row in O if tuple(P for P,x in row)==fr)for n,fr in FR)
 loss=o-oh+len(T)-o-bu;assert exc<=len(T)-o-bu+14*sum(map(len,A))
 print('GLOBAL rank price cl,ea,delta,res',cl,ea,delta,dr,'raw lower',lower,'visible',vis,'visible lower',vlower,'projection count loss',loss)
 rw0=rank(sum(weights[c][j]<<(o*c)for c in range(3))for j in range(3*b))
 Kraw=fk([sum(TQ[c][j]<<(9*m*c)for c in range(3))for j in range(3*b)])
 kr=[len(Kraw)-rank(xor((x>>(i*b))&((1<<b)-1)for i in range(3)if n>>i&1)for x in Kraw)for n in range(1,8)]
 print('raw kernel normal cuts',kr)
 print('per-color D ranks',[rank(x)for x in DD]);print('raw mask rank',rw0,'joint compensator rank',rD,'raw weighted map rank',rW,'raw domain',3*b)
 print(tag,'m,r,N,3b,w,sigma3',m,len(T),N,3*b,w,sig,'common',list(map(len,A)),'gauge-rank',sum(gauge),'overlap/local',interdim,locdim,'Y',len(T)-o,'B/D/quot/price',bu,dv,quot,price,'dual-excess',exc,'path lower/sum',lb,sumh)
 return w
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json'):
  m,T=load(tag);calc(T,m,tag)
