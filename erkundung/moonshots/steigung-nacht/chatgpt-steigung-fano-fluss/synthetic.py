from check import *
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
FR=[(n,t)for n in range(1,8)for t in itertools.permutations([p for p in range(1,8)if not (p&n).bit_count()%2])]
def calc(F,tt):
 # frame triples plus coefficient row a; choose two independent endpoints each; impose exact point/colour relations for supplied Lambda basis
 O=len(F);E=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j),a)for j,(n,t,a)in enumerate(F)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x,a in E if p==P and c==C and a>>i&1])for P in range(1,8)for C in range(3)for i in range(tt)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));D=basis([ten(p,q(x),m)for j,c,p,x,a in E]);C=[ten(t[0],q(1<<(2*j+1)),m)for j,(n,t,a)in enumerate(F)];cr=rank(D+C)-len(D);L=[XOR([c for c,(n,t,a)in zip(C,F)if a>>i&1])for i in range(tt)];lr=rank(D+L)-len(D);Lc=3*O-sum(rank(q(x) for j,c,p,x,a in E if p==P and c==C)for P in range(1,8)for C in range(3));return m,len(D),O,cr,lr,Lc
# Choose small point-colour row subspaces on Lambda dual.
def search(tt,tries):
 rng=random.Random(31011+tt);stat=Counter();best=None;tests=0;minS=999
 # local partitions: each colour has zero, a line, or full Lambda dual (for tt=2), union spans full
 U=[{0}]+[{0,i}for i in range(1,1<<tt)]+[set(range(1<<tt))]
 A=[]
 for Xs in itertools.product(U,repeat=3):
  if rank(set.union(*Xs))==tt:
   w=sum((len(x)).bit_length()-1 for x in Xs);A.append((w,Xs))
 by={w:[x for v,x in A if v==w]for w in set(v for v,x in A)}
 for z in range(tries):
  budget=rng.randrange(7*tt,10*tt+2);sizes=[tt]*7
  for _ in range(budget-7*tt):
   j=rng.randrange(7);sizes[j]=min(sizes[j]+1,3*tt)
  S=[rng.choice(by[s])for s in sizes];F=[]
  for n,t in FR:
   I=set.intersection(*(S[p-1][c]for c,p in enumerate(t)))
   for a in basis(sorted(I)):F.append((n,t,a))
  if rank(a for n,t,a in F)<tt:continue
  # Every nonzero lambda has at least six active normal groups, a necessary condition in independent class case.
  if any(sum(any((a&u).bit_count()%2 for nn,t,a in F if nn==n)for n in range(1,8))<6 for u in range(1,1<<tt)):continue
  tests+=1;r=calc(F,tt)
  if r[3]==r[2] and r[4]==tt:
   stat[r[5]]+=1
   if best is None or r[5]<best[0]:best=(r[5],r,F)
   if r[5]<10*tt: print('COUNTER',tt,best);break
 print('synthetic',tt,'draws',z+1,'tests',tests,'valid',sorted(stat.items()),'best',best)

def glues(tries=20000):
 rng=random.Random(2311);mask=(1,3,4,3,4,4,3);base=[(p,c)for p in range(7)for c in range(3)if mask[p]>>c&1];U=[{0},{0,1},{0,2},{0,3},{0,1,2,3}]
 # transform one scalar support pattern by GL(3,2) and colour permutation.
 G=[q for q in itertools.permutations(range(1,8),3)if rank(q)==3];stat=Counter();best=None;tests=0
 for z in range(tries):
  g=rng.choice(G);per=rng.choice(list(itertools.permutations(range(3))));B=[(Blin(list(g),p+1)-1,per[c])for p,c in base];S=[{0}|({1}if (p,c)in base else set())|({2}if (p,c)in B else set())for p in range(7)for c in range(3)];S=[{0,1,2,3}if x=={0,1,2}else x for x in S]
  for _ in range(rng.randrange(1,5)):
   i=rng.randrange(21);S[i]=rng.choice(U)
  s=sum(len(x).bit_length()-1 for x in S)
  if s>21:continue
  F=[]
  for n,t in FR:
   I=set.intersection(*(S[3*(p-1)+c]for c,p in enumerate(t)))
   for a in basis(sorted(I)):F.append((n,t,a))
  if rank(a for n,t,a in F)<2:continue
  if any(sum(any((a&u).bit_count()%2 for nn,t,a in F if nn==n)for n in range(1,8))<6 for u in range(1,4)):continue
  tests+=1;r=calc(F,2)
  if r[3]==r[2] and r[4]==2:
   stat[r[5]]+=1
   if best is None or r[5]<best[0]:best=(r[5],r,F)
   if r[5]<20:print('COUNTER',best);break
 print('glued',z+1,'tests',tests,'valid',sorted(stat.items()),'best',best)

if __name__=="__main__":glues(30000)
