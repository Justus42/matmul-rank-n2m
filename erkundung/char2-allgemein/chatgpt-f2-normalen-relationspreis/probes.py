"""Independent witness reconstruction and deliberate weakened-condition tests."""
from collections import Counter
from itertools import product,combinations
import closure as c
import glue
import pureglue as pure
import random_low
import normal

def rank_explicit(vs):
 R={0}
 for x in vs:
  if x not in R:R|={v^x for v in R}
 return len(R).bit_length()-1

def general_witness():
 d=(1,1,1,0,1,1,2);P,Q=1,2;c1=c2=0
 sol=c.solve(d,P,Q,c1,c2,Counter())
 assert sol
 chosen,(L,ma,ev)=sol
 D=sum(d);X=[x for x in range(1<<D) if not any(c.dot(x,l) for l in L)]
 masks=[];u=[0]*4;um=[0]*4;off=0
 for n,i in chosen:
  dd=d[n-1];t=c.units(n,dd,P,Q,c1,c2)[i]
  masks.append((n,((1<<dd)-1)<<off,off))
  for j in range(4):u[j]|=t[5][j]<<off;um[j]|=t[6][j]<<off
  off+=dd
 U=[next(x for x in X if x&m==v) for m,v in zip(um,u)]
 def contract(p,q,x,y,n,m):
  a,b=c.dot(p,n),c.dot(q,n)
  return (a*x&m,b*y&m,(a^b)*(x^y)&m)
 def output(p,q,x,y):
  return sum((c.dot(q,n)*(x^y)&m) for n,m,_ in masks)
 def left(cc,p):return (0,p) if cc==0 else (p,0) if cc==1 else (p,p)
 ref=[(*left(c1,P),U[0],U[1]),(*left(c2,Q),U[2],U[3])]
 valid=set();V=[]
 for j,(p,q,t) in enumerate(c.KEYS):
  candidates=[]
  for x,y in product(X,repeat=2):
   good=True
   for n,m,_ in masks:
    want=[0]*3
    for i,Y in enumerate(ref):
     if t>>i&1:want=[a^b for a,b in zip(want,contract(*Y,n,m))]
    if tuple(want)!=contract(p,q,x,y,n,m):good=False;break
   if good:
    r=output(p,q,x,y)
    for i,Y in enumerate(ref):
     if t>>i&1:r^=output(*Y)
    candidates.append(r)
  if candidates:
   assert len(set(candidates))==1
   assert ma>>j&1 and candidates[0]==ev[j]
   valid.add(j);V.append(candidates[0])
 assert valid==set(c.inds(ma))
 target=[sum((c.dot(a,n)*x&m)for n,m,_ in masks)for a in c.P for x in X]
 assert c.rank(V)==c.rank(target)==6 and rank_explicit(V)==6 and c.rank(V+target)==6
 assert c.core_dimension(L,[m for n,m,o in masks])==3
 print('counterprobe arbitrary core: sum=7', 'relation',L,'Xdim',len(X).bit_length()-1,'rights',U,'keys',len(valid),'output rank',rank_explicit(V),'core=3')

def low_model():
 t=[(6,7),(5,3),(4,1),(5,2),(2,3),(1,2),(7,5),(7,3),(6,2)]
 C=[[],[296,146],[]]
 S=[(p,sum(1<<i for i,(pp,q) in enumerate(t) if pp==p)) for p in sorted({p for p,q in t})]
 K=[sum(normal.cval(i,cc) for i in range(len(t)) if w>>i&1) for cc in range(3) for w in C[cc]]
 K += [sum(normal.cval(i,0) for i,(p,q) in enumerate(t) if p>>j&1) for j in range(3)]
 assert random_low.check(t,K,C,S)
 ds=normal.local(t,K)
 assert sum(ds)==3
 good=bad=0;found=None
 for Z in c.P:
  d=tuple(x+int(not c.dot(n,Z))for n,x in enumerate(ds,1))
  for P,Q in combinations(c.P,2):
   if not normal.good(d,P,Q):continue
   for c1,c2 in product(range(3),repeat=2):
    if glue.solve(d,Z,P,Q,c1,c2)[0]:good+=1;found=(d,Z,P,Q,c1,c2)
    if pure.solve(d,Z,P,Q,c1,c2)[0]:bad+=1
 assert good and not bad
 print('counterprobe low inactive model: actual old conditions, dimensions',ds,'normal-only surviving signatures',good,'with pure zero',bad,'example',found)

def minor():
 # random affine matrices with up to 7 parameters, <=4 rows and <=6 columns
 from random import Random
 from itertools import combinations
 R=Random(513002)
 N=0;W=0
 for i in range(400):
  d=R.randint(1,7);r=R.randint(1,4);s=R.randint(r,6)
  M=[[R.randrange(1<<r) for _ in range(s)] for _ in range(d+1)]
  def mr(u):
   v=M[0].copy()
   for j in range(d):
    if u>>j&1:v=[a^b for a,b in zip(v,M[j+1])]
   return rank_explicit(v)
  V=[mr(u) for u in range(1<<d)]
  for k in range(1,r+1):
   full=any(x>=k for x in V);sparse=any(x>=k and u.bit_count()<=k for u,x in enumerate(V))
   assert full==sparse
   N+=1;W+=full
 # sharpness diagonal matrix diag(x1,...,xj), no witness of weight <j
 for j in range(1,8):
  assert all((u.bit_count()>=j)==(u==(1<<j)-1) for u in range(1<<j))
 print('sparse minor',N,'comparisons',W,'positive; diagonal sharpness j=1..7')
if __name__=='__main__':
 general_witness();low_model();minor()
