"""Brent directly over F2; independent rank evaluations over GF(2^16).
Only positive examples, no searches in minimal factor lists."""
import os,sys,json
from itertools import product
from pathlib import Path
import numpy as np
from check import load,ten,literal_tensor,rank as brank,lin,kernel,trans
from universal import cols
from moving_universal import moving
from moving_subspace import sub_model
from quadratic_univ import model as quad, pmul, qeval
from moving_subspace import Random
sys.path.insert(0,str(Path(__file__).resolve().parent/'fable'))
from lib import mul,inv,rref,rank,nullspace,matmul,span,left_kernel,solve_rows,intersect,colon,dim
from raeume import Frame, restrict_zero, analyse

def arrays(T,m):
 return tuple(np.array([[(t[z]>>i)&1 for i in range(w*m0)]for t in T],dtype=np.int64).reshape(len(T),w,m0)for z,w,m0 in [(0,3,2),(1,2,m),(2,3,m)])

def btest(T,m):
 if not all(a and b and c for a,b,c in T): return False
 target=0
 for i,j,k in product(range(3),range(2),range(m)):target^=1<<((2*i+j)*2*m*3*m+(j*m+k)*3*m+i*m+k)
 return literal_tensor(T,2*m,3*m)==target

def pcheck(T,n,R=None,Q=None,X=None,allowed=None):
 # Directly check polynomial conditions of every individual product,
 # independently of the column kernel used in the generator.
 if R is not None:
  D=kernel(trans(R,3*n));d=len(D)
 else:D=[1<<i for i in range(3*n)];d=3*n
 if X is None:X=[1<<j for j in range(2*d)]
 m=len(X)
 E=[[lin(D,(x>>(j*d))&((1<<d)-1))for x in X]for j in range(2)]
 for a,b,c in T:
  u,v=cols(a);AA=[(u>>i&1)|((v>>i&1)<<1) for i in range(3)]
  W=[lin(E[0],b>>m),lin(E[1],b>>m)^lin(E[0],b&((1<<m)-1)),lin(E[1],b&((1<<m)-1))]
  pol=[[sum((W[j]>>(i*n+h)&1)<<j for j in range(3)) for h in range(n)]for i in range(3)]
  for i,j in [(0,1),(0,2),(1,2)]:
   for h in range(n):assert pmul(AA[i],pol[j][h])==pmul(AA[j],pol[i][h])
  if R is not None:
   for r in R:
    for w in W:assert (w&r).bit_count()%2==0
  if allowed is not None and a not in allowed:
   for row in pol:
    v0=0
    for i in range(3):v0^=pmul(pmul(AA[i],AA[i]),row[i])
    assert not v0
  if Q is not None:
   q=qeval(u,v,Q)
   val=[0]*n
   for h in range(n):
    for j in range(6):
     if Q[j]>>h&1:val[h]^=q[j]
   for i in range(3):
    z=0
    for h in range(n):z^=pmul(val[h],pol[i][h])
    assert z==0
 # Verify E maps have full prescribed rank at two different s in field.
 for s in (2,17):
  Em=mul(np.array([[w>>j&1 for j in range(3*n)]for w in E[1]]),s)^np.array([[w>>j&1 for j in range(3*n)]for w in E[0]])
  assert rank(Em)==d
 print('polynomial product conditions:',m,len(T),'map rank',d)

