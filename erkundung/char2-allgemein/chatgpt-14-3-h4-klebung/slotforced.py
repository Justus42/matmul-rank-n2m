from itertools import product,combinations
from collections import defaultdict
A=[(p,q,p^q)for p in range(1,8)for q in range(1,8)if p!=q]
ex=defaultdict(int)
for line in open('plusrest.raw'):
 h,hit,a,d,*ks=map(int,line.split())
 # Forget slot, preserve actually possible orientation equality patterns.
 for s in range(len(ks),5):
  pairs=list(combinations(range(s),2))
  for v in product(ks,repeat=s):
   if len(set(v))!=len(ks):continue
   m=sum(1<<(3*i+c)for i,(j,k)in enumerate(pairs)for c in range(3)if A[v[j]][c]==A[v[k]][c])
   ex[h,a,s,m]|=hit
with open('slotforced.txt','w')as f:
 for (h,a,s,m),hit in sorted(ex.items()):print(h,a,s,m,hit,file=f)
print('exact equality patterns',len(ex))
