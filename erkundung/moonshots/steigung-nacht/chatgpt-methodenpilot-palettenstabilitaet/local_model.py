"""Small local normal group. Pairing relaxation only, not Brent."""
from check import *
import random
from itertools import permutations
frames=[t[:2]for t in permutations([1,2,3])]
def fmask(c,i):
 return sum(1<<j for j,(p,q) in enumerate(frames)if ((p if c==1 else q if c==2 else p^q)>>i)&1)
mask=[[fmask(c,i)for i in range(2)]for c in [1,2,3]]
def subs():
 d=set()
 for a in range(1,64):
  for b in range(a+1,64):
   d.add(tuple(sorted([a,b,a^b])))
 return sorted(d)
subs0=subs();assert len(subs0)==651
rng=random.Random(15)
def pure(R):
 # z with both point coordinates multiplied in R
 rr=set(R)|{0}
 return [[z for z in range(1,64)if all((z&x)in rr for x in M)]for M in mask]
def model():
 tries=0
 for R in subs0:
  K=pure(R)
  if not any(K):continue
  if set(K[0])&set(K[1]):continue # product independence
  rb=basis(R)
  for U in rng.sample(subs0,len(subs0)):
   tries+=1;ub=basis(U)
   # K_B=L⊗R, coordinate change on each slot n×e_i
   S=[(r&mask[1][i])|((r&mask[0][i])<<6)for i in range(2)for r in rb]
   K2=ub+[u<<6 for u in ub]
   pair=[sum(((s&u).bit_count()%2)<<j for j,u in enumerate(K2))for s in S]
   if rank(pair)!=4:continue
   def fiber(w):
    rows=[]
    for i in range(2):
     for u in ub:
      rows.append(en([((r&mask[0][i]&u).bit_count()%2)^(((r&mask[1][i]&u).bit_count()%2)*w)for r in rb]))
    return gfker([en(val(row,j)for row in rows)for j in range(2)])
   Z=fiber(2);W=fiber(3)
   if len(Z)!=1 or len(W)!=1 or gf_rank(Z+W)!=2:continue
   # evaluate sigma3 via direct dimensions of pure subspaces
   sig=sum((len(k)+1).bit_length()-1 for k in K)
   assert sig>0
   print('local pairing model frames',frames,'B relation space',rb,'C relation space',ub)
   print('eps,D,u,q',4,2,2,1,'pure sigma3',sig,'pure vectors',K,'two F4 fibre bases',Z,W)
   print('tried local pairs',tries,'full rank of pairing',rank(pair))
   return
 assert False,'no model found'
if __name__=='__main__':model()
