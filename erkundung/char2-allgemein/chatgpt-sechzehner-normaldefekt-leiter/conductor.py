from common import *
from itertools import combinations
from fractions import Fraction

def val(f,s):return (f&s).bit_count()%2

def scalar_table():
 F=[sum((bool(a&8)^bool(val(a,P)))<<(P-1)for P in range(1,8))for a in range(16)]
 W=[sum(1<<(P-1)for P in range(1,8)if P>>i&1)for i in range(3)]
 for j in range(1,5):
  L={canonical(A)for A in combinations(range(1,16),j)if rank(A)==j};counts=Counter(rank(F[u]&v for u in U for v in W)for U in L);H=[U for U in L if all(u<8 for u in U)];hom=Counter(rank(F[u]&v for u in U for v in W)for U in H)
  assert min(counts)>=Fraction(3*j,2) and (not hom or min(hom)>=2*j)
  print('scalar affine dimension',j,'hist',sorted(counts.items()),'homogeneous',sorted(hom.items()))

 def mul(a,b):
  c=0
  while b:
   if b&1:c^=a
   b>>=1;a<<=1
   if a&8:a^=11
  return c
 from itertools import product
 def ans(x,P):return x[0]^xor(x[i+1]for i in range(3)if P>>i&1)
 A={tuple(mul(P,ans(x,P))for P in range(1,8)):x for x in product(range(8),repeat=4)}
 B={tuple(mul(mul(P,P),ans(x,P))for P in range(1,8)):x for x in product(range(8),repeat=4)}
 J=A.keys()&B.keys();assert len(J)==64 and all(A[z][0]==0 for z in J)
 print('F8 two weights intersections',len(J),'first constants identically zero')
 import random
 rng=random.Random(274)
 for width in (1,2,3,7,13,31):
  for _ in range(50):
   U=basis(rng.randrange(1,1<<(4*width))for i in range(rng.randrange(1,min(4*width,20)+1)));e=len(U)
   fs=[[(u&((1<<width)-1))^xor((u>>(width*(i+1)))&((1<<width)-1)for i in range(3)if P>>i&1)for P in range(1,8)]for u in U]
   r=rank(sum(x<<(width*j)for j,x in enumerate(v)if (j+1)>>i&1)for v in fs for i in range(3));a=rank(u&((1<<width)-1)for u in U);assert r>=max((3*e+1)//2,e+a)
 print('affine multichannel exact controls',300)

def calc(T,m,tag,detail=False):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L);N,F=get_transport(T,m);BX=[(P,c)for P in range(1,8)for c in range(3)]
 ev=[sum(((l>>t)&1)<<i for i,l in enumerate(L))for t in range(o)];U={(P,c):basis(ev[t]for t,row in enumerate(O)if row[c][0]==P)for P,c in BX};S=sum(map(len,U.values()))
 # 2-coordinate gauge per box; variables are linear forms on the actual U_B
 off={};dirs={};v=0
 for P,c in BX:
  off[P,c]=v;dirs[P,c]=[j for j in range(3)if (1<<j)!=(P&-P)];v+=2*len(U[P,c])
 G=[];forms=[]
 for t,row in enumerate(O):
  # linear forms g_c represented by columns of bit masks in the gauge
  F0=[]
  H0=[]
  fr=tuple(P for P,x in row)
  for c,P in enumerate(fr):
   B=U[P,c];co=coord(B,ev[t]);assert co is not None
   F0.append([co<<(off[P,c]+len(B)*dirs[P,c].index(j)) if j in dirs[P,c]else 0 for j in range(3)])
   # 6 coordinates of common-v projection (fourth through sixth bits etc)
   H0+= [F0[-1][j]for j in dirs[P,c]]
  B=[sum(sum(((p^(P if p&(P&-P)else 0))>>j&1)<<l for l,j in enumerate(dirs[P,c]))<<(2*c)for c,P in enumerate(fr))for p in (1,2,4)]
  for z in null(B,6):G.append(xor(h for i,h in enumerate(H0)if z>>i&1))
  forms.append(F0)
 Z=null(G,v);e=len(Z)-3*b;assert e>=0
 # full ND image, no class independence assumed
 H=[];NH=[];ns=[]
 for row in O:
  p,x=row[0];q=row[1][0];n=cross(p,q);h=(F(x)>>(N*((p&-p).bit_length()-1)))&((1<<N)-1);H.append(h);NH.append(ten(n,h,N));ns.append(n)
 assert all(xor(H[t]for t in range(o)if l>>t&1)==xor(NH[t]for t in range(o)if l>>t&1)==0 for l in L)
 Jcols=[h|(n<<N)for h,n in zip(H,NH)];jr=rank(Jcols);nr=rank(NH);assert nr==3*N
 Ds=[];Ps=[];Hps=[];As=[];Vs=[];Hs=[];Pmom=[];Hstar=[];Vgroups=[]
 for z in Z:
  ds=[0]*21;vt=[0]*3
  for t,row in enumerate(O):
   g=[sum(val(f,z)<<i for i,f in enumerate(g))for g in forms[t]];p,q,r=[P for P,x in row];zz=coord([p,r],g[0]^g[2]);ww=coord([q,r],g[1]^g[2]);assert (zz^ww)>>1==0;vv=g[2]^(r if zz>>1 else 0)
   for c,(P,x)in enumerate(row):
    assert g[c]^vv in (0,P)
    if g[c]!=vv:ds[BX.index((P,c))]^=x
   for i in range(3):
    if vv>>i&1:vt[i]^=1<<t
  assert xor(ten(P,x,m)for (P,c),x in zip(BX,ds))==0
  for i in range(3):
   for j,(P,c)in enumerate(BX):assert xor(row[c][1]for t,row in enumerate(O)if vt[i]>>t&1 and row[c][0]==P)==(ds[j] if P>>i&1 else 0)
  DP=[xor(ds[BX.index((P,c))]for c in range(3))for P in range(1,8)];Hval=[]
  # Hamming affine values from seven rows: value at P equals a+M P
  def aff(W):
   a=W[0]^W[1]^W[2];M=[W[i-1]^a for i in (1,2,4)];assert all(xor(M[i]for i in range(3)if P>>i&1)^a==W[P-1]for P in range(1,8));return a,M
  a,MM=aff(DP)
  for (P,c),x in zip(BX,ds):
   f=F(x);hh=(f>>(N*((P&-P).bit_length()-1)))&((1<<N)-1);assert f==ten(P,hh,N);Hval.append(hh)
  ac=[aff([Hval[BX.index((P,c))]for P in range(1,8)])[0]for c in range(3)]
  hv=[xor(Hval[BX.index((P,c))]for c in range(3))for P in range(1,8)];assert len(set(hv))==1;hstar=hv[0]
  for i in range(3):
   assert xor(H[t]for t in range(o)if vt[i]>>t&1)==0
   assert xor(NH[t]for t in range(o)if vt[i]>>t&1)==ten(1<<i,hstar,N)
  assert F(a)==0
  for i in range(3):assert F(MM[i])==ten(1<<i,hstar,N)
  d0=sum(x<<(m*i)for i,x in enumerate(ds));Ds.append(d0);Ps.append(sum(x<<(m*i)for i,x in enumerate(DP)));Hps.append(sum(x<<(N*i)for i,x in enumerate(Hval)));As.append(a|(sum(x<<(N*i)for i,x in enumerate(ac))<<m));Vs.append(vt);Hstar.append(hstar);Vgroups+=vt
  for i in range(3):
   Pmom.append(sum(xor(ten(P,x,m)for j,((P,c0),x)in enumerate(zip(BX,ds))if c0==c and P>>i&1)<<(3*m*c)for c in range(3)))
 assert rank(Ds)==e
 e1=rank(L+Vgroups)-b;t=rank(Hstar);ea=rank([p|(h<<(7*m))for p,h in zip(Ps,Hps)]);a=rank(As);assert rank([p|(h<<(7*m))for p,h in zip(Ps,Hps)])>=t
 k0=fk(Hstar);V0=[xor(vv[i]for j,vv in enumerate(Vs)if u>>j&1)for u in k0 for i in range(3)];assert rank(L+V0)-b==e1-3*t
 assert 2*(e1-3*t)>=2*(e-t)+(ea-t)
 a0=rank(xor(v for j,v in enumerate(As)if u>>j&1)for u in k0)
 assert e1-3*t>=e-t+max((ea-t+1)//2,a0)
 # If all three pure colors are affine, stronger constant price is also valid.
 pure=all(not xor(ten(P,x,m)for (P,c),x in zip(BX,[(d0>>(m*i))&((1<<m)-1)for i in range(21)])if c==cc)for d0 in Ds for cc in range(3))
 if pure:
  AC=[sum(xor((d0>>(m*BX.index((P,c))))&((1<<m)-1)for P in (1,2,3))<<(m*c)for c in range(3))for d0 in Ds]
  ac0=rank(xor(v for j,v in enumerate(AC)if u>>j&1)for u in k0)
  assert e1-3*t>=max((3*(e-t)+1)//2,e-t+ac0)
 else:ac0=-1
 # kernel of normal+h; actual image rank of conductor
 assert jr+b+e1-3*t<=o
 # common kernel T_i modulo h(ker n*h)
 Tor=basis(xor(H[t]for t in range(o)if u>>t&1)for u in fk(NH));assert len(Tor)==jr-nr
 B=[];vals=[]
 for x,y in zip(NH,H):
  if rank(B+[x])>len(B):B.append(x);vals.append(y)
 BB=[red(xor(y for j,y in enumerate(vals)if coord(B,1<<i)>>j&1),Tor)for i in range(3*N)]
 K0=fk([sum(BB[i+j*N]<<(N*j)for j in range(3))for i in range(N)]);assert all(not red(x,basis(K0))for x in Hstar)
 HP=[basis(H[t]for t,row in enumerate(O)if P in [p for p,x in row])for P in range(1,8)];KK=K0
 for W in HP:KK=inter(KK,W,N)
 assert all(not red(x,basis(KK))for x in Hstar)
 # true path rank of the defect second moments and its lower bound
 Pio=[Pi[i]for i in I];eact=len(fk(Pio))-b;assert eact>=0
 assert rank(Pmom)>=e1-eact
 print(tag,'m,r,o,b,N',m,len(T),o,b,N,'normal+H',jr,'e,e1,t,ea,a',e,e1,t,ea,a,'K/inter',len(K0),len(KK),'price',jr+b+e1-3*t,'moment rank',rank(Pmom),'eact',eact,'constant rank0',a0,'pure constant0',ac0)
 return dict(e=e,e1=e1,t=t,ea=ea,a=a,jr=jr,b=b,N=N)
if __name__=='__main__':
 scalar_table()
 m0,T0=load('k4-actual.json')
 for tag,n in [('aug1.json',1),('aug3.json',3)]:
  m,T=load(tag);assert m==m0 and T[:len(T0)]==T0 and len(T)==len(T0)+n;assert all(a in [aform(P,c)for P in range(1,8)for c in range(1,4)]and cc==0 for a,b,cc in T[len(T0):])
  O,Pi,Y,I,D,L,*_=data(T,m);Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];assert rank([xor(Ccols[j]for j in range(len(O))if l>>j&1)for l in L])==len(L)
 print('augmentation controls: same Omega, independent classes on Lambda, appended rank-one A and zero C',2)
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','left1-positive.json','left2-positive.json','eta-scalar13.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','aug1.json','aug3.json'):
  m,T=load(tag);calc(T,m,tag)
