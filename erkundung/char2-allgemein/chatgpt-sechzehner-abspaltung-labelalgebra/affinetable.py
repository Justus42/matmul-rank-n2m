from cuts import *
from itertools import combinations
def run():
 for j in range(1,5):
  C=Counter()
  for V in set(canonical(z)for z in combinations(range(1,16),j)if rank(z)==j):
   a=sum((v&1)<<i for i,v in enumerate(V))
   L=[sum(((v>>(k+1))&1)<<i for i,v in enumerate(V))for k in range(3)]
   r=rank(t(P,a^xor(L[k]for k in range(3)if P>>k&1),j,3)for P in range(1,8))
   C[rank(L),r]+=1
  assert min(r for l,r in C)==(2,4,5,6)[j-1]
  print('affine support rank',j,'(rank L, evaluation rank) hist',sorted(C.items()),flush=True)
if __name__=='__main__':run()
