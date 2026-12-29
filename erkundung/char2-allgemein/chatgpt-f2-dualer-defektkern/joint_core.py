from itertools import product
from collections import Counter,defaultdict
import closure as C
def main():
 H=defaultdict(set)
 for line in open('lift.txt'):
  if line.startswith('MASK '):
   c,t,q,alpha,p,r,hi,lo=map(int,line.split()[1:])
   if t<2:continue
   H[c,t,q,p,r].add((hi<<64)|lo)
 for k,ms in sorted(H.items()):
  c,t,q,p,r=k; cap=max(C.capacity(m) for m in ms);maxd=0;cnt=0;stats=Counter();wit=None
  for s in range(8,0,-1):
   for d in product(*(range(C.dot(n,p)+C.dot(n,r)+1)for n in C.P)):
    if sum(d)!=s:continue
    for m in sorted(ms):
     z=C.solve(d,p,r,0,c,stats,initial=m,mincap=5)
     if z:
      md=C.capacity(z[1][1])
      if s>maxd:maxd=s;wit=(d,md)
      cnt+=1;break
   if maxd:break
  print(k,'masks',len(ms),'cap',cap,'Dmax',maxd,'witness',wit,'count_d_at_max',cnt,flush=True)
if __name__=='__main__':main()
