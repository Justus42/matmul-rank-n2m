import json,itertools,collections,sys
def pack(x): return sum(int(z)<<i for i,z in enumerate(itertools.chain.from_iterable(x)))
def read(p):
 return [tuple(pack(t[k]) for k in "uvw") for t in json.load(open(p))]
def bits(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x^=z
def verify(S,m):
 got=[[0]*(2*m) for _ in range(6)]
 for u,v,w in S:
  for i in bits(u):
   for j in bits(v): got[i][j]^=w
 assert all(got[2*a+b][m*c+j]==((1<<(a*m+j)) if b==c else 0)
 for a in range(3) for b in range(2) for c in range(2) for j in range(m))
def rows(x,n,m=16): return tuple((x>>(j*m))&((1<<m)-1) for j in range(n))
def ray(x,n):
 s=set(rows(x,n))-{0}
 return next(iter(s)) if len(s)==1 else 0
def rem(a,r):
 p=r&-r
 return a ^ (r if a&p else 0)
def proj(x,n,r):
 return sum(rem(a,r)<<(16*j) for j,a in enumerate(rows(x,n)))
def basis(xs):
 B={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i not in B: B[i]=x;break
   x^=B[i]
 return list(B.values())
def span(B):
 S=[0]
 for x in B:S += [y^x for y in S]
 return S
def compress(g,n=32):
 # rank factorization of sum v times transpose(w), keeping same u
 M=[0]*n
 for v,w in g:
  for i in bits(v):M[i]^=w
 B={}
 for i,x in enumerate(M):
  a=1<<i
  while x:
   j=x.bit_length()-1
   if j not in B:B[j]=[a,x];break
   B[j][0]^=a;x^=B[j][1]
 return list(map(tuple,B.values()))
def maps(d,lam):
 assert (d&lam).bit_count()%2
 p=(d&-d).bit_length()-1
 inds=[i for i in range(16) if i!=p]
 # quotient coordinates of e_i for i != pivot; choose input representatives in H
 E=[(1<<i) ^ (d if lam>>i&1 else 0) for i in inds]
 def vmap(v):return sum(((v&e).bit_count()&1)<<j for j,e in enumerate(E))
 def wmap(w):return sum(((rem(w,d)>>i)&1)<<j for j,i in enumerate(inds))
 def cv(v):return sum(vmap(a)<<(15*i) for i,a in enumerate(rows(v,2)))
 def cw(w):return sum(wmap(a)<<(15*i) for i,a in enumerate(rows(w,3)))
 return cv,cw
def induced(S,l,d):
 cv,cw=maps(d,l)
 return [(u,cv(v),cw(w)) for u,v,w in S]
def comp(S,mode):
 G=collections.defaultdict(list)
 x,y=[i for i in range(3) if i!=mode]
 for t in S:
  if all(t):G[t[mode]].append((t[x],t[y]))
 out=[]
 for k,g in G.items():
  for a,b in compress(g,max(v.bit_length() for v,w in g)):
   t=[0,0,0];t[mode],t[x],t[y]=k,a,b;out.append(tuple(t))
 return out
def go(path):
 S=read(path); assert len(S)==79 and all(all(t) for t in S);verify(S,16)
 print(path,"input verified",flush=True)
 G=collections.defaultdict(list)
 for u,v,w in S:G[u].append((v,w))
 assert sum(len(compress(g)) for g in G.values())==79
 print("fibre sizes",sorted(map(len,G.values())),flush=True)
 L=set();D=set();vl=set();wd=set()
 for u,v,w in S:
  if (l:=ray(v,2)):vl.add(l)
  if (d:=ray(w,3)):wd.add(d)
 for g in G.values():
  for col,n,U in ((0,2,L),(1,3,D)):
   B=basis(vw[col] for vw in g)
   U.update(r for z in span(B) if (r:=ray(z,n)))
 la,da=min(set(range(1,65536))-L),min(set(range(1,65536))-D)
 print("special",len(L),len(D),"raw",len(vl),len(wd),flush=True)
 def compatible(l,d):
  if l==la:
   if d==da:return next((i,j) for i in range(1,10) if i not in L for j in range(1,100) if j not in D and (i&j).bit_count()%2)
   return next((i,d) for i in range(1,65536) if i not in L and (i&d).bit_count()%2)
  if d==da:return next((l,j) for j in range(1,65536) if j not in D and (j&l).bit_count()%2)
  return (l,d) if (l&d).bit_count()%2 else None
 raw=80;best=80;allbest=[];near=[];h=collections.Counter()
 # Representatives for the same linear relation kernels in each fibre
 ps={l:[[(proj(v,2,l),w) for v,w in g] for g in G.values()] for l in L|{la}}
 for d in sorted(D|{da}):
  W={w:proj(w,3,d) for u,v,w in S}
  for l,F in ps.items():
   pair=compatible(l,d)
   if not pair:continue
   rr=sum(v!=0 and W[w]!=0 for g in F for v,w in g)
   raw=min(raw,rr)
   cc=sum(len(compress([(v,W[w]) for v,w in g])) for g in F)
   h[cc]+=1
   if cc<best:best=cc;allbest=[]
   if cc==best:allbest.append(pair)
   if cc<=76: near.append((*pair,cc))
 print("raw minimum",raw,"U minimum",best,"number of representative best cuts",len(allbest),"best samples",allbest[:8],flush=True)
 print("reps distribution",sorted(h.items()),flush=True)
 json.dump(dict(best=allbest,near=near,raw=raw,m=best,L=sorted(L),D=sorted(D)),open(path+".cuts","w"))
 for l,d in allbest[:1]:
  P=induced(S,l,d);verify(P,15)
  P=comp(P,0);verify(P,15);assert len(P)==best
  json.dump(P,open(path+".best","w"))
if __name__=="__main__":
 for p in sys.argv[1:]:go(p)

