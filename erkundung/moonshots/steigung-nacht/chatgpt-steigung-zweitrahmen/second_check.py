from check import A,cross,mask,brent,moving,normal_labels,Bker
from pathlib import Path
import json,itertools
# F64, x^6+x+1, 6-bit packed vectors.
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
  if x&64:x^=67
 return z
def poww(x,n):
 z=1
 for _ in range(n):z=mul(z,x)
 return z
assert len({poww(2,i)for i in range(63)})==63
MU=[[mul(x,y)for y in range(64)]for x in range(64)]
IV=[0]+[poww(x,62)for x in range(1,64)]
def xor(seq):
 a=0
 for x in seq:a^=x
 return a
def dot(x,y):return xor(MU[a][b]for a,b in zip(x,y))
def cross3(a,b):return [MU[a[1]][b[2]]^MU[a[2]][b[1]],MU[a[0]][b[2]]^MU[a[2]][b[0]],MU[a[0]][b[1]]^MU[a[1]][b[0]]]
MASK=sum(1<<(6*i)for i in range(4096))
def sc(x,a):
 if not a:return 0
 if a==1:return x
 z=0
 for i in range(6):
  z^=((x>>i)&MASK)*MU[a][1<<i] # no carries: disjoint 6-bit blocks
 return z
def en(x):return sum(a<<(6*i)for i,a in enumerate(x))
def val(x,i):return (x>>(6*i))&63
def proj(x,I):return en(val(x,i)for i in I)
def bits(b,n):return en((b>>i)&1 for i in range(n))
def pm(x,y):
 z=0
 while x and y:
  i=(x&-x).bit_length()-1;i//=6
  a=val(x,i);z^=MU[a][val(y,i)]<<(6*i);x^=a<<(6*i)
 return z
def base(L):
 P={}
 for a in L:
  while a:
   i=(a.bit_length()-1)//6;b=val(a,i)
   if i in P:a^=sc(P[i],b)
   else:P[i]=sc(a,IV[b]);break
 return P
def rank(L):return len(base(L))
def red(x,P):
 for j in sorted(P,reverse=True):
  if val(x,j):x^=sc(P[j],val(x,j))
 return x
def ker(L):
 P={};K=[]
 for j,a in enumerate(L):
  h=1<<(6*j)
  while a:
   i=(a.bit_length()-1)//6;b=val(a,i)
   if i in P:
    x,y=P[i];a^=sc(x,b);h^=sc(y,b)
   else:P[i]=sc(a,IV[b]),sc(h,IV[b]);break
  if not a:K.append(h)
 return K
def lin(L,h):
 return xor(sc(x,val(h,i))for i,x in enumerate(L))
def coeff(L,x):
 K=ker(L+[x]);k=next(k for k in K if val(k,len(L)))
 a=val(k,len(L));return sc(k^(a<<(6*len(L))),IV[a])
def decode(T,z,n,part):return lin([bits(term[part],n)for term in T],z)
def crnk(T,z,m,part):return rank([proj(z,range(m)),proj(z,range(m,2*m))])

