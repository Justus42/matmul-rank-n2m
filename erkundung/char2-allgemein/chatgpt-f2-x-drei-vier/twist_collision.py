from itertools import product,combinations
from collections import Counter

def rank(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return len(b)
def t(p,x,n=5):return sum(x<<(n*i) for i in range(3) if p>>i&1)
def case(n):
 ps=tuple(range(1,n+1));pairs=list(combinations(ps,2));gamma=1;rows=Counter()
 for aa in product(range(32),repeat=len(pairs)):
  pure=[[] for _ in range(8)]; reps={p:[] for p in ps}
  for (p,q),a in zip(pairs,aa):
   R=p^q
   for s in range(1,8):
    if s>=4:w=t(s,a)
    else:w=t(s,a)^t(R,gamma)
    if s==p or s==q:reps[s].append(w)
    else:pure[s].append(w)
  for p,ws in reps.items():
   for w in ws[1:]:pure[p].append(w^ws[0])
  # forced pure rights all aligned
  for p in range(1,8):assert all(w==t(p,w>>(5*((p&-p).bit_length()-1))&31) for w in pure[p])
  b=rank([t(p,w,15) for p in range(1,8) for w in pure[p]])
  w=rank([w for p in range(1,8) for w in pure[p]])
  i=sum(rank(pure[p]) for p in range(1,4));j=rank([w for p in range(1,4) for w in pure[p]])
  o=sum(rank(pure[p]) for p in range(4,8))
  rho=i+o-b
  rows[(b,b-w,i-j,i,o,rho)]+=1
 return rows
if __name__=='__main__':
 for n in [2,3]:
  c=case(n);print('collision',n,'types',len(c),'count',sum(c.values()));
  for key,val in sorted(c.items()):print(key,val)
