"""Exact packed linear algebra for path and product spaces."""
import complete as co
rr=co.rr
L=co.L
def path(A,i,j,q):
 a,b=A
 return rr.tensor(a,j,q) ^ (rr.tensor(b,i,q)<<(3*q)) ^ (rr.tensor(a^b,i^j,q)<<(6*q))
def raw(q):
 return {a:[path(a,1<<i,0,q) for i in range(q)]+[path(a,0,1<<i,q) for i in range(q)] for a in L}
def pure(f,null,q):
 return [co.basis([] if c==null else [rr.tensor(p,1,q)]) for c,p in enumerate(f)]
def flat(B,q):
 return co.basis(v<<(3*q*c) for c in range(3) for v in B[c].values())
def prodrank(W,q,RAW):
 out=co.basis([])
 for a in L:
  for z in rr.ker([co.rem(W,x) for x in RAW[a]]):
   co.add(out,rr.tensor(a[0],z,2*q) ^ (rr.tensor(a[1],z,2*q)<<(6*q)))
 return len(out)
