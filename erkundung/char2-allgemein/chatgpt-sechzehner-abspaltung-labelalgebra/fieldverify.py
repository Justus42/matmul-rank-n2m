from fieldcuts import *
def verify():
 m,T=load('mixed-mult.json');K=local(T);A=blocks(K,m);S=mult_structure(m,T)
 B=fieldbasis(S,m);co=frame(B,m);q=m//3;U=B[::3];Z={}
 R=[]
 for a,(L,C) in K.items():
  M=[sum(co(apply(A[a,i,j],u))<<(m*i)for i in range(2)if (a,i,j)in A)for j in range(3)for u in U]
  r=F.rank(M);assert r*3==len(L)
  R.append(r);Z[a]=M
 for ell in range(6):
  for j in range(3):
   for k in range(q):
    z=xor(Z[a][j*q+k]for a in Z if a>>ell&1)
    target=1<<(3*k+m*(ell%2)) if j==ell//2 else 0
    assert z==target
 print('GF8 exact tensor, binary left labels, width & rank',q,sum(R), 'nonzero ranks',sorted(Counter(r for r in R if r).items()),flush=True)
if __name__=='__main__':verify()
