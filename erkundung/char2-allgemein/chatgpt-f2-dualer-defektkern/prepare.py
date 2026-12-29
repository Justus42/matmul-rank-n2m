from duals import *
from collections import Counter
import sys
cnt=Counter()
for c,d in ((0,0),(0,1)):
 D=delta(keys(c,d))
 for alpha in (1,2,3):
  B=null([tensor(1<<j,alpha,2)for j in range(3)],6)
  assert len(B)==3
  for S in subs(B):
   L=basis(coeff(S,B));t=len(L)
   if not 1<=t<=3:continue
   res=lifts(L,D)
   if res is None:continue
   I,G=res
   # send core, base of normalized lift columns
   print(c,d,alpha,t,len(G),*L,*G)
   cnt[c,d,alpha,t,len(G)]+=1
print('cases',sum(cnt.values()),'hist',sorted(Counter((a,b,t,lenG)for a,b,_,t,lenG in cnt).items()),file=sys.stderr)
