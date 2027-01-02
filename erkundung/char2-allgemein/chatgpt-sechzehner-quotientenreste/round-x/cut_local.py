from cut_opt import *
from random import Random
def optlocal(T,m,v,seed=421,restarts=20):
 n,U,K,C,G=get(T,m,v);h=len(K);rng=Random(seed+v)
 def cost(W):return sum(rank(c^xor(W[j]for j in range(h)if k>>j&1)for k,c,b in X)for X in G.values())
 best=cost([0]*h);bestW=[0]*h
 for retry in range(restarts):
  W=[0]*h if retry==0 else [rng.randrange(1<<(3*n))if rng.random()<.25 else bestW[i] for i in range(h)]
  for it in range(8):
   order=rng.sample(range(h),h);changed=False
   for i in order:
    H=Counter()
    for a,X in G.items():
     L=[(k>>i&1,c^xor(W[j]for j in range(h)if j!=i and k>>j&1))for k,c,b in X]
     if not any(k for k,c in L):continue
     c0=next(c for k,c in L if k)
     F=basis((c^c0)if k else c for k,c in L)
     for x in range(1<<len(F)):H[c0^xor(z for j,z in enumerate(F)if x>>j&1)]+=1
    if not H:continue
    q=max(H.values())
    if H[W[i]]<q:
     W[i]=rng.choice([x for x,v in H.items()if v==q]);changed=True
   c=cost(W)
   if c<best:best=c;bestW=W[:]
   if best<75:break
   if not changed:break
  if best<75:
   U2=[(a,b,c^xor(bestW[j]for j,w in enumerate(K)if w>>i&1))for i,((a,b),c)in enumerate(zip(U,C))]
   brent(U2,n)
   json.dump({'m':n,'terms':U2,'v':v,'W':bestW},open('74er-found.json','w'));print('FOUND',v,best,flush=True)
   return best
 return best
if __name__=='__main__':
 m,T=load('s0.json');rng=Random(513);H=Counter()
 # first all sampled extra-kernel cases, then many arbitrary
 for i,v in enumerate(rng.sample(range(1,1<<m),1000)):
  b=optlocal(T,m,v,restarts=8);H[b]+=1
  if b<=75:print("promising",v,b,flush=True)
  if b<75:break
  if i%50==0:print(i,H,flush=True)
 print(H)
