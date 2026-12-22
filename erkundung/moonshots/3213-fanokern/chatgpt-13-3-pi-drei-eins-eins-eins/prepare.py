from itertools import product
from pathlib import Path
import json
from collections import defaultdict, Counter
P=Path(__file__).resolve().parent
def canon(vs):
 b={}
 for x in vs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:
    for j in list(b):
     if b[j]>>i&1:b[j]^=x
    b[i]=x;break
 return tuple(b[i] for i in sorted(b))
def wedge(a,b):
 return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2)
def det(a,b,c):return (a&wedge(b,c)).bit_count()%2
def generic_rank2(Z):
 for x in Z:
  for y in Z:
   if x==y:continue
   if wedge(x&7,y&7) or wedge(x>>3,y>>3) or wedge(x&7,y>>3)^wedge(x>>3,y&7):return True
 return False
def eps(c,s):return (s,s<<3,s^(s<<3))[c]
models=[json.loads(l) for l in (P/'models.jsonl').read_text().splitlines()]
rows=[json.loads(l) for l in (P/'rows.jsonl').read_text().splitlines()]
allowed=defaultdict(set)
for idx,row in enumerate(rows):
 for r,B,W,ps in row['width_signatures']:
  for *perm,k in ps:allowed[k].add(idx)
fams=defaultdict(list)
with open(P/'model.txt','w') as f:
 for i,v in enumerate(models):
  B,W,m,M,cap,rs,_,_,N,*_=v
  pt,Qs,ds,ns,_,_=m
  assert cap==8 and B==W and len(N)==2
  s=N[1]&7;t0=N[1]>>3&7;t1=N[1]>>6&7;ts=[t0,t1,t0^t1]
  assert all(t==0 for t,d in zip(ts,ds) if d==0)
  keys=[]
  for p,q,k in product(range(1,8),range(1,8),range(1,8)):
   if p==q:continue
   aa=[k&1,k>>1&1,(k&1)^(k>>1&1)];bb=k>>2&1
   if all(M[c][aa[c]^(ds[c] if bb else 0)]>>R&1 for c,R in enumerate((p,q,p^q))):
    keys.append((p,q,k))
  grp=defaultdict(list)
  for p,q,k in keys:grp[p,q].append(k)
  assert sum(len(canon(v)) for v in grp.values())==8
  assert (1,2,4) in keys
  rankk=len(canon(eps(c,v) for c in range(3) for v in (s,ts[c])))
  # E0 lies in zero moving wedge, dimension 23.
  minD=23+rankk
  # all five-map carrier images from exact roles, inherited.
  Z0=tuple(v[15][-1]);assert len(Z0)==2
  cur={Z0};zs=set()
  for d in (2,3,4):
   for Z in cur:
    assert len(Z)==d
    if generic_rank2(Z):zs.add(Z)
   cur={canon(Z+(x,)) for Z in cur for x in range(1,64) if len(canon(Z+(x,)))==d+1} if d<4 else set()
  print('model',i,'minD',minD,'dims D_c', [B[c]+1+(ds[c]==2) for c in range(3)],'Z counts',dict(sorted(Counter(map(len,zs)).items())),'keys',len(keys),'rows',sorted(allowed[i]))
  print(i,pt,s,t0,t1,*ds,*B,minD,len(keys),*sum(([p,q,k] for p,q,k in keys),[]),*sum(([len(mm),*mm] for mm in M),[]),file=f)
  for Z in zs:fams[Z].append(i)
with open(P/'shapes.txt','w') as f:
 for Z,ids in sorted(fams.items(),key=lambda z:(len(z[0]),z[0])):
  print(len(Z),*Z,len(ids),*ids,file=f)
print('shapes',dict(sorted(Counter(map(len,fams)).items())))
