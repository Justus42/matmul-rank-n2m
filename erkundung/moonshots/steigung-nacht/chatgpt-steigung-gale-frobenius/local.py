from fano import *
def local(S,n):
 E=basis(tensor(p,x,n) for p,A in enumerate(S,1) for x in basis(A)); v=len(E)
 # Q by evaluating basis of Ann E
 D=null(E,3*n); dim=len(D)
 def q(p,x):
  a=tensor(p,x,n)
  return sum(((z&a).bit_count()%2)<<j for j,z in enumerate(D))
 R=[]
 for p in range(1,8):
  Qp=basis(q(p,1<<i) for i in range(n))
  for z in null(Qp,dim):R.append(sum(z<<(i*dim) for i in range(3) if p>>i&1))
 L=null(R,3*dim)
 glob=basis(sum(q(1<<j,1<<i)<<(j*dim) for j in range(3)) for i in range(n))
 return len(L)-len(glob),len(L),len(glob),E,L,glob
if __name__=='__main__':
 for n,N in [(1,None),(2,None),(3,50000),(4,50000)]:
  rng=random.Random(100+n);S=allspaces(n)
  seq=product(S,repeat=7) if N is None else (tuple(rng.choice(S) for p in range(7)) for _ in range(N))
  C=Counter()
  for X in seq:
   d,*other=local(X,n);C[d]+=1
   if d:
    print('counterexample',n, [sorted(s) for s in X],prof(X,n),other);break
  print('n',n,'count',sum(C.values()),C)
