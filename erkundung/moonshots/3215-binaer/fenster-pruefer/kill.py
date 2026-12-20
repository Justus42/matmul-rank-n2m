from realize import *
def quotient(B):
 B=sorted(basis(B),reverse=True)
 def f(v):
  for z in B:
   if v>>(z.bit_length()-1)&1:v^=z
  return v
 return f
def test(F,G,Y,S,cache):
 E,used=permitted(F,S,Y,cache)
 active=[i for i,z in enumerate(Y) if z]
 cuts=set()
 for side in [0,1]:
  for i in active:
   cuts.add((side,tuple(sorted(basis(E[i][side])))))
  for i,j in itertools.combinations(active,2):
   cuts.add((side,tuple(sorted(basis(E[i][side]+E[j][side])))))
 coord=directions(F)
 base=cache.get('base')
 if base is None:base=[None]
 for z in (range(1,32) if len(base)==1 else []):
  M=[0]*30
  for u,v,w in G:
   if (z&coord[u]).bit_count()%2:
    for j in bits(v):M[j]^=w
  base.append(M)
 cache['base']=base
 if 'BT' not in cache:cache['BT']=[None]+[trans(a,45) for a in base[1:]]
 BT=cache['BT']
 mask={tuple(Z):sum(1<<i for i in active if any((z&coord[F[i]]).bit_count()%2 for z in Z)) for k in range(1,6) for Z in DD[k]}
 am=sum(1<<i for i in active)
 favored=cache.setdefault('favored',set())
 cuts|=favored
 for side,B in sorted(cuts,key=lambda x:(x not in favored,len(x[1]),x)):
  Q=quotient(B)
  H=sum(1<<i for i in active if any(Q(v) for v in E[i][side]))
  if H==am:continue
  # Rows of the new matrix (output cut), or columns (input cut).
  key=('projected',side,B)
  if key not in cache:
   raw=BT if side==0 else base
   cache[key]=([None]*32,[None]*32)
  A,rr=cache[key]
  raw=BT if side==0 else base
  for z in range(1,32):
   Z=(z,)
   if A[z] is None:A[z]=[Q(x) for x in raw[z]];rr[z]=len(basis(A[z]))
   nn=sum(Y[i] for i in bits(mask[Z]&H))
   if rr[z]>nn:favored.add((side,B));return ["scalar",side,B,Z,nn,rr[z]]
  for k in range(2,6):
   for Z in DD[k]:
    nn=sum(Y[i] for i in bits(mask[Z]&H))
    if sum(rr[z] for z in Z)>(1<<(k-1))*nn:favored.add((side,B));return ["slice-sum",side,B,Z,nn]
  for k in range(2,6):
   for Z in DD[k]:
    nn=sum(Y[i] for i in bits(mask[Z]&H))
    if len(basis(x for z in Z for x in A[z]))>nn:favored.add((side,B));return ["flat",side,B,Z,nn]
  if '--koszul' in sys.argv:
   for k in (3,4,5):
    for Z in DD[k]:
     nn=sum(Y[i] for i in bits(mask[Z]&H))
     r,c=koszul([trans(A[z],30) if side==0 else A[z] for z in basis(Z)],k,(k-1)//2)
     if r>c*nn:favored.add((side,B));return ["Koszul",side,B,Z,nn,r,c]
 return None
if __name__=="__main__":
 for name,p,l,d,F,s,G,Y in windows():
  if any(not x.startswith('--') for x in sys.argv[1:]) and name not in sys.argv[1:]:continue
  rf=Path(name+'.real')
  if not rf.exists():continue
  R=json.loads(rf.read_text());ys=[list(map(int,l.split())) for l in Path(name+'.txt.sol').read_text().splitlines()]
  if len(R)!=len(ys):continue
  ids=[i for i,x in enumerate(R) if x[0]=='linear-only']
  if not ids:continue
  S=system(F,G);cache={};out=[]
  for i in ids:
   w=test(F,G,ys[i],S,cache);out.append((i,w));print(name,i,w,flush=True)
   json.dump(out,open(name+'.kill','w'))
  json.dump(out,open(name+'.kill','w'))
