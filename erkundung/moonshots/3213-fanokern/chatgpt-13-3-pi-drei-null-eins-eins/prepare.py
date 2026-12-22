from itertools import product,combinations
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
def generic_rank3(Z):
 for xyz in combinations(Z,3):
  cc=[0]*4
  for bits in product(range(2),repeat=3):
   cc[sum(bits)]^=det(*[(xyz[i]>>(bits[i]*3))&7 for i in range(3)])
  if any(cc):return True
 return False
def eps(c,s):return (s,s<<3,s^(s<<3))[c]
models=[json.loads(l) for l in (P/'models.jsonl').read_text().splitlines()]
rows=[json.loads(l) for l in (P/'rows.jsonl').read_text().splitlines()]
allowed=defaultdict(set)
for idx,row in enumerate(rows):
 assert row['side']==[0,1,1]
 for r,B,W,ps in row['width_signatures']:
  for *perm,k in ps:allowed[k].add(idx)
fams=defaultdict(set);allshapes=set()
with open(P/'model.txt','w') as f:
 for i in sorted(allowed):
  v=models[i];B,W,m,M,cap,rs,_,_,N,*_=v
  pt,Qs,ds,ns,_,_=m
  assert B==W==[8,8,6] and pt==1 and Qs==[2,2,0] and ds==[2,2,0] and len(N)==2
  s=N[1]&7;t=N[1]>>3&7
  assert s and t and s!=t
  keys=[]
  for p,q,k in product(range(1,8),range(1,8),range(1,8)):
   if p==q:continue
   aa=[k&1,k>>1&1,(k&1)^(k>>1&1)];bb=k>>2&1
   if all(M[c][aa[c]^(ds[c] if bb else 0)]>>R&1 for c,R in enumerate((p,q,p^q))):
    keys.append((p,q,k))
  grp=defaultdict(list)
  for p,q,k in keys:grp[p,q].append(k)
  assert sum(len(canon(v)) for v in grp.values())==cap
  rankk=len(canon([eps(c,s) for c in range(3)]+[eps(c,t) for c in range(2)]))
  assert rankk==4
  minD=23+rankk
  # all recorded carriers checked separately
  Z0=tuple(v[15][-1]);assert len(Z0)==3
  cur={Z0};zs=set()
  for d in (3,4):
   for Z in cur:
    assert len(Z)==d
    if generic_rank3(Z):zs.add(Z)
   cur={canon(Z+(x,)) for Z in cur for x in range(1,64) if len(canon(Z+(x,)))==d+1} if d<4 else set()
  print('model',i,'minD',minD,'dims D_c', [B[c]+1+(ds[c]==2) for c in range(3)],'Z counts',dict(sorted(Counter(map(len,zs)).items())),'keys',len(keys),'cap',cap,'rows',len(allowed[i]))
  req=[]
  for c in (0,1):
   for u,z in v[15][c][2]:
    if z.bit_count()==1 and z.bit_length()-1<len(v[15][c][0]):
     L,a=v[15][c][0][z.bit_length()-1]
     assert L==u
     req.append((L,eps(c,u)))
  # allowed row budgets (kappa,j,D), independent of color order
  budgets=sorted(set((rows[k]['kappa0'],rows[k]['j'],rows[k]['D']) for k in allowed[i]))
  print(i,s,t,minD,len(keys),*sum(([p,q,k] for p,q,k in keys),[]),*sum(([len(mm),*mm] for mm in M),[]),len(req),*sum(([p,z] for p,z in req),[]),len(budgets),*sum((list(x) for x in budgets),[]),file=f)
  for Z in zs:fams[Z].add(i);allshapes.add((s,t,Z,i))
with open(P/'shapes.txt','w') as f:
 for Z,ids in sorted(fams.items(),key=lambda z:(len(z[0]),z[0])):
  print(len(Z),*Z,len(ids),*sorted(ids),file=f)
old=set()
for l in (P/'priorshapes.txt').read_text().splitlines():
 a=list(map(int,l.split()));s,t,d=a[:3];Z=tuple(a[3:3+d]);n=a[3+d];ids=a[4+d:];assert n==len(ids)
 for i in ids:
  if i in allowed:old.add((s,t,Z,i))
assert old==allshapes
print('shapes',dict(sorted(Counter(map(len,fams)).items())),'model shapes',len(allshapes),'match previous')
