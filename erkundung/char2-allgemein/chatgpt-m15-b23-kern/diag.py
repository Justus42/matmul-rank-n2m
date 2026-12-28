from itertools import product,combinations_with_replacement
from collections import Counter
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
def bits(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x^=z
def rk(xs):return len(basis(xs))
def basis(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return d
def red(x,d):
 for k in sorted(d,reverse=True):
  if x>>k&1:x^=d[k]
 return x
def canonical(xs):
 d=basis(xs)
 for k in sorted(d):
  for j in sorted(d):
   if j>k and d[j]>>k&1:d[j]^=d[k]
 return tuple(d[i] for i in sorted(d))
def span(B):
 R=[0]
 for x in B:R += [y^x for y in R]
 return R
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
 return z
def poly(e):
 q=1
 for x,count in zip((1,2,3),e):
  for _ in range(count):q=mul(q,x)
 return q
def col(a,i):return (a>>i&1)|((a>>(3+i)&1)<<1)
def allowed(a,b,c):
 L=[col(a,i) for i in range(3)];R=[mul(c[i],col(b,i)) for i in range(3)]
 return all(mul(L[i],R[j])==mul(L[j],R[i]) for i,j in [(0,1),(0,2),(1,2)])
def rank2(a):return a&7 and a>>3 and (a&7)!=(a>>3)
def tp(a,b,n):return sum(b<<(n*i) for i in bits(a))
def pa(p,k):return (p if k&1 else 0)|((p<<3) if k&2 else 0)
def prod(a,b):return tp(a,b,6)
def sym(a,b):
 x,y=a&7,a>>3;r,s=b&7,b>>3
 return tp(x,r,3)|((tp(x,s,3)^tp(y,r,3))<<9)|(tp(y,s,3)<<18)
def esym(v):
 z=0
 for i in bits(v):z^=sym(1<<(i//6),1<<(i%6))
 return z
T=[prod(1<<i,1<<(j+3))^prod(1<<(i+3),1<<j) for i in range(3) for j in range(3)]
def cross(a,b):
 return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((a>>((i+2)%3)&1)*(b>>((i+1)%3)&1)))<<i for i in range(3))
def gf(x):
 while x.bit_length()>4:x^=0b10011<<(x.bit_length()-5)
 return x
def fm(a,b):return gf(mul(a,b))
def grank(A):
 d={}
 for v in A:
  v=list(v)
  while any(v):
   i=next(i for i,x in enumerate(v) if x)
   if i in d:
    a=v[i];v=[x^fm(a,y) for x,y in zip(v,d[i])]
   else:
    inv=next(x for x in range(1,16) if fm(v[i],x)==1)
    d[i]=[fm(inv,x) for x in v];break
 return len(d)
def yranks(blocks):
 # divide nonzero kappa on actual Y, triple repetitions do not change rank
 A=[]; B=[]
 for p,r,typ in blocks:
  w=[[col(r,i) if cross(p,1<<i)>>j&1 else 0 for i in range(3)] for j in range(3)]
  A+=w;B.append(sum(w,[]))
 # rank map D -> W_Y, and full row span on Y
 return grank(A),grank(B)
def yrankcheck(blocks,u,ell):
 s,l=yranks(blocks)
 return s>= (2 if u<=2 else 1) and l<=ell
def enumerate_spaces(sigs,u):
 # Include all spans <=u generated from actual signatures. Exact, no cap.
 sigs=set(sigs)-{0};R={()}
 for _ in range(u):
  R|={canonical((*B,x)) for B in R for x in sigs}
 return R
def test(C,u,eps,mut=False,permit=None, quiet=False):
 c=tuple(poly(x) for x in C)
 O=[(a,b,prod(a,b),sym(a,b)) for a in range(1,64) if rank2(a) for b in range(1,64) if allowed(a,b,c) and (permit is None or (a,b) in permit)]
 pure=[prod(pa(p,k),pa(p,h)) for p in (1,2,4) for k,h in product(range(1,4),repeat=2)]
 options=[]
 for p in (3,5,6,7):
  for r in range(1,64):
   if allowed(p,r,c):
    for k in (1,2,3):
     if permit is None or (pa(p,k),r) in permit:options.append((p,r,k))
    if permit is None or all((pa(p,k),r) in permit for k in (1,2,3)):options.append((p,r,0)) # triple: all three kappa, same projected right
 # a product with r=0 has zero projected space, omitted; rank filters count only nonzero Y.
 n=0;ok=0;pos=[];maxgoal=0; maxsig=0; space_count=0;goal_hist=Counter()
 # duplicates no improvement: combinations with replacement still used, total blocks <=eps.
 for e in range(eps+1):
  for bs in combinations_with_replacement(options,e):
   if not mut and not yrankcheck(bs,u,4-u):continue
   n+=1
   Y=basis(pure+[prod(pa(p,k),r) for p,r,typ in bs for k in ((1,2) if typ==0 else (typ,))])
   Ey=basis(esym(v) for v in Y.values())
   tab=[(v,red(s,Ey)) for a,b,v,s in O]
   # collapse Y-equivalent projected products
   tab=list(set((red(v,Y),s) for v,s in tab if red(v,Y)))
   sigs=set(s for v,s in tab)
   maxsig=max(maxsig,rk(sigs))
   spaces=[tuple(basis(sigs).values())] if mut else enumerate_spaces(sigs,u)
   space_count+=len(spaces)
   for Q in spaces:
    D=basis(Q)
    Z=basis(list(Y.values())+[v for v,s in tab if red(s,D)==0])
    goal=9-(rk(list(Z.values())+T)-len(Z))
    goal_hist[goal]+=1
    maxgoal=max(maxgoal,goal)
    if goal==9:
     ok+=1
     if len(pos)<2:pos.append((bs,Q))
 if not quiet:print('diag',C,'u',u,'blocks',n,'spaces',space_count,'maxsig',maxsig,'goal',maxgoal,'positive',ok, 'hist',sorted(goal_hist.items()))
 return pos,(n,space_count,maxgoal,ok)
if __name__=='__main__':
 path=Path(__file__).resolve().parent/'data'/'diag3-rest.jsonl'
 rows=[tuple(tuple(t) for t in json.loads(x)['exponents']) for x in path.read_text().splitlines()]
 assert len(rows)==31
 # reduce by permuting exterior axes and inner basis (permutes three binary linear factors)
 from itertools import permutations
 perms=list(permutations(range(3)))
 def canon(C):
  return min(tuple(tuple(C[i][j] for j in b) for i in a) for a,b in product(perms,repeat=2))
 groups=Counter(canon(C) for C in rows);print('orbits',sorted(groups.items()))
 for C,sz in sorted(groups.items()):
  for u,e in ((1,3),(2,2),(3,1)):
   z=test(C,u,e)
   if z:print('positive examples',z)
 print('relaxed quotient control')
 for C in sorted(groups):test(C,3,1,True)
