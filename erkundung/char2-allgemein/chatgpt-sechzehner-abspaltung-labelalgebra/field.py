from algebra import *
import universal as un
import gf8 as F
def mult_structure(m,T):
 E,b=un.states([(4,0),(2,1)]);c,sig,ba,m1,o,X,frames=un.realization(E,b)
 assert m1==m and o==228
 # verify actual Omega frames generator matches data
 O=[]
 for j,(fr,f) in enumerate(frames):
  a=sum(((fr[0]>>i)&1)<<(2*i)for i in range(3))^sum(((fr[1]>>i)&1)<<(2*i+1)for i in range(3))
  O.append((a,(X[2*j]<<m)|X[2*j+1]))
 assert [tuple(t[:2])for t in T[:o]]==O
 Z={}
 for j,(n,fr)in enumerate(un.FR):
  I=[i for i,(r,f)in enumerate(frames)if r==fr];A=[frames[i][1]for i in I]
  assert len(I)==len(E[j])
  D=[coord(A,F.sc(f,2))for f in A];assert all(v is not None for v in D)
  for l,i in enumerate(I):
   for k in (0,1):Z[2*i+k]=xor(X[2*ii+k]for v,ii in zip(D,I)if v>>l&1)
 # recover S in standard X basis from relation map, verify well-defined
 idx=[];R=RREF()
 for i,x in enumerate(X):
  if R.add(x):idx.append(i)
 assert len(idx)==m
 A=[X[i]for i in idx];B=[Z[i]for i in idx]
 S=[xor(B[j]for j in range(m)if coord(A,1<<i)>>j&1)for i in range(m)]
 assert all(apply(S,x)==Z[i] for i,x in enumerate(X))
 for i,x in enumerate(S):assert apply(S,apply(S,x))^x==1<<i # S^3+S+I
 return S
def tr(A,m):return [sum(((v>>i)&1)<<j for j,v in enumerate(A))for i in range(m)]
def fieldbasis(S,m):
 R=RREF();idx=[]
 for i in range(m):
  u=1<<i
  if R.red(u):
   idx.append(u)
   assert R.add(u) and R.add(apply(S,u))and R.add(apply(S,apply(S,u)))
 assert len(idx)*3==m
 B=[x for u in idx for x in (u,apply(S,u),apply(S,apply(S,u)))]
 return B
def check():
 m,T=load('mixed-mult.json');brent(T,m);K=local(T);A=blocks(K,m);S=mult_structure(m,T);ST=tr(S,m)
 assert all([apply(R,x)for x in S]==[apply(S,x)for x in R]for R in A.values())
 print('GF8 multiplication verified: every label block commutes',len(A),flush=True)
 for d,n,M in ((0,2,S),(1,3,ST)):
  for a,V in K.items():
   W=canonical(V[d]);assert all(not red(sum(apply(M,z)<<(m*i)for i,z in enumerate(pieces(x,m,n))),W)for x in W)
 print('all row and column spaces GF8 invariant',flush=True)
 # seek low-rank factor products of blocks; include linear combinations with low rank
 by=sorted(A.values(),key=rank);best=rank(by[0]);Q=by[:120];bestM=by[0]
 for i,R in enumerate(Q):
  for V in Q[:i]:
   for W in ([apply(R,x)for x in V],[apply(V,x)for x in R],[x^y for x,y in zip(R,V)]):
    k=rank(W)
    if 0<k<best:best=k;bestM=W;print('new low algebra rank',best,flush=True)
    if best==3:break
   if best==3:break
  if best==3:break
 print('low algebra rank achieved',best,flush=True)
 if best==3:
  AA={k:tr(W,m)for k,W in A.items()}
  x=next(x for x in bestM if x);y=next(x for x in tr(bestM,m)if x)
  print('rank one over GF8 forward/dual hull',hull(A,[x],m)[:2],hull(AA,[y],m)[:2],flush=True)
 return S
if __name__=='__main__':check()
