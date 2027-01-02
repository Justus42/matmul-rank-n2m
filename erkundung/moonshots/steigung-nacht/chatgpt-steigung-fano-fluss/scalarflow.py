from flow import *
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def test(F):
 O=len(F);E2=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j))for j,(n,t)in enumerate(F)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x in E2 if p==P and c==C])for P in range(1,8)for C in range(3)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));D2=[ten(p,q(x),m)for j,c,p,x in E2];C2=[ten(t[0],q(1<<(2*j+1)),m)for j,(n,t) in enumerate(F)];return rank(D2+[XOR(C2)])-rank(D2),rank(D2+C2)-rank(D2),m,rank(D2),O
P=list(itertools.permutations(range(3)))
def saturated(F):
 O=len(F);E2=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j))for j,(n,t)in enumerate(F)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x in E2 if p==P and c==C])for P in range(1,8)for C in range(3)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));D=basis([ten(p,q(x),m)for j,c,p,x in E2]);
 def red(x,B):
  for b in sorted(B,reverse=True):
   if x>>(b.bit_length()-1)&1:x^=b
  return x
 X={p:Bker([red(ten(p,1<<i,m),D)for i in range(m)])for p in range(1,8)};CL=[]
 for n in range(1,8):
  p,r,s=[p for p in range(1,8)if not (p&n).bit_count()%2];a,b,c=[X[v]for v in [p,r,s]]
  for h in Bker(a+b+c):CL.append(ten(p,Blin(b,(h>>len(a))&((1<<len(b))-1)),m))
 return rank(D+CL)-len(D),3*m-len(D)
def run(ns,limit=11):
 L=[tuple(p-1 for p in range(1,8)if not (p&n).bit_count()%2)for n in ns];cache={};stats=Counter();ex={};sat=Counter()
 for sc in itertools.product(range(1,8),repeat=7):
  b=sum(x.bit_count()for x in sc)
  if b>limit:continue
  counts=[[0]*3 for _ in range(7)];ok=True;F=[]
  for n,l in zip(ns,L):
   A=[a for a in P if all(sc[p]>>c&1 for p,c in zip(l,a))]
   if not A:ok=False;break
   for a in A:F.append((n,tuple(l[a.index(c)]+1 for c in range(3))))
   for j,p in enumerate(l):
    for c in set(a[j]for a in A):counts[p][c]+=1
  if ok and all(counts[p][c]>=2 for p in range(7)for c in range(3)if sc[p]>>c&1):
   r=test(F);stats[b,r[0],r[1]==r[-1]]+=1;ex.setdefault((b,r[0],r[1]==r[-1]),(sc,r))
   if r[0] and r[1]==r[-1]:sat[b,saturated(F)]+=1
 print('scalar',len(ns),sorted(stats.items()),ex);print('saturated class rank / target',sorted(sat.items()))
if __name__=='__main__':
 run(tuple(range(1,7)),12);run(tuple(range(1,8)),12)
