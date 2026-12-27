import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indbase import *
# independent direct enumeration for small case, and false quotient control.
T=(81,1024,16544)
L={a:local(a,T) for a in range(1,64)}
R=[1,0,0,0,1,2,1,2,0,0,0,0,0,0,2,0,0,0] # primitive R evaluated at v=2 in F256
def vectors(bs):
 out=[0]
 for b in bs:out += [x^b for x in out]
 return out
OM=[]
for a,bs in L.items():
 if cross(a&7,a>>3):
  for b in vectors(bs)[1:]:
   q=xi(a,b,R,8)
   if q in (0,1):OM.append((prod(a,b),eps(a,b),q))
assert len(OM)==630
goals=[target(p,y) for p in range(3) for y in ker(T,18)]
def emb(p,x):return reduce(xor,(x<<(6*i) for i in range(3) if p>>i&1),0)
def pure(p,x):return prod(p,emb(p,x)<<18)^prod(p<<3,emb(p,x))
def colpair(p,x,c):
 b=emb(p,x);a= [p,p,p<<3][c];b= [b<<18,b|(b<<18),b|(b<<18)][c]
 return prod(a,b),eps(a,b)
def cutdata(i):
 spec,out=cutspaces(T,L,Path('input-cuts.txt').read_text().splitlines()[i-1]);labs={};Y={};E={}
 for p,(bs,ys) in enumerate(out,1):
  labs[p]=bs;Y[p]=[];E[p]=[]
  for b in vectors(ys):
   for c in (1,2,3):
    a=(p if c&1 else 0)^((p<<3) if c&2 else 0)
    Y[p].append(prod(a,b));E[p].append(eps(a,b))
 ps=sorted((p for p in range(1,8) if not spec>>p&1),key=lambda p:(len(labs[p]),p))
 return labs,Y,E,ps
def decomposition(d):
 # enumerate all subspaces by all ordered bases, not the C++ incremental subspace generation
 from itertools import product, permutations
 V=range(1,1<<d); seen=set()
 for b in permutations(V,d):
  if len(span(b))!=d:continue
  for cols in product(range(3),repeat=d):
   sub=[[],[],[]]
   for x,c in zip(b,cols):sub[c].append(x)
   tup=tuple(tuple(sorted(vectors(s))) for s in sub)
   if tup not in seen:
    seen.add(tup)
    yield sub
def check(Y,E,alter=False):
 ey=span(E);base=span(Y);groups={}
 for p,e,x in OM:
  s=x if alter else (red(e,ey)<<1)|x
  if s:groups.setdefault(s,[]).append(p)
  else:base=span(list(base.values())+[p])
 gv=list(span([red(g,base) for g in goals]).values())
 G={s:list(span([red(p,base)|(1<<216) for p in pp]).values()) for s,pp in groups.items()}
 keys=sorted(G)
 for i,a in enumerate(keys):
  if not a&1:continue
  rows=G[a]
  if len(rows)>=len(gv) and all(red(g,span(rows))==0 for g in gv):return True
 return False
def run(i,alter=False):
 labs,Y,E,ps=cutdata(i);p=ps[0];bs=labs[p];vec=vectors(bs)
 Y0=[pure(q,x) for q,L in labs.items() for x in L];E0=[]
 for q in range(1,8):
  if q!=p:Y0+=Y[q];E0+=E[q]
 count=pos=0
 for D in decomposition(len(bs)):
  yy=list(Y0);ee=list(E0)
  for c,B in enumerate(D):
   for j in B:
    a,b=colpair(p,vec[j],c);yy.append(a);ee.append(b)
  count+=1
  if check(yy,ee,alter):pos+=1
  if alter and pos:break
 return p,count,pos
# case 9 smallest point has dim2, not special: direct full independent test
print('OM terms',len(OM))
x=run(9);print('case9 exact',x)
assert x[2]==0
x=run(9,True);print('wrong quotient control',x);assert x[2]>0
# count independent local decompositions
for d in (1,2,3):
 n=sum(1 for _ in decomposition(d));print('independent decomposition count',d,n);assert n==[1,3,21,339][d]
