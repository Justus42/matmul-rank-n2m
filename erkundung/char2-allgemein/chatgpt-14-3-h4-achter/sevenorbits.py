from itertools import product, permutations
from collections import defaultdict, Counter
N=[1,2,4,8,3,5,9]
perm=[]
for a,b,c in permutations([2,4,8]):
 for aa,bb,cc in product(range(2),repeat=3):
  B=[1,a^aa,b^bb,c^cc]
  M=lambda x: __import__('functools').reduce(int.__xor__,(B[j]for j in range(4)if x>>j&1),0)
  assert M(1)==1 and sorted(map(M,N))==sorted(N)
  perm.append([N.index(M(x))for x in N])
assert len({tuple(x)for x in perm})==48
R=defaultdict(lambda:[0]*16);sizes=Counter()
for l in open('leaf-models.txt'):
 a=list(map(int,l.split()));assert a[:9]==[9,1,*N]
 ori=a[9:16];m=a[16:32]
 orb=[]
 for p in perm:
  v=[0]*7
  for i,j in enumerate(p):v[j]=ori[i]
  orb.append(tuple(v))
 key=min(orb);sizes[key]+=1
 for j,x in enumerate(m):R[key][j]|=x
with open('orbit-models.txt','w')as f:
 for k,m in sorted(R.items()):print(9,1,*N,*k,*m,file=f)
print('raw leaves',sum(sizes.values()),'orbits',len(R),'orbit sizes',dict(sorted(Counter(sizes.values()).items())))
