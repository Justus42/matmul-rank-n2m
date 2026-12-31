"""Finite exact algebra test of the full-matrix representation and Moore transport."""
from pathlib import Path
import sys
import numpy as np
from itertools import product
from universal import cols
from newcheck import cross,dot,normal,ginv,prodv,dspan,tnormal
sys.path.insert(0,str(Path(__file__).resolve().parent/'fable'))
from lib import mul,inv,rank,rref,span,dim,matmul,left_kernel,nullspace,colon,intersect,solve_rows
OM=[a for a in range(1,64)if normal(*cols(a))]
N=np.array([[(normal(*cols(a))>>i)&1 for i in range(3)]for a in OM],dtype=np.int64)
A=np.array([[(a>>(2*i+j))&1 for j in range(2)]for a in OM for i in range(3)]).reshape(len(OM),3,2)
rng=np.random.default_rng(550)
# GF(2^16); generic finite specialization independent of witness generator
al=np.array([1,2,4]);a2=mul(al,al);a4=mul(a2,a2)
v=cross(al,a2);delta=dot(v,a4);assert delta
P=ginv(np.array([mul(a4,inv(delta)),al,a2])).T
phi=np.array([1,17]);psi=np.array([3,5])
L=np.bitwise_xor.reduce(mul(A,phi[None,None,:]),axis=2);Lb=np.bitwise_xor.reduce(mul(A,psi[None,None,:]),axis=2)
raw=matmul(L,P.T);rb=matmul(Lb,P.T);lam=raw[:,0];assert np.all(lam)
aa=[mul(raw[:,i],inv(lam))for i in range(3)];bb=[mul(rb[:,i],inv(lam))for i in range(3)]
c=[np.zeros(len(OM),dtype=np.int64),bb[1]^mul(aa[1],bb[0]),bb[2]^mul(aa[2],bb[0])]
rr=matmul(N,al[:,None]).ravel();assert np.all(rr)and np.array_equal(c[1],mul(c[2],rr))
NN=matmul(N,ginv(P)) # row n -> n P^{-1} = (P^{-T}n)^T 
assert not np.any(np.bitwise_xor.reduce(mul(NN,np.array(aa).T),axis=1))
assert not np.any(np.bitwise_xor.reduce(mul(NN,np.array(bb).T),axis=1))

def check_case(Psi,name):
 Psi=rref(Psi)[0];B=len(Psi)
 ps=span(prodv(Psi,c[1]),prodv(Psi,c[2]))
 D=len(ps);t,W=tnormal(Psi,NN) # tnormal handles general coefficients
 assert t>=4*B-3*D
 # Choose an arbitrary section e in the actual scalar channel, no special assumptions.
 e_matrix=rng.integers(0,65536,size=(D,len(OM)),dtype=np.int64)
 e=lambda h:matmul(solve_rows(ps,h),e_matrix)
 # Build full image matrix and symmetrisation map in Psi coordinates.
 F=[];S=[]
 mon=[(i,j)for i in range(3)for j in range(i,3)]
 for i,j in product(range(3),repeat=2):
  F.extend(prodv(prodv(Psi,aa[i]),aa[j])^prodv(e(prodv(Psi,c[j])),aa[i]))
  for h in range(B):
   s=np.zeros(6*B,dtype=np.int64);s[mon.index(tuple(sorted((i,j))))*B+h]=1;S.append(s)
 F=np.array(F);S=np.array(S)
 lifts=[]
 for i in range(3):
  for w in W:
   q=np.zeros(9*B,dtype=np.int64)
   for j in range(3):
    q[(3*i+j)*B:(3*i+j+1)*B]=solve_rows(Psi,prodv(w[None,:],NN[:,j]))[0]
   lifts.append(q)
 if not lifts:lifts=np.zeros((0,9*B),dtype=np.int64)
 else:lifts=np.array(lifts)
 assert not np.any(matmul(lifts,F))
 ker=matmul(lifts,S);assert rank(ker)==3*t
 # Select a linear section containing all normal lifts.
 J=np.concatenate([ker,np.eye(6*B,dtype=np.int64)])
 _,piv=rref(J.T)
 extra=[i-len(ker)for i in piv if i>=len(ker)]
 Lifts=np.concatenate([lifts,np.array([np.eye(9*B,dtype=np.int64)[(3*mon[i//B][0]+mon[i//B][1])*B+i%B]for i in extra]).reshape(-1,9*B)])
 assert rank(matmul(Lifts,S))==6*B
 h=rank(matmul(Lifts,F))
 assert h<=6*B-3*t
 assert 2*(6*B-3*t)<=9*D
 print(name,'B,delta,tPsi,section rank:',B,D,t,h)
if __name__=='__main__':
 normal_groups=np.array([[(normal(*cols(a))==j)for a in OM]for j in range(1,8)],dtype=np.int64)
 check_case(normal_groups,'localised')
 # length-three cyclic chain on seven distinct normal classes (one position per class)
 w=np.zeros(len(OM),dtype=np.int64)
 for j in range(1,8):w[next(i for i,a in enumerate(OM)if normal(*cols(a))==j)]=1
 check_case(np.array([w,mul(w,rr),mul(w,mul(rr,rr))]),'chain length 3')
 # All rank-two labels; stochastic subspaces plus stable directions.
 for step in range(1,9):
  X=rng.integers(0,2,size=(step,len(OM)),dtype=np.int64)
  if step%2==0:X=np.concatenate([X,normal_groups[:3]])
  check_case(X,'mixed '+str(step))