def calc(T,m,name,seed=1,expect_frob=None):
 assert btest(T,m)
 S=arrays(T,m);f=Frame(S,np.random.default_rng(seed),frob=False)
 assert f.check_brent()
 a,b=f.a,f.b;r=len(T)
 prodv=lambda X,p:mul(X,p[None,:])
 dspan=lambda *X:rank(np.concatenate(X,axis=0))
 J=rref(f.Qm)[0];H=colon(J,J,a[1:]);n=dim(H)
 assert dspan(J,*[prodv(J,mul(v,v))for v in a[1:]])==3*m
 HP1=np.concatenate([prodv(H,v)for v in a])
 R=left_kernel(HP1);rho=dim(R)
 HR=np.concatenate([R[:,i*n:(i+1)*n]for i in range(3)],axis=0)
 assert rank(HR)==3*rho
 mon2=[mul(a[i],a[j])for i,j in [(0,0),(1,1),(2,2),(1,2),(0,2),(0,1)]]
 K2=left_kernel(np.concatenate([prodv(H,v)for v in mon2]));K=dim(K2)
 co=np.concatenate([HR]+[K2[:,i*n:(i+1)*n]for i in (3,4,5)],axis=0)
 assert rank(co)==3*K-6*rho
 assert 3*K<=n+6*rho
 # Row span of the rank-metric output of the quadrics.
 z=[matmul(K2[:,i*n:(i+1)*n],H)for i in (3,4,5)]
 out=[prodv(z[k],a[j])^prodv(z[j],a[k]) for j,k in ((1,2),(0,2),(0,1))]
 assert dspan(*out)==3*K-rho
 # Cubic no xyz part and full cubic on HR
 mons3=[mul(mul(a[i],a[i]),a[j])for i in range(3)for j in range(3)]
 assert 9*n-rank(np.concatenate([prodv(H,v)for v in mons3]))==3*rho
 RH=matmul(rref(HR)[0],H)
 if rho:
  assert dspan(*[prodv(RH,v)for v in a])==8*rho
  assert dspan(*[prodv(RH,v)for v in mon2])==15*rho
  assert dspan(*[prodv(RH,v)for v in mons3+[mul(mul(a[0],a[1]),a[2])]])==24*rho
 # Unnormalized Omega kernel is binary.
 Kp=nullspace(f.Gam);U=restrict_zero(Kp,f.Y);u=dim(U)
 U0=prodv(U,f.lam);ell=[mul(f.lam,x)for x in a];ellb=[mul(f.lam,x)for x in b]
 L=dspan(*[prodv(U0,x)for x in ell]);Lb=dspan(*[prodv(U0,x)for x in ellb])
 assert L==Lb
 M=dspan(*[prodv(U0,x)for x in ell+ellb])
 # Original outer-basis Frobenius image and its full rank after output decoding.
 ao=[mul(np.bitwise_xor.reduce([mul(f.A[:,i,j],f.g[j])for j in range(2)],axis=0),inv(f.lam))for i in range(3)]
 Rt=left_kernel(np.concatenate([prodv(H,v)for v in ao]))
 FR=np.bitwise_xor.reduce([prodv(matmul(Rt[:,i*n:(i+1)*n],H),mul(ao[i],ao[i]))for i in range(3)],axis=0)
 assert rank(FR)==rho
 if rho:
  F1=span(*[prodv(FR,v)for v in a]);F2=span(*[prodv(FR,v)for v in mon2])
  pro=dim(colon(F1,F1,a[1:])); KF=6*rho-dim(F2)
  assert 2*KF>=3*(pro-rho)
  if expect_frob is not None:assert (KF,pro)==expect_frob
  print('Frobenius dimensions rho,F1,F2,prol:',rho,dim(F1),dim(F2),pro)
 frow=prodv(FR,f.lam);G0=mul(f.Gam,inv(f.lam)[None,:])
 BF=span(*[prodv(frow,x)for x in ell])
 assert rank(matmul(G0,BF.T))==3*rho if rho else True
 assert 7*(L+M-3*rho)>=11*u
 # Rank-cover lemma for every binary color and all seven normals.
 for c in (1,2,3):
  labels=np.bitwise_xor.reduce([f.A[:,:,j] for j in range(2)if c>>j&1],axis=0)
  bc_rows=np.concatenate([prodv(U0,labels[:,i])for i in range(3)])
  bc=rank(bc_rows);ic=u+bc-dspan(U0,bc_rows)
  ds=[]
  for N in range(1,8):
   mask=np.bitwise_xor.reduce([labels[:,i]for i in range(3)if N>>i&1],axis=0)
   z=dim(restrict_zero(U0,mask.astype(bool)))
   assert z>=2*u-bc-ic
   ds.append(z)
  assert sum(ds)<=3*u
  assert 7*(bc+ic)>=11*u and bc<=L and ic<=M-3*rho
 # Actual joint rank and QP rows.
 sta=np.concatenate([prodv(U,v)for v in a]);stb=np.concatenate([prodv(U,v)for v in b])
 Za=left_kernel(sta);Zb=left_kernel(stb);t=dim(left_kernel(np.concatenate([sta,stb],axis=1)))
 etaA=matmul(Za,stb);etaB=matmul(Zb,sta)
 eta=rank(etaA)+rank(etaB)-dspan(etaA,etaB)
 assert eta<=3*u-L-t and eta<=2*L-M
 # D via pair of Kp projections.
 D=dim(Kp) if not f.Y.any() else rank(left_kernel(np.concatenate([prodv(Kp,b[0])[:,f.Y],Kp[:,f.Y]]))[:,:dim(Kp)])
 assert K<=13*(D-u)+6*eta+12*t
 assert K<=13*(D-u)+6*u+2*t+3*eta
 print(name,'m,r,n,rho,K,u,L,M,t,eta,D:',m,r,n,rho,K,u,L,M,t,eta,D)
 return n,rho,K

