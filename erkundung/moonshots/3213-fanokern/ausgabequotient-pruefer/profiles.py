from itertools import product
from collections import Counter
def partitions(n):
 for i in range(n+1):
  for j in range(n-i+1): yield i,j,n-i-j
def run():
 ans=set();triplets=set()
 for r in partitions(13):
  for k in product(range(6),repeat=3):
   if not 2<=sum(k)<=5 or any(r[i]<5-k[i] or 13-r[i]<3*k[i] for i in range(3)):continue
   triplets.add(tuple(sorted(zip(r,k))))
   for g in partitions(10):
    if any(g[i]<2*k[i] for i in range(3)):continue
    ans.add(tuple(sorted(zip(r,k,g))))
 print("delta=10: width/kernel types by K",dict(sorted(Counter(sum(k for r,k in T) for T in triplets).items())))
 print("delta=10: width/kernel/output types by K",dict(sorted(Counter(sum(k for r,k,g in T) for T in ans).items())))
 print("K=5:",sorted(t for t in ans if sum(k for r,k,g in t)==5))
if __name__=="__main__":run()
