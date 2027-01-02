from common import *
# actual unprojected LT transport, affine error per color

def calc(T,m,tag):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L);v=rank(Pi)
 sig=[v-rank(D[c])-len(Y[c])for c in range(3)]
 W=[(l,i)for i in range(3)for l in L];ww=[[sum(1<<j for j,row in enumerate(O)if row[c][0]>>i&1)&l for l,i in W]for c in range(3)]
 Q=[[xor(Pi[I[j]]for j in range(o)if w>>j&1)for w in ww0]for ww0 in ww];B=[basis(Pi[i]for i in Y[c])for c in range(3)]
 obs=[[red(q,B[c]) for q in Q[c]]for c in range(3)];U=fk([sum(obs[c][i]<<(9*m*c)for c in range(3))for i in range(3*b)]);w=len(U)
 WW=[[xor(x for j,x in enumerate(ww[c])if u>>j&1)for u in U]for c in range(3)];Q2=[[xor(Pi[I[j]]for j in range(o)if x>>j&1)for x in u]for u in WW]
 DD=[[coord([Pi[i]for i in Y[c]],x)for x in Q]for c,Q in enumerate(Q2)]
 HG={(P,c):[]for P in range(1,8)for c in range(3)};OG={key:[]for key in HG};YG={(P,c,d):[]for P,c in HG for d in range(3)if c!=d};L0={key:[0]*w for key in HG};E0={key:[0]*w for key in YG};BD={(P,d):([],[])for P,c in HG for d in range(3)}
 for j,row in enumerate(O):
  for c,(P,x)in enumerate(row):
   OG[P,c].append(x)
   for i in range(w):
    if WW[(c+1)%3][i]>>j&1:L0[P,c][i]^=x
 for t,(a,bb,cc)in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));r=p^q
  x,y=bb>>m,bb&((1<<m)-1);row=[(p,x),(q,y),(r,x^y)]
  for c,(P,z)in enumerate(row):
   if P:HG[P,c].append(z)
  if p and q and r:continue
  P=p or q;d=next(c for c,(Q,z)in enumerate(row)if not Q);c,e=[i for i in range(3)if i!=d];idx=Y[d].index(t)
  col=sum(((x>>idx)&1)<<j for j,x in enumerate(DD[d]));BD[P,d][0].append(row[c][1]|(row[e][1]<<m));BD[P,d][1].append(col)
  for c,(Q,z)in enumerate(row):
   if Q:
    YG[P,c,d].append(z)
    for i in range(w):
     if col>>i&1:E0[P,c,d][i]^=z
 def diff(P,c,d):return [a^b for a,b in zip(L0[P,c],E0[P,c,d])]
 # affine error in each c,d: collect full maps of W into actual Hamming relation space
 hspace=[basis(sum(x<<(m*(P-1))for P,x in enumerate([],1))for i in ()) for c in range(3)]
 affrank=[];homrank=[];const=[];deltas=[];gauge=[];K0=[]
 for c in range(3):
  G=[basis(HG[P,c])for P in range(1,8)];delta=sum(map(len,G))-rank(D[c]);deltas.append(delta)
  D0=[];D1=[]
  for d in range(3):
   if d==c:continue
   M=[sum(diff(P,c,d)[i]<<(m*(P-1))for P in range(1,8))for i in range(w)];assert all(xor(ten(P,diff(P,c,d)[i],m)for P in range(1,8))==0 for i in range(w));D0+=M;D1.append(M)
   for i in range(w):
    a=xor(diff(P,c,d)[i]for P in range(1,8));T1=[diff(1<<j,c,d)[i]^a for j in range(3)]
    assert all(diff(P,c,d)[i]==a^xor(T1[j]for j in range(3)if P>>j&1)for P in range(1,8))
  rr=rank(D0);assert rr<=delta;affrank.append(rr)
  err=[sum(D1[d][i]<<(7*m*d)for d in range(2))for i in range(w)];K0.append(err);gauge.append(rank(err))
  const.append(rank(xor((v>>(m*(P-1)))&((1<<m)-1)for P in range(1,8))for v in basis(D0)))
 # cut joint affine errors as a subspace of W_val, cost ≤ 2 sum full-color delta
 J=fk([sum(K0[c][i]<<(14*m*c)for c in range(3))for i in range(w)]);assert len(J)>=w-2*sum(deltas)
 def restrict(Q):return [xor(x for j,x in enumerate(Q)if z>>j&1)for z in J]
 # unprojected local ranks on full W_val with error spans rather than cutting all channels
 lb=0;tot=0;lb2=0;real=0;part=0;ell0=0
 for P,c in HG:
  d,e=[i for i in range(3)if i!=c];A=basis(diff(P,c,d)+diff(P,c,e))
  # local quotient by common error span; no F needed
  Lbar=basis(red(x,A)for x in L0[P,c]);Bbar=[basis(red(x,A)for x in YG[P,c,f])for f in (d,e)];assert all(red(x,fi(*Bbar))==0 for x in Lbar);ell0+=len(Lbar)
  H0=rank(red(x,A)for x in HG[P,c]);O0=rank(red(x,A)for x in OG[P,c]);lb+=H0-O0+2*len(Lbar);tot+=sum(map(len,Bbar))
  lr=rank(restrict(L0[P,c]));assert lr<=len(fi(basis(YG[P,c,d]),basis(YG[P,c,e])));lb2+=lr
 for P in range(1,8):
  for d in range(3):
   c,e=[i for i in range(3)if i!=d];A=basis(diff(P,c,d));B0=basis(diff(P,e,d));q=rank(red(x,A)|(red(z,B0)<<m)for x,z in zip(L0[P,c],L0[P,e]));rr=rank(x|(z<<m)for x,z in zip(E0[P,c,d],E0[P,e,d]));assert q<=rr<=q+len(A)+len(B0)
   U,V=BD[P,d];y=len(U);u=rank(U);v0=rank(V);assert y>=max(rr,u+v0-rr,u,v0);assert y==u # fixed label A, independent products
   real+=rr;part+=q
 print(tag,'m,r,w,δfull',m,len(T),w,deltas,'aff rank',affrank,'const',const,'joint err',gauge,'cut',len(J),'local rank',ell0,'DP',lb,tot,'cut L',lb2,'real/quot',real,part,'Y',len(T)-o)
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','left2-positive.json'):
  m,T=load(tag);calc(T,m,tag)
