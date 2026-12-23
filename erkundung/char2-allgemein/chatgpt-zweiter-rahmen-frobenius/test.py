import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from fable_profile import F2e, rref, rank, nullspace, mat, colon, contract, load, check_brent, direct_sum
F=F2e(); rng=np.random.default_rng(1965)
xors=lambda *args: np.bitwise_xor.reduce(np.stack(args),axis=0)
def cross(u,v):
 return np.array([F.mul(u[1],v[2])^F.mul(u[2],v[1]),F.mul(u[2],v[0])^F.mul(u[0],v[2]),F.mul(u[0],v[1])^F.mul(u[1],v[0])],dtype=np.int64)
def sq(v): return F.mul(v,v)
def coords(sp, vectors):
 m,r=sp.shape
 _,piv=rref(F,sp)
 if m==0: return np.zeros((len(vectors),0),dtype=np.int64)
 R,_=rref(F,np.concatenate([sp[:,piv],np.eye(m,dtype=np.int64)],axis=1))
 X=mat(F,vectors[:,piv],R[:,m:])
 assert np.array_equal(mat(F,X,sp),vectors)
 return X
def test(name,S):
 A,B,C=S; r,m=A.shape[0],B.shape[2]; k=5*m-r
 assert np.max(A)<=1 and np.max(B)<=1 and np.max(C)<=1 and check_brent(F,*S)
 omega=np.array([rank(F,a)==2 for a in A])
 bOmega=int(sum(omega))-rank(F,B[omega].reshape(sum(omega),2*m))
 Lomega=3*m-rank(F,C[~omega].reshape(sum(~omega),3*m))
 for trial in range(2):
  while True:
   vb=F.rand(rng,(3,3)); v=vb[0]; phi0,phi1=F.rand(rng,(2,2))
   if rank(F,vb)<3 or rank(F,np.vstack([v,sq(v),sq(sq(v))]))<3 or rank(F,np.vstack([phi0,phi1]))<2:continue
   A0=contract(F,phi0,A,2); A1=contract(F,phi1,A,2)
   d=[contract(F,x,A0[:,:,None],1)[:,0] for x in vb]
   d1=contract(F,v,A1[:,:,None],1)[:,0]
   if np.all(d[0]!=0): break
  d0=d[0]; E=F.mul(d1,F.inv(d0)); a=[F.mul(x,F.inv(d0)) for x in d[1:]]
  w=cross(v,sq(v)); assert mat(F,v[None,:],w[:,None])[0,0]==0
  psi=nullspace(F,v[None,:]); P=np.concatenate([contract(F,z,C,1).T for z in psi])
  P=rref(F,P)[0]; Q=contract(F,w,C,1).T
  H=colon(F,P,P,[E]); W=colon(F,H,H,[E]); I=colon(F,W,W,[E])
  E2=sq(E); E4=sq(E2)
  assert len(colon(F,Q,Q,[E4]))==0
  X0=coords(Q,W); X2=coords(Q,F.mul(W,E2[None,:]))
  assert rank(F,np.concatenate([X0,X2]))==2*len(W)
  jOmega=m-rank(F,Q[:,~omega])
  assert len(I)<=jOmega<=max(0,bOmega-3)
  assert 2*len(W)<=m
  N0=np.array([F.mul(w[:,None],x[None,:]) for x in X0])
  L=mat(F,B.reshape(r,2*m).T,F.mul(F.mul(d0,d1)[:,None],Q.T))
  L0=mat(F,X0,L.T); L2=mat(F,X2,L.T)
  L0=L0.reshape(len(W),2,m); L2=L2.reshape(len(W),2,m)
  # L(x0)=phi0^2*y; recover y with any nonzero component of phi0.
  ix=next(i for i,t in enumerate(phi0) if t)
  Y=F.mul(L0[:,ix,:],F.inv(sq(phi0[ix])))
  assert np.array_equal(L0,F.mul(sq(phi0)[None,:,None],Y[:,None,:]))
  assert np.array_equal(L2,F.mul(sq(phi1)[None,:,None],Y[:,None,:]))
  # First-frame H and common HP1 right space.
  rho=contract(F,phi0[::-1],B,1)
  P1=F.mul(rho.T,d0[None,:]); H1=colon(F,P1,P1,a)
  HP1=rref(F,np.concatenate([H1]+[F.mul(H1,z[None,:]) for z in a]))[0]
  K=coords(P1,HP1)
  cap=lambda M,N: rank(F,M)+rank(F,N)-rank(F,np.concatenate([M,N]))
  assert 4*len(I)<=m-rank(F,L)
  print(name,"trial",trial,"m",m,"k",k,"n",len(H1),"kH",len(K),
        "dimWprime",len(W),"dimIprime",len(I),
        "rkL",rank(F,L),"bOmega",bOmega,"dimLOmega",Lomega,"kerCYw",jOmega,
        "rkY",rank(F,Y),"intersection K,X0",cap(K,X0),
        "K,X2",cap(K,X2),"K,X0+X2",cap(K,np.vstack([X0,X2])),
        "K,Y",cap(K,Y),flush=True)
files=sorted(Path(__file__).resolve().parent.glob("3x*.json"))
for p in files: test(p.name,load(F,p))
test("direct sum 16+16",direct_sum(load(F,files[0]),load(F,files[0])))

