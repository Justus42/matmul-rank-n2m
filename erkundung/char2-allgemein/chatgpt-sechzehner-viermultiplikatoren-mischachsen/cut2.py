from common import *
from itertools import combinations
import sys

def make(D,m):
 W={};A=[null(U,3*m)for U in D];mask=(1<<m)-1
 for c in range(3):
  # for x,y, p⊗x+q⊗y belongs D_c iff these linear equations vanish
  L={p:[xor((v>>(m*i))&mask for i in range(3)if p>>i&1)for v in A[c]]for p in range(8)}
  for p in range(8):
   for q in range(8):
    if p or q:W[p|(q<<3),c]=canonical(null([a|(b<<m)for a,b in zip(L[p],L[q])],2*m))
 return W

def wreal(U,m):
 mask=(1<<m)-1
 def ok(v):x=v&mask;y=v>>m;return x and y and x!=y
 for x in U:
  if ok(x):return x
 for x,y in combinations(U,2):
  if ok(x^y):return x^y
 return 0

def dfs(W,m,target=4,maxnodes=30000):
 keys=list(W);K={key:basis(V)for key,V in W.items()};V0={};roots=[]
 for n in range(1,8):
  p,q=[v for v in range(1,8)if not(v&n).bit_count()%2][:2]
  for c in range(3):roots.append(W[p|(q<<3),c])
 # DFS pairs; exact search each node as actual subspace intersection in param space
 seen=set();todo=[U for U in roots if wreal(U,m)];hist=Counter();best=0;wit=None;ntry=0
 while todo:
  U=todo.pop()
  if U in seen:continue
  seen.add(U)
  u=wreal(U,m)
  if not u:continue
  closed=[(M,c)for M,c in keys if all(not red(x,K[M,c])for x in U)]
  C=[basis(M for M,c in closed if c==cc)for cc in range(3)];d=sum(map(len,C));hist[d]+=1
  if d>best:
   best=d;wit=u;print('new best',best,'node',len(seen),'space',len(U),'closure ranks',list(map(len,C)),flush=True)
  if d>=target:return seen,hist,best,wit,True
  if len(seen)>=maxnodes:break
  # add an independent new constraint; all necessary branches retained
  for M,c in keys:
   if not red(M,C[c]):continue
   I=canonical(fi(U,K[M,c]));ntry+=1
   if I!=U and I not in seen and wreal(I,m):todo.append(I)
  if len(seen)%100==0:print('nodes',len(seen),'frontier',len(todo),'checks',ntry,'best',best,flush=True)
 return seen,hist,best,wit,not todo
if __name__=='__main__':
 m,T=load('mixed-mult.json');O,Pi,Y,I,D,*_=data(T,m);D=list(map(basis,D));W=make(D,m);print('space ranks hist',Counter(map(len,W.values())),flush=True)
 seen,hist,best,wit,complete=dfs(W,m,int(sys.argv[1])if len(sys.argv)>1 else 4);print('done',len(seen),hist,best,wit,complete);(PTH/'cut2-result.json').write_text(json.dumps({'nodes':len(seen),'hist':hist,'best':best,'wit':wit,'complete':complete}))
