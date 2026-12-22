from pathlib import Path
import json
from itertools import permutations
from collections import defaultdict, Counter
P=Path(__file__).resolve().parent
models=[json.loads(l) for l in (P/'models.jsonl').read_text().splitlines()]
rows=[json.loads(l) for l in (P/'rows.jsonl').read_text().splitlines()]
configs=json.load(open(P/'configs.json'))
allowed=defaultdict(list)
for rowid,row in enumerate(rows):
 for sigid,(r,B,W,ps) in enumerate(row['width_signatures']):
  for n,a in enumerate(ps):
   perm,i=a[:3],a[3];rr=tuple(r[c] for c in perm)
   allowed[(i,row['kappa0'],*rr)].append((rowid,sigid,n))
# Normalize using P,Q fixed, U ->4 and optionally swap visible colors.
# Every object used in the quotient is transformed, not only the rank tuple.
out=defaultdict(set)
for i,kap,r0,r1,r2,fl,KK,p0,p1,d2 in configs:
 hits=allowed.get((i,kap,r0,r1,r2),[])
 if not hits:continue
 # ensure actual row ranks meet the pure flag condition
 if any(r==b and f for r,b,f in zip([r0,r1,r2],[8,8,6],fl)):continue
 # single role U identified at the visible colour with one carrier, and U fixed
 car=[]
 for c in range(2):
  rs=models[i][15][c][2];car.append([a for a,z in rs if z.bit_count()==1])
 c0=0 if len(car[0])==1 else 1
 U=car[c0][0];assert U&4
 def mp(x):return x^(U^4) if x&4 else x
 def arr(d):
  out=[0]*8
  for x in range(8):out[mp(x)]=d[x]
  return tuple(out)
 ds=[p0[0],p1[0],d2];nz=[p0[1],p1[1]]
 if c0==1:ds[0],ds[1]=ds[1],ds[0];nz[0],nz[1]=nz[1],nz[0]
 dd=tuple(arr(x) for x in ds);nn=tuple(tuple(sorted((mp(p),z) for p,z in x)) for x in nz)
 assert [p for p,z in nn[0]]==[4] and [p for p,z in nn[1]]==[5,6]
 # verify key geometry under swap, not dependent on hand-picked orbit
 K=[]
 for p,q,k,x,y in KK:
  if c0==1:p,q=q,p;x,y=y,x;k=(k&4)|((k&1)<<1)|((k>>1)&1)
  K.append((mp(p),mp(q),k,x,y))
 K=tuple(sorted(K))
 fl=tuple(fl[c] for c in ([0,1,2] if c0==0 else [1,0,2]))
 # exact projection right quotient dimension
 for rowid,sigid,n in hits:
  k=13-rows[rowid]['j'];key=(k,dd,nn,K,fl)
  out[key].add((rowid,sigid,n))
print('config normalized',len(out),'by k',Counter(k[0] for k in out))
with open(P/'projections.txt','w') as f,open(P/'projectionmap.jsonl','w') as g:
 for i,(key,hits) in enumerate(sorted(out.items())):
  k,dd,nn,K,fl=key
  print(i,k,*fl,*sum((list(x) for x in dd),[]),*sum(([p,z] for c in nn for p,z in c),[]),len(K),*sum((list(z) for z in K),[]),file=f)
  print(json.dumps(sorted(hits),separators=(',',':')),file=g)

# Independent symmetry check on the high-capacity image forms.
def span(xs):
 a=[0]
 for x in xs:
  if x not in a:a += [y^x for y in a]
 return frozenset(a)
forms=set();ids=[0,1,2,3,24,28,32,36]
for l in (P/'first.txt').read_text().splitlines():
 if not l.startswith('witness '):continue
 a=l.split();i=int(a[1]);d=int(a[2])
 if i not in ids:continue
 Z=list(map(int,a[4:4+d]));car=[[u for u,z in models[i][15][c][2] if z.bit_count()==1] for c in range(2)]
 cs=0 if len(car[0])==1 else 1;U=car[cs][0]
 def mp(x):return x^(U^4) if x&4 else x
 def f(z):
  x=mp(z&7);y=mp(z>>3)
  if cs:x,y=y,x
  return x|(y<<3)
 forms.add((d,span(f(z) for z in Z)))
assert forms=={(4,span([4,8,16,32])),(3,span([4,24,40]))}
print('high-capacity split shape orbits:',[(d,sorted(z)) for d,z in sorted(forms,key=lambda z:z[0])])
