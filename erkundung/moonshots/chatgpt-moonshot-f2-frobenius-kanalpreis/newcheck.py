from pathlib import Path
import sys
import numpy as np
from itertools import product
from check import ten,literal_tensor,rank as brank,lin,kernel,trans
from multicouple import run as coupled_run, D, n, R, d, fpol, cols, normal
from moving_universal import moving
from quadratic_univ import model as quad, pmul
from verify import arrays,btest,pcheck
sys.path.insert(0,str(Path(__file__).resolve().parent/'fable'))
from lib import mul,inv,rank,rref,span,dim,matmul,left_kernel,nullspace,colon,intersect,solve_rows
from raeume import Frame,restrict_zero

def cross(x,y):return np.array([mul(x[j],y[k])^mul(x[k],y[j])for j,k in ((1,2),(0,2),(0,1))],dtype=np.int64)
def dot(x,y):return np.bitwise_xor.reduce(mul(x,y))
def ginv(A): # use row-eval solving, return inverse
 return solve_rows(A,np.eye(A.shape[0],dtype=np.int64))
def moore_frame(S,seed):
 rng=np.random.default_rng(seed);f=Frame(S,rng,frob=False)
 A=f.A
 while True:
  al=rng.integers(1,65536,size=3)
  a2=mul(al,al);a4=mul(a2,a2)
  N0=np.array([[(p>>i)&1 for i in range(3)]for p in range(1,8)])
  if not np.all(matmul(N0,al[:,None])):continue
  v=cross(al,a2);delta=dot(v,a4)
  assert delta
  M=np.array([mul(a4,inv(delta)),al,a2])
  P=ginv(M).T
  assert np.array_equal(P[0],v)
  L=np.bitwise_xor.reduce(mul(A,f.g[None,None,:]),axis=2)
  Lb=np.bitwise_xor.reduce(mul(A,f.g2[None,None,:]),axis=2)
  raw=matmul(L,P.T);rb=matmul(Lb,P.T)
  if not np.all(raw[:,0]):continue
  f.lam=raw[:,0];lam=f.lam
  f.a=[mul(raw[:,i],inv(lam))for i in range(3)]
  f.b=[mul(rb[:,i],inv(lam))for i in range(3)]
  f.Gam=mul(f.C.reshape(len(A),-1).T,lam[None,:]);f.Mo=P
  # The unnormalized ratio in the two delta multipliers equals al dot binary normal.
  N=np.array([[(normal(*cols(sum(int(z)<<i for i,z in enumerate(a.reshape(-1)))))>>j)&1 for j in range(3)]for a in A])
  r=matmul(N,al[:,None]).ravel()
  c1=f.b[1]^mul(f.a[1],f.b[0]);c2=f.b[2]^mul(f.a[2],f.b[0])
  assert np.all(c2[f.Om])
  assert np.array_equal(mul(c2[f.Om],r[f.Om]),c1[f.Om])
  assert f.check_brent()
  return f,r,N
def prodv(X,p):return mul(X,p[None,:])
def dspan(*X):return rank(np.concatenate(X,axis=0))
def tnormal(Psi,N):
 if len(Psi)==0:return 0,np.zeros((0,len(N)),dtype=np.int64)
 per=nullspace(Psi)
 test=np.concatenate([mul(per,N[:,i][None,:])for i in range(3)])
 W=nullspace(test)
 return len(W),W

