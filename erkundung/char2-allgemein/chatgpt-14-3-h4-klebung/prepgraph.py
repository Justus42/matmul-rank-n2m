import json
from pathlib import Path
src=Path('input')
out=[]
for fn in ('fixed-orbit0.in','fixed-orbit1.in'):
 t=iter(map(int,(src/fn).read_text().split()))
 while True:
  try:i=next(t)
  except StopIteration:break
  k,n=next(t),next(t);beta=[next(t)for _ in range(3)];w=[next(t)for _ in range(3)]
  U=[next(t)for _ in range(13)];rb=[next(t)for _ in range(84)]
  W=[[next(t)for _ in range(next(t))]for _ in range(next(t))]
  BR=[]
  for _ in range(next(t)):
   c=next(t);row=[[next(t)for _ in range(3)]for _ in range(7)];BR.append([c,row])
  keys=[[next(t)for _ in range(8)]for _ in range(n)]
  pats=[]
  for _ in range(next(t)):
   g,t0,s=next(t),next(t),next(t)
   pats.append([g,t0,s]+[next(t)for _ in range(s if s>=0 else 2)])
  out.append([i,k,n,beta,w,BR,keys,pats])
with open('graphs.jsonl','w') as f:
 for x in sorted(out):print(json.dumps(x,separators=(',',':')),file=f)
# lower pure image spaces from BR rows, no raw lifts taken.
def basis(a):
 b=[]
 for x in a:
  for v in b:x=min(x,x^v)
  if x:b.append(x);b.sort(reverse=True)
 return b
def tn(p,v):return sum(v<<(5*j)for j in range(3)if p>>j&1)
def par(x):return x.bit_count()%2
def extract(x,p):
 n=(x>>(5*((p&-p).bit_length()-1)))&31
 assert tn(p,n)==x
 return n
with open('demands.txt','w')as f:
 for i,k,n,beta,w,BR,keys,pats in sorted(out):
  if n!=8 or beta!=[6,7,10]:continue
  # all subset sums of relation basis at each color and p with label 0
  dem=[]
  for c in range(3):
   for p in range(1,8):
    R=[x[p-1][1:]for c0,x in BR if c0==c]
    # collect image vectors with zero label
    V={(0,0)}
    for x,t in R:V|={(u^x,v^t)for u,v in V}
    L=basis(extract(x,p)for x,t in V if t==0)
    if c==2 and p==4:
     # retain only label-zero pure vectors with eta=0, even when a slot is present
     vals={0}
     for a in L:vals|={x^a for x in vals}
     L=basis(x for x in vals if not par(x&3))
    assert all(not par(x&3) for x in L)
    # M coded by basis 3,4,8,16
    dem.extend([7*c+p-1,x>>1]for x in L)
  print(i,len(dem),*(v for a in dem for v in a),file=f)
  print(i,len(dem),dem)
