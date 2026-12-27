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
 v=Path('input-cuts.txt').read_text().splitlines()[i-1].split()
 wpos=v.index('wp')+1;wps=list(map(int,v[wpos:wpos+7]));spec=next(p+1 for p,m in enumerate(wps) if m>1)
 pc,F,pol=map(int,v[-3:]);labs={}; Y={};E={}
 for p in range(1,8):
  rows=[reduce(xor,((t>>(6*j))&63 for j in range(3) if p>>j&1),0) for t in T]
  labs[p]=ker(rows+([F] if p==pc else []),6)
  cand=[b for b in vectors(L[p]) if w(p,b) in [k for k in range(8) if wps[p-1]>>k&1]]
  # independently use a polynomial representative; choose exactly the same normal form
  # as C++ local kernel elimination for special marked p; this matters for pol.
  ys,_=linlift(L[p],lambda b:min(w(p,b)^j for j in range(8) if wps[p-1]>>j&1))
  rep=next((x for x in ys if w(p,x)),0)
  if p==pc:
   def valid(b):
    h=w(p,b);x=b^(rep if h else 0);j=(p&-p).bit_length()-1
    s=((F&(x>>(6*j))).bit_count()%2)|(((F&(x>>(18+6*j))).bit_count()%2)<<1)
    return (s^(pol if h else 0))==0
   cand=[b for b in cand if valid(b)]
  Y[p]=[];E[p]=[]
  for b in cand:
   for c in (1,2,3):
    a=(p if c&1 else 0)^((p<<3) if c&2 else 0)
    Y[p].append(prod(a,b));E[p].append(eps(a,b))
 ps=sorted((p for p in range(1,8) if p!=spec),key=lambda p:(len(labs[p]),p))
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
  for b in [0]+keys:
   if b==a or (b&1 and b<a):continue
   S=[a] if not b else [a,b,a^b]
   if sum(len(G.get(v,[])) for v in S)<len(gv):continue
   rows=[]
   for j,s in enumerate(S,1):
    for p in G.get(s,[]):rows.append((p&((1<<216)-1))^((p>>216)*(j<<216)))
   B=span(rows)
   if all(red(g,B)==0 for g in gv):return True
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
print('case9 exact',run(9))
assert run(9)[2]==0
x=run(9,True);print('wrong quotient control',x);assert x[2]>0
# count independent local decompositions
for d in (1,2,3):
 n=sum(1 for _ in decomposition(d));print('independent decomposition count',d,n);assert n==[1,3,21,339][d]
