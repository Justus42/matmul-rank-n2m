"""Generate conservative left-frame data from the complementary m=2 model."""
from localblock import *
from itertools import permutations
def group():
 return [list((0,1,b,b^1,c,c^1,b^c,b^c^1)) for b in (2,) for c in range(2,8) if c not in (b,b^1)]
G=group()
assert len(G)==4
def canon(F,Q,alpha,Ds):
 out=[]
 for U in G:
  M={U[q]:a for q,a in zip(Q,alpha)}
  W=sorted((U[t],d,(255 if mask==255 else sum(1<<U[e] for e in range(1,8) if mask>>e&1))) for t,d,mask in Ds)
  out.append((*[U[f] for f in F],*[M[q] for q in Q],len(W),*[x for s in W for x in s]))
 return min(out)
@lru_cache(None)
def models(T,B,F,h,z,m):
 g=len(B);pr=proj(T)
 i=next(x for x in range(8) if pr[x]==1)
 j=next(x for x in range(8) if pr[x]==2)
 Phi=out(i,B)|(out(j,B)<<g)
 targets=[mv(1<<i,B) for i in range(m)]
 ans=set()
 for r,V,I in offspaces(g):
  if Phi not in V:continue
  if h not in I[pr[1]] or z not in I[pr[1]]:continue
  if any(t not in I[pr[f]] for t,f in zip(targets,F)):continue
  mask=sum(1<<e for e in range(1,8) if e!=T and I[pr[e]]=={0})
  ans.add((r,mask))
 return tuple(sorted(ans))

def allocations(n,k):
 if not k:
  if not n:yield ()
  return
 for a in range(n+1):
  for R in allocations(n-a,k-1):yield (a,)+R

def main():
 Q=tuple(range(3,8));P=1;m=1;outset=set()
 for line in open(sys.argv[1]):
  if not line.startswith('DATA '):continue
  T=[]
  for z in line.split()[1:]:
   t,vs=z.split(':')
   T.append((int(t),basis([int(x) for x in vs.strip(',').split(',')])))
  assert all(len(B)==1 for _,B in T)
  for alpha in product(range(1<<m),repeat=5):
   H=[]
   for t,B in T:
    S={mv(c,B)^out(q,B) for q,c in zip(Q,alpha) if q!=t}
    if len(S)!=1:break
    h=next(iter(S));z=mv(alpha[Q.index(t)],B)^h if t in Q else 0
    H.append((t,B,h,z))
   else:
    for F in product(range(1,8),repeat=m):
     A=[models(t,B,F,h,z,m) for t,B,h,z in H]
     for v in product(*A):
      need=sum(r for r,mask in v)
      if need>7:continue
      # all local groups positive or one-dimensional padding in a zero quotient group
      T0=[t for t,B,h,z in H]
      for delta in allocations(7-need,7):
       Ds=[(h[0],r+delta[h[0]-1],mask) for h,(r,mask) in zip(H,v)]
       Ds += [(t,delta[t-1],255) for t in range(1,8) if t not in T0 and delta[t-1]]
       outset.add(canon(F,Q,alpha,Ds))
 for t in sorted(outset):print(*t)
if __name__=='__main__':main()
