# Additional test: identify all three common terms (13 terms), then allow a free 14th term.
import itertools as it, collections as co, numpy as np, sys, time
from search64_fast import Field,geometry,pairframe,fastD

def run(q,only=None):
 F=Field(q);P,ix,seeds=geometry(F);t0=time.monotonic();index=co.defaultdict(set);cache={}
 def pf(e,f):
  if (e,f) not in cache:cache[e,f]=pairframe(F,P,e,f)
  return cache[e,f]
 def transform(S,B):
  z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
  perm=[ix[tuple(v)] for v in z]
  return tuple(sorted(tuple(perm[x] for x in e) for e in S))
 for _,_,S in seeds:
  for cp in it.permutations(range(3)):
   s=tuple(tuple(e[i] for i in cp) for e in S)
   for e,f in it.permutations(s,2):
    key,B,inv=pf(e,f);index[key].add(transform(s,inv))
 # D depends only on equality pattern among three nonzero ratios.
 # enumerate all actual pairs, aggregate by equality partition and choose representative.
 pats={}
 for r,s in it.product(range(1,q),repeat=2):
  k=(r==1,s==1,r==s)
  if k not in pats:pats[k]=[r,s,0]
  pats[k][2]+=1
 print('FIELD',q,'ratio patterns',pats,flush=True)
 tot=co.Counter()
 for t,v,S in seeds:
  if only is not None and t!=only:continue
  a=set(S);images=set()
  for e,f in it.permutations(S,2):
   key,B,inv=pf(e,f)
   z=F.mat(P,B.T);nz=np.argmax(z!=0,axis=1);z=F.mul[z,F.inv[z[np.arange(len(z)),nz]][:,None]]
   perm=[ix[tuple(v)] for v in z]
   for s in index[key]:
    b=tuple(sorted(tuple(perm[x] for x in e2) for e2 in s))
    if len(a.intersection(b))==3:images.add(b)
  h=co.Counter()
  for b in images:
   b=set(b);edges=sorted(a|b);shared=sorted(a&b);assert len(edges)==13
   w1=tuple(int(x in a) for x in edges);w2=[int(x in b) for x in edges]
   for r,s,mult in pats.values():
    w2[edges.index(shared[1])]=r;w2[edges.index(shared[2])]=s
    D=fastD(F,edges,(w1,w2));h[D]+=mult
  # For actual dim M=2, rank of forced local relations is at least D-2.
  # Existing rows span at most 26-(D-2); 13 terms U dimension <=3*that.
  # A further rank-two term adds at most 4 to U.
  assert all(3*(28-D)+4<39 for D in h)
  tot.update(h);print('SEED',t,v,'images',len(images),'D',sorted(h.items()),'upper_U',max(3*(28-D)+4 for D in h),flush=True)
 print('TOTAL',q,sorted(tot.items()),'seconds',round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else None)
