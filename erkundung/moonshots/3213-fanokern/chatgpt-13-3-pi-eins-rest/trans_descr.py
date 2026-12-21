"""Generate conservative left-frame data from the complementary m=2 model."""
from localblock import *
from itertools import permutations
def group():
 return [list((0,1,b,b^1,c,c^1,b^c,b^c^1)) for b in range(2,8) for c in range(2,8) if c not in (b,b^1)]
G=group()
assert len(G)==24
def canon(F,Q,alpha,Ds):
 out=[]
 for U in G:
  M={U[q]:a for q,a in zip(Q,alpha)}
  W=sorted((U[t],d,sum(1<<U[e] for e in range(1,8) if mask>>e&1)) for t,d,mask in Ds)
  out.append((*[U[f] for f in F],*[M[q] for q in Q],*[x for s in W for x in s]))
 return min(out)
@lru_cache(None)
def models(T,B,F,h,z,m):
 g=len(B);pr=proj(T)
 i=next(x for x in range(8) if pr[x]==1)
 j=next(x for x in range(8) if pr[x]==2)
 Phi=out(i,B)|(out(j,B)<<g)
 targets=[mv(1<<i,B) for i in range(m)]
 best=100;ans=set()
 for r,V,I in offspaces(g):
  if r>best:break
  if Phi not in V:continue
  if h not in I[pr[1]] or z not in I[pr[1]]:continue
  if any(t not in I[pr[f]] for t,f in zip(targets,F)):continue
  best=r
  if r==1:
   u=next(v for v in V if v)
   def ev(a):return par(u&a) # g=1
   ans.add(sum(1<<e for e in range(1,8) if e!=T and not ev(pr[e])))
  else:ans.add(0)
 return best,tuple(sorted(ans))

def main():
 Q=tuple(range(2,8));P=1;m=2;outset=set()
 for line in open(sys.argv[1]):
  if not line.startswith('DATA '):continue
  T=[]
  for z in line.split()[1:]:
   t,vs=z.split(':')
   T.append((int(t),basis([int(x) for x in vs.strip(',').split(',')])))
  assert all(len(B)==1 for _,B in T)
  for alpha in product(range(1<<m),repeat=6):
   H=[]
   for t,B in T:
    S={mv(c,B)^out(q,B) for q,c in zip(Q,alpha) if q!=t}
    if len(S)!=1:break
    h=next(iter(S));z=mv(alpha[Q.index(t)],B)^h if t in Q else 0
    H.append((t,B,h,z))
   else:
    for F in product(range(1,8),repeat=m):
     costs=[models(t,B,F,h,z,m) for t,B,h,z in H]
     cost=sum(r for r,_ in costs)
     if cost>7:continue
     assert cost==7
     assert sorted(r for r,_ in costs)==[1,1,1,2,2]
     for M in product(*(a for r,a in costs)):
      Ds=[(h[0],r,mask) for h,(r,v),mask in zip(H,costs,M)]
      outset.add(canon(F,Q,alpha,Ds))
 for t in sorted(outset):print(*t)
if __name__=='__main__':main()