rho=poww(2,9);assert poww(rho,7)==1 and rho!=1
v=[1,rho,poww(rho,2)];v2=[MU[x][x]for x in v];v4=[MU[x][x]for x in v2]
w=cross3(v,v2);det=dot(v4,w);assert det
w2=[MU[x][IV[det]]for x in w]
omega=next(x for x in range(2,64)if MU[x][x]^x^1==0)
def profile(T,m):
 r=len(T);assert brent(T,m)
 As=[sum((a>>(2*i+j)&1)<<(i+3*j)for i in range(3)for j in range(2))for a,b,c in T]
 Om=[i for i,a in enumerate(As)if cross(a&7,a>>3)]
 p=[[(a>>i)&1 for i in range(3)]for a in As];q=[[(a>>(i+3))&1 for i in range(3)]for a in As]
 a=en(dot(v,x)for x in p);b=en(dot(v,x)for x in q)
 a2=pm(a,a);b2=pm(b,b);ab=pm(a,b);a4=pm(a2,a2);b4=pm(b2,b2)
 d=pm(a2,b)^pm(a,b2);assert all(bool(val(d,i))==(i in Om)for i in range(r))
 # output row slice C*(s⊗F^m)
 def Cslice(s):return [en(xor(MU[s[i]][(c>>(i*m+j))&1] for i in range(3))for aa,b,c in T)for j in range(m)]
 Pv=Cslice([v[1],v[0],0])+Cslice([v[2],0,v[0]])
 # v0=1
 assert rank(Pv)==2*m;P=base(Pv);Qv=Cslice(w);Q=base(Qv);assert rank(Qv)==m
 cols=[sum(red(val(x,i)<<(6*i),P)<<(6*r*j)for j,x in enumerate([a2,ab,b2]))for i in range(r)]
 F=ker(cols);s=len(F)
 assert s>=2*(5*m-r)
 BB=[bits(x,len(Om))for x in Bker([T[i][1]for i in Om])];uB=len(BB)
 UU=[pm(d,f)for f in F]
 assert rank(UU)==s<=uB
 sq1=[pm(a2,f)for f in F];sq2=[pm(b2,f)for f in F];mix=[pm(ab,f)for f in F]
 assert all(red(z,Q)==0 for z in sq1+sq2)
 assert rank(sq1+sq2)==2*s
 for f,uf,x,y,z in zip(F,UU,sq1,sq2,mix):
  assert decode(T,uf,2*m,1)==0
  xa=coeff(Qv,x);yb=coeff(Qv,y)
  dd=pm(d,uf);dec=decode(T,dd,2*m,1)
  assert dec==sc(yb,det)^(sc(xa,det)<<(6*m))
  assert rank([xa,yb])==2
  da=decode(T,pm(a,uf),2*m,1);db=decode(T,pm(b,uf),2*m,1)
  assert not (da>>(6*m)) and not (db&((1<<(6*m))-1)) and da==(db>>(6*m))
 # class bridge on all U_B vectors
 Rp=[bits(bb>>m,m)for aa,bb,cc in T];Rq=[bits(bb&((1<<m)-1),m)for aa,bb,cc in T]
 def ten(p,x,n):return sum(sc(x,z)<<(6*n*i)for i,z in enumerate(p))
 V0=base([ten(z,t,m)for P,Q,x,y in zip(p,q,Rp,Rq)for z,t in [(P,x),(Q,y),([a^b for a,b in zip(P,Q)],x^y)]])
 classes=[red(ten(p[i],Rq[i],m),V0)for i in Om]
 sig1=len(Om)-rank(classes)
 def cl(u):return lin(classes,u)
 aO=proj(a,Om);bO=proj(b,Om);dO=proj(d,Om);a2O=proj(a2,Om);b2O=proj(b2,Om)
 invd=en(IV[val(dO,j)]for j in range(len(Om)))
 g=en(val(a2O,j)^MU[val(aO,j)][val(bO,j)]^val(b2O,j)for j in range(len(Om)))
 def inner(S,f):return lin([S[i]for i in Om],f)
 for u in BB:
  for x,x2,Rc in [(aO,a2O,Rp),(bO,b2O,Rq)]:
   assert cl(pm(pm(x2,invd),u))==red(ten(w2,inner(Rc,pm(dO,u)),m),V0)
   assert cl(pm(pm(x,invd),u))==red(ten(w2,inner(Rc,pm(g,u)),m),V0)
 zz=[pm(pm(x,invd),u)for x in (aO,bO,a2O,b2O)for u in BB]
 print('actual m,r,Omega,s,uB,sigma1,class-four-rank',m,r,len(Om),s,uB,sig1,rank(zz))
 # intersection of U_B with full Brent relation kernel: three color path maps
 PC=[]
 for i in Om:
  PP,QQ=p[i],q[i]
  Rp0=Rp[i];Rq0=Rq[i]
  PC.append(ten(PP,Rp0,m)^(ten(QQ,Rq0,m)<<(18*m))^(ten([x^y for x,y in zip(PP,QQ)],Rp0^Rq0,m)<<(36*m)))
 bs=uB-rank(lin(PC,u)for u in BB)
 assert bs>=3*max(0,2*(5*m-r))-2*uB
 print('dual kernel full-relation dimension',bs)

 # common first-frame H in Omega: G rows via B^* Q and pi; restrict to kernel w in Omega.
 ell=[en(P[i]^MU[omega][Q[i]]for P,Q in zip(p,q))for i in range(3)]
 ellb=[pm(x,x)for x in ell]
 J=[en(MU[omega][(bb>>j)&1]^((bb>>(m+j))&1)for aa,bb,cc in T)for j in range(m)]
 Pi=[en(MU[omega^1][(bb>>j)&1]^((bb>>(m+j))&1)for aa,bb,cc in T)for j in range(m)]
 Jp=base(J);hc=ker([sum(red(val(x,i)<<(6*i),Jp)<<(6*r*j)for j,x in enumerate(ell))for i in range(r)])
 # common subset of H: pair errors w on Omega vanish
 ws=[]
 for h in hc:
  ws.append(sum(proj(lin(Pi,coeff(J,pm(x,h)))^pm(y,h),Om)<<(6*len(Om)*j)for j,(x,y)in enumerate(zip(ell,ellb))))
 Hc=[lin(hc,c)for c in ker(ws)]
 nrows=[proj(en((cross(a&7,a>>3)>>j)&1 for a in As),Om)for j in range(3)]
 NH=[pm(n,proj(h,Om))for h in Hc for n in nrows]
 assert rank(NH)==3*len(Hc)
 def pair(x,y):return xor(val(pm(x,y),j)for j in range(len(Om)))
 Pairs=[en(pair(x,u)for x in NH)for u in BB]
 sr=rank(Pairs)
 assert 2*sr<=3*(uB-s) # generic rank inequality, test instance
 assert 2*len(Om)+uB>=6*len(Hc)+3*s
 print('common H n,nc,cross-rank,defect bound',len(hc),len(Hc),sr,3*(uB-s))
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(Path(__file__).with_name('s0.json')))]
profile(T,16)
TT,m=moving();profile(TT,m)
# corrupt one output bit (not a valid procedure)
aa,bb,cc=TT[0];assert not brent([(aa,bb,cc^1)]+TT[1:],m)
print('corrupt Brent rejected')
# Nonminimal duplicate-pair control with positive dual slack
i=next(i for i,(a,b,c) in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3))))
profile(T+[T[i],T[i]],16)
# Seven-term zero-sum binary gadget retaining all common transporters.
from model import null,basis
from check import Bcoords,Blin
def gadget(T,m):
 rows=[]
 for a,b,c in T:
  A=[(a>>i)&1 for i in range(6)]
  p=[A[2*j] for j in range(3)];q=[A[2*j+1]for j in range(3)]
  br0=b&((1<<m)-1);br1=b>>m
  G=[br1<<(m*j) if k==0 else br0<<(m*j) for j in range(3) for k in range(2)]
  if any(cross3(p,q)):
   j=next(j for j in range(6)if A[j])
   rows.extend(G[k]^(G[j] if A[k] else 0)for k in range(6))
  else:
   v=p if any(p)else q
   j=next(j for j in range(3)if v[j])
   rows.extend(G[2*k+i]^(G[2*j+i]if v[k]else 0)for k in range(3)for i in range(2))
 H=null(rows,3*m)
 assert len(H)==5
 R=[(g>>(m*j))&((1<<m)-1)for g in H for j in range(3)]
 # dual vectors to first transporter's rows
 cols=[sum(((a>>j)&1)<<i for i,a in enumerate(R))for j in range(m)]
 Y=[Bcoords(cols,1<<i)for i in range(3)]
 assert all(y is not None for y in Y)
 # use F8 linear multiplication by primitive root x (mod x^3+x+1)
 add=[]
 for p0 in range(1,8):
  q0=p0<<1
  if q0&8:q0^=11
  a=sum(((p0>>j)&1)<<(2*j)|((q0>>j)&1)<<(2*j+1)for j in range(3))
  b=Blin(Y,q0)|(Blin(Y,p0)<<m)
  add.append((a,b,T[0][2]))
 assert brent(T+add,m)
 return T+add
profile(gadget(T,16),16)