def main():
 for fname in ['s0','s2']:
  calc(load(fname),16,fname)
 R=[1|(2<<3)|(4<<6)]
 D,T=moving(3,R)
 pcheck(T,3,R)
 for s in (1,7):assert calc(T,D[0],'linear universal seed '+str(s),s)==(3,1,3)
 # Second independent family, genuinely quadratic.
 Q=[0,0,4,1,2,4]
 D2,T2=quad(3,Q,1)
 pcheck(T2,3,Q=Q)
 for s in (1,7):assert calc(T2,D2[0],'quadratic universal seed '+str(s),s)==(3,0,1)
 # Stored smaller-width exact witness; no claim of optimality.
 J=json.load(open('subspace_hits.json'))
 for key,(_,X,TT) in J.items():
  m=int(key);pcheck(TT,3,R,X=X)
  assert calc(TT,m,'restricted pencil')==(3,1,3)
 # Two independent relation triples in one frame (not just one relation).
 R2=[105978,39894]
 D3,T3=moving(6,R2)
 pcheck(T3,6,R2)
 assert calc(T3,D3[0],'two relations')==(6,2,6)
 # Targeted counterexamples to degree-two Frobenius freeness and even
 # to full Frobenius prolongation rigidity.
 from frobquad import model as fquad
 DQ,TQ=fquad(8,1,True)
 allowed={aa for aa in range(1,64)if not qeval(*cols(aa),[0]*6)[3]}
 pcheck(TQ,3,R,allowed=allowed)
 assert calc(TQ,DQ[0],'Frobenius quadratic counterprobe',expect_frob=(1,1))==(3,1,3)
 from support_reduce import run as sr
 S,l,XX,TS=json.load(open('support_reduce_hit.json'))
 history,Tnew,Xnew=sr(set(S),l)
 assert Tnew==[tuple(x)for x in TS] and Xnew==XX
 assert len(XX)==13
 pcheck(TS,3,R,X=XX,allowed=set(S))
 for sd in (1,7):
  assert calc(TS,13,'Frobenius prolongation counterprobe',sd,expect_frob=(2,2))==(3,1,3)
 print('Frobenius support reduction:',history)
 # Counterprobe 1: rotate one output coefficient in a valid tensor.
 bad=list(T);a,b,c=bad[0];bad[0]=(a,b,c^1)
 assert not btest(bad,D[0])
 print('counterprobe corrupted Brent tensor: rejected')
 # Counterprobe 2: two rank-3 relations with shared coefficient vector.
 Rbad=[4161,16642]
 assert brank(Rbad)==2 and all(brank([(v>>(5*i))&31 for i in range(3)])==3 for v in Rbad+[Rbad[0]^Rbad[1]])
 d_bad,T_bad=moving(5,Rbad)
 assert d_bad[-1]>0 and T_bad is None
 print('counterprobe overlapping relation triples:',d_bad)
if __name__=='__main__': main()
