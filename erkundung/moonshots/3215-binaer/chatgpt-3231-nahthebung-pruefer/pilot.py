import json,itertools,random,time,collections
from pathlib import Path
def bits(a):
 return sum(int(x)<<i for i,x in enumerate(itertools.chain.from_iterable(a)))
def bititer(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x^=z
def load(i):
 return [(bits(t['u']),bits(t['v']),bits(t['w'])) for t in json.load(open(f's{i}.json'))]
def prod(a,b,w):
 return sum(b<<(i*w) for i in bititer(a))
def insert(B,v,c=0):
 while v:
  i=v.bit_length()-1
  if i not in B:B[i]=(v,c);return None
  x,y=B[i];v^=x;c^=y
 return c
def basis(vs):
 B={}
 for v in vs:insert(B,v)
 return [v for v,c in B.values()]
def kernel(vs):
 B={};K=[]
 for i,v in enumerate(vs):
  c=insert(B,v,1<<i)
  if c is not None:K.append(c)
 return K
def comb(xs,c):
 v=0
 for i in bititer(c):v^=xs[i]
 return v
def targets(m):
 return [sum(1<<((2*i+k)*2*m+k*m+j) for k in range(2)) for i in range(3) for j in range(m)]
def encode(ts,m):
 return [prod(a,b,2*m) for a,b,c in ts]
def test(ts,m):
 P=encode(ts,m);out=[0]*(3*m)
 for p,(_,_,c) in zip(P,ts):
  for i in bititer(c):out[i]^=p
 assert out==targets(m)
def cut(b, m, j):
 def one(x):return (x&((1<<j)-1))|((x>>(j+1))<<j)
 return one(b&((1<<m)-1))|(one(b>>m)<<(m-1))
def replace(b,m,slots):
 return sum(1<<(slots[i%m]+(i//m)*31) for i in bititer(b))
def glued(a,b,j,k):
 # map shared coordinate to 0; private coordinates disjoint
 A=[0 if i==j else 1+i-(i>j) for i in range(16)]
 B=[0 if i==k else 16+i-(i>k) for i in range(16)]
 return basis([prod(x,replace(y,16,A),62) for x,y,z in a]+[prod(x,replace(y,16,B),62) for x,y,z in b])
def ownrank(P):
 w=62;mask=(1<<w)-1;R={}
 for a in range(1,64):
  i=(a&-a).bit_length()-1
  def co(p):
   b=(p>>(i*w))&mask
   return p^prod(a,b,w)
  K=kernel([co(p) for p in P])
  if K:R[a]=K
 return R
def coordinates(P,vs):
 B={}
 for i,p in enumerate(P):assert insert(B,p,1<<i) is None
 out=[]
 for p in vs:
  v=0
  while p:
   i=p.bit_length()-1
   assert i in B
   q,c=B[i];p^=q;v^=c
  out.append(v)
 return out
def orthbasis(cs,n):
 B={}
 for c in cs:insert(B,c)
 vs=[]
 for i in range(n):
  if i not in B:
   v=1<<i
   for j,(b,_) in sorted(B.items()):
    if (v&b).bit_count()%2:v^=1<<j
   vs.append(v)
 return vs
def dot(x,y):return (x&y).bit_count()&1
def trial(R,f):
 B={}
 for S in R.values():
  x=next((x for x in S if dot(f,x)),0)
  for y in S:
   v=y^(x if dot(f,y) else 0)
   insert(B,v)
 return B
def solve(P,R,f,fn):
 # reconstruct basis factors from rank-one spaces in hyperplane
 B={};terms=[]
 for a,S in R.items():
  x=next((x for x in S if dot(f,x)),0)
  for y in S:
   v=y^(x if dot(f,y) else 0)
   if v and insert(B,v,1<<len(terms)) is None:
    p=comb(P,v);b=(p>>(((a&-a).bit_length()-1)*62))&((1<<62)-1)
    assert p==prod(a,b,62);terms.append([a,b,0])
 for i,p in enumerate(coordinates(P,targets(31))):
  v=0
  while p:
   j=p.bit_length()-1
   if j not in B:return False
   q,c=B[j];p^=q;v^=c
  for j in bititer(v):terms[j][2]^=1<<i
 test(terms,31)
 json.dump(terms,open(fn,'w'));print("FOUND",len(terms),fn,flush=True)
 return True
if __name__=='__main__':
 random.seed(731)
 ss={i:load(i) for i in [0,2,3,4,5]}
 best={}
 for i,S in ss.items():
  test(S,16)
  best[i]=[j for j in range(16) if len(basis(prod(a,cut(b,16,j),30) for a,b,c in S))==75]
  print("seed",i,"best cuts",best[i],flush=True)
 # enumerate all same-input coordinate pairs (incl distinct copies) plus first best of each cross input
 for i in ss:
  for j in best[i]:
   for k in ss:
    if k<i or (k!=i and j!=best[i][0]):continue
    for l in (best[k] if k==i else best[k][:1]):
     if k==i and l<j:continue
     P=glued(ss[i],ss[k],j,l);T=coordinates(P,targets(31));R=ownrank(P)
     print("pair",i,j,k,l,"P",len(P),"Rsum",sum(map(len,R.values())),"Rtypes",len(R),flush=True)
     if len(P)<=153:
      if solve(P,R,0,'hit.json'):raise SystemExit
     F=orthbasis(T,len(P))
     # focus on all basis functionals and sums of 2 before random
     fs=F+[x^y for x,y in itertools.combinations(F,2)]+[comb(F,random.getrandbits(len(F))) for _ in range(1000)]
     mx=-1;hist=collections.Counter()
     # smaller span may contain full target even if codim >1; check only ranks close
     for f in fs:
      B=trial(R,f);r=len(B);hist[r]+=1
      if r>mx:mx=r
      if r==len(P)-1 or all(insert(dict(B),t) is not None for t in T):
       if r<=153 and solve(P,R,f,'hit.json'):raise SystemExit
     print(" ranks",sorted(hist.items()),flush=True)
