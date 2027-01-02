from synthetic import *
import sys
rng=random.Random(310113);mask=(1,3,4,3,4,4,3);base=[(p,c)for p in range(7)for c in range(3)if mask[p]>>c&1];G=[q for q in itertools.permutations(range(1,8),3)if rank(q)==3];PP=list(itertools.permutations(range(3)));t=3
allU=[{0}]+[{0,i}for i in range(1,8)]; allU += [set(null([n],3))|{0}for n in []] # use all binary 2D subspaces
allU += [set([0,a,b,a^b])for a,b in itertools.combinations(range(1,8),2) if a<b and a<(a^b) and b<(a^b)]+[set(range(8))]
assert len(allU)==16
from model import basis as bb
def span(B):return set(Blin(B,h)for h in range(1<<len(B)))
stat=Counter();best=None;tests=0
for z in range(30000):
 S=[[]for _ in range(21)]
 for i in range(3):
  g=rng.choice(G);per=rng.choice(PP)
  for p,c in base:S[3*(Blin(list(g),p+1)-1)+per[c]].append(1<<i)
 S=[span(bb(b))for b in S]
 for _ in range(rng.randrange(1,8)):
  i=rng.randrange(21);S[i]=rng.choice(allU)
 s=sum(len(x).bit_length()-1 for x in S)
 if s>31:continue
 F=[]
 for n,p in FR:
  I=set.intersection(*(S[3*(q-1)+c]for c,q in enumerate(p)))
  for a in bb(sorted(I)):F.append((n,p,a))
 if rank(a for n,t,a in F)<3:continue
 if any(sum(any((a&u).bit_count()%2 for nn,t,a in F if nn==n)for n in range(1,8))<6 for u in range(1,8)):continue
 tests+=1;r=calc(F,3)
 if r[3]==r[2] and r[4]==3:
  stat[r[5]]+=1
  if best is None or r[5]<best[0]:best=(r[5],r,F)
  if r[5]<30:print('COUNTER',best);break
print('glue3',z+1,'tests',tests,'valid',sorted(stat.items()),'best',best)
