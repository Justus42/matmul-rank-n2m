from itertools import product,combinations
from collections import Counter
def rk(xs):
 p={}
 for x in xs:
  while x:
   k=x.bit_length()
   if k in p:x^=p[k]
   else:p[k]=x;break
 return len(p)
def comps(n,k):
 if k==1:
  yield (n,);return
 for a in range(n+1):
  for b in comps(n-a,k-1):yield (a,)+b
def masks(count):
 idx=[]
 for v,n in enumerate(count):idx.extend([v]*n)
 return idx,[sum(1<<j for j,v in enumerate(idx) if v>>i&1) for i in range(3)]
def test(count):
 idx,ks=masks(count)
 # Grouping by full membership pattern for every subset of relation supports.
 for s in range(1,8):
  covered=0
  for i in range(3):
   if s>>i&1:covered|=ks[i]
  gg=[]
  for p in range(1,8):
   w=sum(1<<i for i,v in enumerate(idx) if v==p and covered>>i&1)
   if not w:continue
   if p.bit_count()>=2:gg.append(w)
   else:gg += [1<<i for i in range(8) if w>>i&1]
  assert rk(gg)==len(gg)
  t=sum(rk(gg+[r])==len(gg) for r in ks)
  g=len(gg)
  if g<t+1:return (s,g,t)
 return None
def main():
 h=Counter();bad=Counter()
 for c in comps(8,8):
  idx,ks=masks(c)
  if min(x.bit_count() for x in ks)<2 or len(set(ks))<3:continue
  r=rk(ks)
  h['rank'+str(r)]+=1
  v=test(c)
  if v:
   h['rank'+str(r)+' excluded']+=1
   bad[r,v[1],v[2]]+=1
  else:h['rank'+str(r)+' remains']+=1
 print('membership count vectors (slot permutations only):', sorted(h.items()))
 print('excluded by aggregate right-support cut:',sorted(bad.items()))
 # dependent branch is excluded by direct argument even when one overlap pattern missing;
 # the support cut also excludes these because some relation collapses to a single aggregate.
 assert h['rank2 remains']==0
if __name__=='__main__':main()

