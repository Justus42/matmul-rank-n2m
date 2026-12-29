from itertools import product
from collections import Counter
import glue
def universal():
 H=Counter();S=[];C=Counter()
 # normalize ordered anchors by GL3; all 7 slot points and all 9 null pairs retained
 for P,Q in [(1,1),(1,2)]:
  for Z in glue.P:
   lo=[int(not glue.dot(n,Z)) for n in glue.P];hi=[glue.dot(n,P)+glue.dot(n,Q) for n in glue.P]
   for d in product(*(range(l,h+1) for l,h in zip(lo,hi))):
    for c1,c2 in product(range(3),repeat=2):
     H[(P==Q,sum(d)-3,'all')]+=1
     ok,res=glue.solve(d,Z,P,Q,c1,c2,stats=C)
     if ok:
      H[(P==Q,sum(d)-3,'pass')]+=1
      S.append((d,Z,P,Q,c1,c2,res[0],res[1].bit_count()))
 for p in (False,True):
  print('equal',p,[(s,H[p,s,'all'],H[p,s,'pass']) for s in range(6)])
 print('nodes',dict(C))
 for s in S[:25]:print('survivor',s)
 print('total',len(S))
if __name__=='__main__':universal()
