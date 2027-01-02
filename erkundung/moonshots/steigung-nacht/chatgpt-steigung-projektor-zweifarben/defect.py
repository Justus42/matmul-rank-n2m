"""Recompute the original flattening, pair annihilator and reduced pencil.
No external packages. Conventions of q_models.py and q_pair.py."""
from check import *
from q_models import complete
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def trans(A,n):
 return [sum(((a>>j)&1)<<i for i,a in enumerate(A)) for j in range(n)]
def F4ker(A):
 return gfker(A)
def polyker(A,B,j):
 # domain coefficient vectors on K_N basis; image in binary quotient.
 # packed image rows with block stride 3*(r-rank T)
 stride=max(1,max((a.bit_length()for a in A+B),default=1))
 return Bker([(a<<(d*stride))^(b<<((d+1)*stride)) for d in range(j+1) for a,b in zip(A,B)])
def run(T,m,tag):
 assert brent(T,m);r=len(T);v=r-3*m
 frames=[];O=[];Y=[];U=[];Yrows=[];entries=[]
 for j,(a,b,c) in enumerate(T):
  p=sum(((a>>(2*i))&1)<<i for i in range(3));q=sum(((a>>(2*i+1))&1)<<i for i in range(3));n=cross(p,q)
  frames.append((p,q,n))
  if n:
   O.append(j);entries.append((len(U),len(U)+1));U.extend([ten(p,b,2*m),ten(q,b,2*m)])
  else:
   Y.append(j);Yrows.append(len(U));U.append(ten(p or q,b,2*m))
 assert rank(U)==6*m
 E=Bker(U);eps=len(E);assert eps==r+len(O)-6*m
 N=[ten(frames[j][2],T[j][1],2*m)for j in O]
 KN=Bker(N);tau=len(KN);assert 2*tau<=eps
 Rn=[len(I)-rank(T[j][1] for j in I) for n in range(1,8) for I in [[j for j in O if frames[j][2]==n]]]
 local=2*sum(Rn); asserts=eps-local
 assert tau>=sum(Rn)
 C=trans([c for a,b,c in T],3*m);UC=null(C,r);UC0=[proj(bits(u,r),O)for u in UC]
 # recompute U_C support Omega
 ucb=Bker([T[j][2]for j in O]);u=len(ucb)
 TY=Bker([sum(((z>>j)&1)<<i for i,z in enumerate(UC)) for j in Y])
 tY=len(TY);D=v-tY;assert eps==D+u
 ey=D-u;assert ey>=0
 rowsY=[];rowsP=[];rowsQ=[]
 for j in range(r):
  p,q,n=frames[j]
  l=sum(((z>>j)&1)<<i for i,z in enumerate(UC));b=len(UC)
  if n:rowsP.append(ten(p,l,b));rowsQ.append(ten(q,l,b))
  else:rowsY.append(ten(p or q,l,b))
 BY=basis(rowsY);A=[red(x,BY)for x in rowsP];B=[red(x,BY)for x in rowsQ]
 stride=max(1,max((a.bit_length()for a in A+B),default=1))
 Zs=[];Ss=[];hs=[]
 def S_i(z,i):
  Q=0
  for k,j in enumerate(O):
   p,q,n=frames[j];a,b=entries[k];t=val(z,k)
   if q>>i&1:Q^=t<<(2*a)
   if p>>i&1:Q^=t<<(2*b)
  return Q
 for w in [2,3]:
  ZZ=gfker([bits(a,stride)^sc(bits(b,stride),w) for a,b in zip(A,B)])
  assert all(not gf_red(z,gfbase([bits(a,len(O)) for a in KN])) for z in ZZ)
  S=list(gfbase(S_i(z,i)for z in ZZ for i in range(3)).values())
  assert all(not gf_red(z,gfbase([bits(a,len(U))for a in E]))for z in S)
  q0=len(ZZ);h=len(S)-2*q0
  assert 0<=h<=D-2*q0
  # all S pair to zero with conjugate-direction U_C subspace; alpha=(1,w).
  for z in S:
   for uc in ucb:
    out=0
    for k,(a,b) in enumerate(entries):
     if uc>>k&1:out^=mc(val(z,a),w)^val(z,b)
    # S_i=(q_i z,p_i z); pair with (w u,u)
    assert out==0
  Zs.append(ZZ);Ss.append(S);hs.append(h)
 q0=len(Zs[0]);assert q0==len(Zs[1]);sl=D-2*q0;assert sl>=0
 js=gf_rank(Zs[0]+Zs[1]);si=2*q0-js
 assert 2*si<=ey and 2*tau>=4*q0-ey
 sr=gf_rank(Ss[0]+Ss[1]);assert eps-sr<=2*sl
 assert eps-local<=28*sl
 yloss=rank(sum(((e>>j)&1)<<i for i,j in enumerate(Yrows))for e in E)
 assert yloss<=2*sl
 # independent Pfad rank and the three binary null deficits
 dc=[[],[],[]];P=[]
 for j,(a,b,c) in enumerate(T):
  p,q,n=frames[j];x=b>>m;y=b&((1<<m)-1)
  # q_models convention actually first endpoint in upper m bits
  pp=[ten(p,x,m),ten(q,y,m),ten(p^q,x^y,m)]
  for i in range(3):dc[i].append(pp[i])
  P.append(XOR(z<<(3*m*i)for i,z in enumerate(pp)))
 assert rank(P)==v
 VY=basis(P[j]for j in Y);assert len(VY)==v-u
 sc3=[v-rank(dc[i])-sum(int((frames[j][0],frames[j][1],frames[j][0]^frames[j][1])[i]==0)for j in Y)for i in range(3)]
 sig3=sum(sc3);assert min(sc3)>=0
 # compute generic kernel dimension from polynomial Hilbert slope on KN
 AK=[Blin(A,z)for z in KN];BK=[Blin(B,z)for z in KN]
 ds=[len(polyker(AK,BK,j)) for j in range(max(4,tau+2))];qg=ds[-1]-ds[-2]
 assert qg<=q0 and 2*qg<=4*ey+sig3+2*sl
 # binary reduced kernels on KN, quotient path rank per color
 PO=[red(P[j],VY)for j in O];PK=[Blin(PO,z)for z in KN]
 for c,AA in enumerate([AK,BK,[a^b for a,b in zip(AK,BK)]]):
  assert rank(Blin(PK,z)for z in Bker(AA))<=sc3[c]
 if sl==0:
  assert js==tau==eps//2 and si*2==ey and sr==eps and local==eps and yloss==0
  assert ds[2]-ds[1]==qg
 print(tag,'m,r',m,r,'eps',eps,'D,u',D,u,'q4,qgen',q0,qg,'tau,loc',tau,local,'sigma3',sig3,'pair',js,sr,'Yloss',yloss,'slack',sl,'degree dims',ds[:6])
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
 run(T,16,'actual79')
 for f in ['q_seed13.json','q_generic_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json']:
  T,m=complete(f);run(T,m,f)
