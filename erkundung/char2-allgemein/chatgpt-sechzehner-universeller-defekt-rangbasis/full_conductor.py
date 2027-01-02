from common import *
from itertools import combinations

def val(x,y):return (x&y).bit_count()%2
def calc(T,m,tag):
 brent(T,m); O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L);N,F=get_transport(T,m);BX=[(P,c)for P in range(1,8)for c in range(3)]
 G={B:basis(row[B[1]][1]for row in O if row[B[1]][0]==B[0])for B in BX};off={};g=0
 for B in BX:off[B]=g;g+=len(G[B])
 # formal group sum in coordinates, W image
 ph=[sum(coord(G[P,c],x)<<off[P,c]for c,(P,x)in enumerate(row))for row in O];W=basis(ph);assert len(W)==o-b
 # conductor: d in G s.t. each P_i d_B in W
 Pm=[sum(((1<<len(G[P,c]))-1)<<off[P,c]for P,c in BX if P>>i&1)for i in range(3)]
 dcols=[sum(red((1<<j)&Pm[i],W)<<(g*i)for i in range(3))for j in range(g)];DC=fk(dcols);ec=len(DC)
 D0=basis(ten(P,x,m)for B in BX for x in G[B]for P in [B[0]]);delta=g-len(D0);assert ec<=delta
 # explicit universal width, maps, class dependencies
 U=null(W,g);mu=len(U);X=[sum(((u>>j)&1)<<i for i,u in enumerate(U))for j in range(g)]
 GB={B:[X[off[B]+j]for j in range(len(G[B]))]for B in BX};DU=basis(ten(P,xx,mu)for (P,c),V in GB.items()for xx in V);assert g-len(DU)==ec
 def UX(B,x):return xor(v for j,v in enumerate(GB[B])if coord(G[B],x)>>j&1)
 CU=[red(ten(row[0][0],UX((row[1][0],1),row[1][1]),mu),DU)for row in O];CA=[red(ten(row[0][0],row[1][1],m),D0)for row in O];cu=o-rank(CU);ca=o-rank(CA)
 ma=rank(x for row in O for P,x in row);d=mu-ma;gu=3*mu-len(DU)-rank(CU);ga=3*ma-len(D0)-rank(CA);assert 3*d==(delta-ec)+(ca-cu)+(gu-ga)
 # actual conductor lifts, preferred basis of W; decode F^Omega
 H=[];NH=[]
 for row in O:
  p,x=row[0];q,y=row[1];h=(F(x)>>(N*((p&-p).bit_length()-1)))&((1<<N)-1);H.append(h);NH.append(ten(cross(p,q),h,N))
 j0=rank([h|(n<<N) for h,n in zip(H,NH)]);assert rank(NH)==3*N
 Ds=[];ts=[];Vs=[];Ws=[];Ps=[];Hps=[];As=[]
 def aff(U):
  a=U[0]^U[1]^U[2];M=[U[i-1]^a for i in (1,2,4)];assert all(xor(M[i]for i in range(3)if P>>i&1)^a==U[P-1]for P in range(1,8));return a,M
 # independent W vectors with original coefficient indexes
 B=[];idx=[]
 for j,x in enumerate(ph):
  if rank(B+[x])>len(B):B.append(x);idx.append(j)
 for h in DC:
  ds=[xor(x for j,x in enumerate(G[B0])if h>>(off[B0]+j)&1)for B0 in BX];vv=[]
  assert xor(ten(P,x,m)for (P,c),x in zip(BX,ds))==0
  for i in range(3):
   z=coord(B,h&Pm[i]);assert z is not None;w=sum(1<<j for k,j in enumerate(idx)if z>>k&1);vv.append(w)
   assert xor(ph[t]for t in range(o)if w>>t&1)==h&Pm[i]
  Hval=[]
  for (P,c),x in zip(BX,ds):
   f=F(x);hh=(f>>(N*((P&-P).bit_length()-1)))&((1<<N)-1);assert f==ten(P,hh,N);Hval.append(hh)
  for c in range(3):aff([Hval[i]for i,(P,d0)in enumerate(BX)if d0==c])
  hv=[xor(Hval[i]for i,(P,c)in enumerate(BX)if P==p)for p in range(1,8)];assert len(set(hv))==1;hstar=hv[0]
  for i in range(3):
   assert xor(H[t]for t in range(o)if vv[i]>>t&1)==0;assert xor(NH[t]for t in range(o)if vv[i]>>t&1)==ten(1<<i,hstar,N)
  DP=[xor(ds[i]for i,(P,c)in enumerate(BX)if P==p)for p in range(1,8)];a,MM=aff(DP);assert F(a)==0 and all(F(MM[i])==ten(1<<i,hstar,N)for i in range(3))
  ac=[aff([Hval[i]for i,(P,d0)in enumerate(BX)if d0==c])[0]for c in range(3)]
  ts.append(hstar);Vs.append(vv);Ws+=vv;Ps.append(sum(x<<(m*i)for i,x in enumerate(DP)));Hps.append(sum(x<<(N*i)for i,x in enumerate(Hval)));As.append(a|(sum(x<<(N*i)for i,x in enumerate(ac))<<m));Ds.append(ds)
 t=rank(ts);w=rank(L+Ws)-b;K0=fk(ts);w0=rank(L+[xor(vv[i]for j,vv in enumerate(Vs)if z>>j&1)for z in K0 for i in range(3)])-b;assert w0==w-3*t
 f=rank(xor((p|(h<<(7*m)))for j,(p,h)in enumerate(zip(Ps,Hps))if z>>j&1)for z in K0);a=rank(xor(v for j,v in enumerate(As)if z>>j&1)for z in K0);assert w0>=ec-t+max((f+1)//2,a);assert j0+b+w0<=o
 # local normal system with class-coeff included. Give full class kernel rank and exact conductor rank.
 # G_B relation space R_B within term coefficient slots local, evaluate local basis at each term
 RB={B0:fk([row[B0[1]][1]for row in O if row[B0[1]][0]==B0[0]])for B0 in BX};inds={B0:[t for t,row in enumerate(O)if row[B0[1]][0]==B0[0]]for B0 in BX};ss=sum(map(len,RB.values()));assert ss==3*o-g
 oo={};dirs={};nn=0
 for P,c in BX:oo[P,c]=nn;dirs[P,c]=[j for j in range(3)if 1<<j!=P&-P];nn+=2*len(RB[P,c])
 normal=[];cl=[]
 for j,row in enumerate(O):
  p,q,r=[P for P,x in row];F0=[]
  for c,P in enumerate((p,q,r)):
   B0=P,c;pos=inds[B0].index(j);coord0=sum(((v>>pos)&1)<<i for i,v in enumerate(RB[B0]));F0.append([coord0<<(oo[B0]+len(RB[B0])*dirs[B0].index(i))if i in dirs[B0]else 0 for i in range(3)])
  n=cross(p,q);normal.extend(xor(F0[0][i]^F0[c][i]for i in range(3)if n>>i&1)for c in (1,2));ep=next(i for i in range(1,8)if not val(i,p)and val(i,r));eq=next(i for i in range(1,8)if not val(i,q)and val(i,r));cl.append(xor(F0[0][i]^F0[2][i]for i in range(3)if ep>>i&1)^xor(F0[1][i]^F0[2][i]for i in range(3)if eq>>i&1))
 R=rank(normal);Rall=rank(normal+cl);cfull=Rall-R;assert cfull==cu and nn-Rall-3*b==ec # local-class full constraints represent all universal class relations
 print(tag,'m,r,o,b',m,len(T),o,b,'g,delta,econd,quot',g,delta,ec,d,'c_u,c_x,gap_u,gap_x',cu,ca,gu,ga,'trace,w0,J0',t,w0,j0,'local normal rank, slack',R,2*o-R,'class rank',cfull,flush=True)
 return dict(dc=DC,phi=ph,D=G,mu=mu,ec=ec,d=d,t=t,delta=delta,j0=j0,b=b,o=o,ga=ga,ca=ca,cu=cu,F=F,Ds=Ds,Vs=Vs,ts=ts)
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','left1-positive.json','left2-positive.json','eta-scalar13.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','aug1.json','aug3.json'):
  m,T=load(tag);calc(T,m,tag)
