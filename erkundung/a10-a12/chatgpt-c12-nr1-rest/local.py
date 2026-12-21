from itertools import product,combinations
def par(x):return x.bit_count()%2
def cross(a,b):return (((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1)) | (((a&1)*(b>>2&1)^(a>>2&1)*(b&1))<<1) | (((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2))
def det(a,b,c):return par(cross(a,b)&c)
def span(xs):
 s={0}
 for x in xs:s|={x^y for y in s}
 return frozenset(s)
spaces={frozenset({0})}
for _ in range(4):spaces|={span([*s,v]) for s in spaces for v in range(16)}
assert len(spaces)==67
def poly_det(a,b,c):
 v=0
 for i,j,k in product(range(2),repeat=3):
  v^=det(a[i],b[j],c[k])<<(i+j+k)
 return v
def rank3(pts):
 pts=set(pts)
 return any(poly_det(*t) for t in combinations(pts,3))
def gen(sep, colors):
 ps=(1,2 if sep else 1)
 vec=[]
 for p in ps:
  a,b,*_= [x for x in range(1,8) if not par(x&p)]
  vec.append((0,a,b,a^b))
 v=lambda d:(vec[0][d&3],vec[1][d>>2])
 cols=[]
 for a,b in product(range(1,8),repeat=2):
  if a==b:continue
  im={(cross(a,e),cross(b,e)) for e in range(8)}
  for l1,l2 in product(*colors):
   if l1==l2==0:continue
   def pair(d):
    x,y=v(d)
    return ((x if l1&1 else 0)^(y if l2&1 else 0),
            (x if l1&2 else 0)^(y if l2&2 else 0))
   sub=frozenset(d for d in range(16) if pair(d) in im)
   cols.append((a,b,l1,l2,sub))
 duals=list(product(*[range(4) if len(c)==4 else range(2) for c in colors]))[1:]
 def full(D):
  good=[(a,b,l1,l2) for a,b,l1,l2,K in cols if D<=K]
  for T in duals:
   a=[(p,0) for t,p in zip(T,ps) if t]
   for A,B,l1,l2 in good:
    b=[]
    for f,l,c in zip(T,(l1,l2),colors):
     b.append(par(f&l) if len(c)==4 else int(bool(f and l)))
    if b[0]^b[1]:a.append((A,B))
   if not rank3(a):return False
  return True
 def indep(D):
  for a,b in combinations(D,2):
   x,y=v(a); X,Y=v(b)
   if cross(x,y) or cross(X,Y) or cross(x,Y)^cross(X,y):return True
  return any(cross(*v(d)) for d in D)
 return {k:[sorted(D) for D in spaces if len(D)==2**k and indep(D) and full(D)] for k in range(1,5)}
for name,co in [('ss',((0,1),(0,2))),('ts',(range(4),(0,1))),('tt',(range(4),range(4)))]:
 for sep in (0,1):
  r=gen(sep,co)
  print(name,sep,{k:len(v) for k,v in r.items()},'higher', {k:v for k,v in r.items() if k>=2 and v})

