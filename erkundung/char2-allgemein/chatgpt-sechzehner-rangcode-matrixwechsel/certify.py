from itertools import product
from rankone import *
from dualpair import pairtest
from dualtriple import triple
from rankcode import check,code,cosets,valid
from dualpair import reduction
from flower import flower
from random import Random
# independent tiny rank-code check, for arbitrary local maps (not a Brent claim)
def small_graphs():
 rng=Random(882)
 for it in range(160):
  d=rng.randrange(3);n=3;L=[[rng.randrange(1<<(d+n))for j in range(rng.randrange(4))]for a in range(5)]
  # use only cases whose projection collectively spans K*
  if rank(x&((1<<d)-1)for R in L for x in R)!=d:continue
  # all graphs H*:F2^d->F2^n
  best=-1
  for HH in product(range(1<<n),repeat=d):
   drop=sum(len(R)-rank((v>>d)^xor(HH[j]for j in range(d)if v>>j&1)for v in R)for R in L)
   best=max(best,drop)
  f,A=cosets(L,d);t=d+1-f
  pred=t<=0 or any(valid(S,d)for S in combinations(A,t))
  assert pred==(best>d)
 print('small arbitrary graph tests',160,'generated, rank-code decision agrees')
if __name__=='__main__':
 small();small_graphs()
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','aug1.json','aug3.json','mixed-mult.json'):
  for tr in (False,True):check(tag,tr)
 for tag in ('s0.json','k4-actual.json','left2-positive.json','normal-circuit.json','aug1.json','aug3.json','mixed-mult.json'):pairtest(tag)
 for tag in ('normal-circuit.json','dual-shrink.json','weight-counter.json'):
  m,T=load(tag);res=code(T,m);S,n=triple(T,m,res)
  if S:print(tag,'triple',S,'examined',n,'shortened',reduction(T,m,res,S),flush=True)
  else:print(tag,'triple none; projected candidates',n,flush=True)
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','mixed-mult.json'):
  m,T=load(tag);K=local(T)
  B=supp({a:B for a,(B,C)in K.items()});C=supp({a:C for a,(B,C)in K.items()})
  print(tag,'maximum membership dimensions',max(len(s)for W,s in B),max(len(s)for W,s in C),'negative rank-one move',exact(K),flush=True)
 for tag in ('s0.json','k4-actual.json','mixed-mult.json'):flower(tag)