def calc(T,m,name,seed=1,expected=None):
 assert btest(T,m)
 f,rN,N=moore_frame(arrays(T,m),seed);a,b=f.a,f.b;r=len(T)
 Kp=nullspace(f.Gam);U=restrict_zero(Kp,f.Y);u=dim(U)
 U0=prodv(U,f.lam);ell=[mul(f.lam,x)for x in a];ellb=[mul(f.lam,x)for x in b]
 L=dspan(*[prodv(U0,x)for x in ell]);Lb=dspan(*[prodv(U0,x)for x in ellb])
 assert L==Lb
 M=dspan(*[prodv(U0,x)for x in ell+ellb])
 sta=np.concatenate([prodv(U,v)for v in a]);stb=np.concatenate([prodv(U,v)for v in b])
 Za=left_kernel(sta);Zb=left_kernel(stb);t=dim(left_kernel(np.concatenate([sta,stb],axis=1)))
 etaA=matmul(Za,stb);etaB=matmul(Zb,sta)
 eta=rank(etaA)+rank(etaB)-dspan(etaA,etaB)
 H=colon(rref(f.Qm)[0],rref(f.Qm)[0],a[1:]);hn=dim(H)
 rho=3*hn-dspan(*[prodv(H,x)for x in a])
 K=6*hn-dspan(*[prodv(H,mul(a[i],a[j]))for i in range(3)for j in range(i,3)])
 Dpair=left_kernel(np.concatenate([prodv(Kp,b[0])[:,f.Y],Kp[:,f.Y]]))
 D0=rank(Dpair[:,:dim(Kp)])
 mu=dim(colon(Kp,Kp,[b[0]]))
 delta=prodv(matmul(Dpair[:,:dim(Kp)],Kp),b[0])^matmul(Dpair[:,dim(Kp):],Kp)
 assert not delta[:,f.Y].any()
 P0=rank(delta);assert P0==D0+u-mu
 Hpi=matmul(solve_rows(f.Qm,H),f.Pm)
 Psi=rref((Hpi^prodv(H,b[0]))[:,f.Om])[0]
 B=rank(Psi);tp,W=tnormal(Psi,N[f.Om])
 assert B<=P0 and tp>=4*B-3*P0
 c1=(b[1]^mul(a[1],b[0]))[f.Om];c2=(b[2]^mul(a[2],b[0]))[f.Om]
 # direct source inclusions (row-space of delta)
 DB=rref(delta[:,f.Om])[0]
 assert dspan(DB,prodv(Psi,c1),prodv(Psi,c2))==P0
 assert K<=6*B-3*tp+3*mu+D0-u
 assert 2*K<=11*D0+7*u-3*mu
 # QP2 ground actual scalar rank, quotient by q0 U.
 xx,yy=a[0][f.Om],a[1][f.Om];xp,yp=b[0][f.Om],b[1][f.Om]
 assert np.all(xx) and np.all(yy) if len(xx) else True
 q0=mul(xx,yp)^mul(yy,xp);assert np.all(q0)
 Uo=U[:,f.Om]
 ps=[mul(xx,xx),mul(xx,yy),mul(yy,yy),mul(xx,xp),mul(xx,yp),mul(yy,xp),mul(yy,yp)]
 gr=dspan(*[prodv(Uo,v) for v in ps])
 assert dspan(*[prodv(Uo,v) for v in ps],prodv(Uo,q0))==gr
 assert gr-u<=2*M-2*u
 assert K<=13*(D0-u)+min(6*u,2*M-2*u)+2*t+3*eta
 assert mu>=2*u-M
 # Joint eta common core average cover.
 assert 35*L-7*eta-42*rho>=22*u
 print(name,'m,r,n,rho,K,u,L,M,t,eta,D,mu,B,tPsi:',m,r,hn,rho,K,u,L,M,t,eta,D0,mu,B,tp)
 if expected:assert (hn,rho,K,u,L,M,t,eta)==expected

def coupled_exact():
 groups={1:1,2:2,4:3}
 hist,T,X=coupled_run(groups,1,True)
 m=2*d
 assert X is None and m==32 and len(T)==246 and btest(T,m)
 # Independent verification of each polynomial condition:
 E=[[x if j==k else 0 for k in range(2)for x in D]for j in range(2)]
 g=[0]*3
 for it,(a,b,c) in enumerate(T):
  u,v=cols(a);NN=normal(u,v);AA=[(u>>i&1)|((v>>i&1)<<1) for i in range(3)]
  W=[lin(E[0],b>>m),lin(E[1],b>>m)^lin(E[0],b&((1<<m)-1)),lin(E[1],b&((1<<m)-1))]
  pol=[[sum((W[j]>>(i*n+h)&1)<<j for j in range(3)) for h in range(n)]for i in range(3)]
  for i,j in [(0,1),(0,2),(1,2)]:
   for h in range(n):assert pmul(AA[i],pol[j][h])==pmul(AA[j],pol[i][h])
  for rr in R:
   for z in W:assert (z&rr).bit_count()%2==0
  from support_projection import div
  if NN:
   j0=next(i for i in range(3)if AA[i])
   mm=[]
   for block in (0,1):
    z=0
    for i in range(3):
     z^=pmul(pmul(AA[i],AA[i]),pol[j0][3*block+i])
    ff=div(z,AA[j0]) if z else 0
    mm.append(div(ff,6) if ff else 0) # s(s+1) polynomial bits 110
   marks=tuple(mm)
   assert marks==fpol(a,b,E,m,1)
  else:marks=(0,0)
  if NN:
   cc=groups.get(NN,0)
   assert max(marks)<=1
   assert not cc and marks==(0,0) or cc==1 and not marks[1] or cc==2 and not marks[0] or cc==3 and marks[0]==marks[1]
   if any(marks):g[list(groups).index(NN)]|=1<<it
 assert brank(g)==3
 C=[c for a,b,c in T]
 for gg in g:assert lin(C,gg)==0
 om=[it for it,(a,b,c)in enumerate(T)if normal(*cols(a))]
 assert len(om)-brank([C[i]for i in om])==3
 print('coupled group indicator sizes:',[g0.bit_count()for g0 in g], 'Omega:',len(om))
 return T,m

def main():
 T,m=coupled_exact()
 for sd in (1,7):calc(T,m,'genuine coupled saturation seed '+str(sd),sd,(6,2,6,3,6,12,3,0))
 R1=[1|(2<<3)|(4<<6)]
 D,T=moving(3,R1);calc(T,D[0],'single relation')
 Q=[0,0,4,1,2,4];D,T=quad(3,Q,1);calc(T,D[0],'nonlinear quadratic')
 from check import load
 calc(load('s0'),16,'binary 79')
 # counterprobe corrupt a valid Brent tensor
 T0,m=coupled_exact();a,b,c=T0[0];bad=list(T0);bad[0]=(a,b,c^1)
 assert not btest(bad,m)
 print('counterprobe corrupted Brent rejected')
if __name__=='__main__':main()
