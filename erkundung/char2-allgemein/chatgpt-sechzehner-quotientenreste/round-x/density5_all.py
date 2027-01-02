from line_cut import *
from collections import defaultdict
def all_dense(T,m):
 B={a:basis(c for p,b,c in T if p==a)for a in range(1,64)}
 V=[(a,xor(x for i,x in enumerate(U)if s>>i&1))for a,U in B.items()for s in range(1,1<<len(U))]
 D=defaultdict(list)
 for (a,x),(b,y)in combinations(V,2):
  if a!=b:D[x^y].append(((a,x),(b,y)))
 assert max(map(len,D.values()))==2
 C4={tuple(sorted(H[0]+H[1]))for H in D.values()if len(H)==2};X=defaultdict(list)
 for Q in C4:
  for v in Q:X[v].append(Q)
 def ind(W):
  H={}
  for a,x in W:H.setdefault(a,[]).append(x)
  return sum(rank(U)for U in H.values())==len(W)
 res=set();hist=Counter()
 for Q in sorted(C4):
  for v in Q:
   for R in X[v]:
    W=set(Q+R)
    if len(W)==7 and ind(W):
     H=canonical(x for a,x in W);assert len(H)==5
     hist['4,4,6']+=1;res.add(H)
 for z,Q in D.items():
  if len(Q)!=2:continue
  W=Q[0]+Q[1]
  if not ind(W):continue
  for a,x in V:
   for R in D.get(z^x,[]):
    R=R+((a,x),)
    U=set(W+R)
    if len(U)==7 and ind(U):
     H=canonical(x for a,x in U);assert len(H)==5
     hist['4,5,5']+=1;res.add(H)
 print('dense 5 spaces',len(res),'hist',hist,flush=True)
 for H in res:assert sum(len(fi(H,U))for U in B.values())==7
 return sorted(res)
from fast import fi
if __name__=='__main__':
 m,T=load('s0.json');json.dump(all_dense(T,m),open('dense5.json','w'))
