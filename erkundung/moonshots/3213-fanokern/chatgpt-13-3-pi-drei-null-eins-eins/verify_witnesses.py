"""Verify every surviving quotient map and its simultaneous class witnesses."""
from pathlib import Path
from collections import Counter
import json
P=Path(__file__).resolve().parent
def basis(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def red(x,b):
 for k,v in sorted(b.items(),reverse=True):
  if x>>k&1:x^=v
 return x
def rank(xs):return len(basis(xs))
def ten(p,x,k):return sum(x<<(i*k) for i in range(3) if p>>i&1)
def prod(p,q,x,y,k):return ten(p,x,k)|(ten(q,x,k)<<(3*k))|(ten(p,y,k)<<(6*k))|(ten(q,y,k)<<(9*k))
def path(p,q,x,y,k):return ten(p,x,k)|(ten(q,y,k)<<(3*k))|(ten(p^q,x^y,k)<<(6*k))
def xor(xs):
 a=0
 for x in xs:a^=x
 return a
def mod(p,L):
 j=L.bit_length()-1
 if p>>j&1:p^=L
 return (p&((1<<j)-1))|((p>>(j+1))<<j)
projs=[list(map(int,l.split())) for l in (P/'projections.txt').read_text().splitlines()]
maps=[json.loads(l) for l in (P/'projectionmap.jsonl').read_text().splitlines()]
rows=[json.loads(l) for l in (P/'rows.jsonl').read_text().splitlines()]
out=[];keep=set();cfgs=set()
for l in (P/'quotient.txt').read_text().splitlines():
 if not l.startswith('exact-witness '):continue
 a=l.split();id=int(a[1]);img=list(map(int,a[3:a.index('class')]));cls=list(map(int,a[a.index('class')+1:a.index('formal')]));wr=list(map(int,a[a.index('formal')+1:]))
 cf=projs[id];assert cf[0]==id
 k=cf[1];fl=cf[2:5];ds=[cf[5+8*c:13+8*c] for c in range(3)]
 nz=[{4:cf[30]},{5:cf[32],6:cf[34]}]
 n=cf[35];K=[cf[j:j+5] for j in range(36,len(cf),5)];assert len(K)==n and len(cls)==4*n and len(wr)==3*n
 s=0;slots=[];off={};chi=0
 for c in range(3):
  for p in range(1,8):
   off[c,p]=s
   if fl[c] and p==4:chi|=1<<s
   for j in range(ds[c][p]):slots.append([c,p,j]);s+=1
 r2idx=s;s+=1;chi|=1<<r2idx
 assert len(img)==s and rank(img[:-1])==k
 cq=[q for q in range(1<<k) if all((q&x).bit_count()%2==(chi>>j&1) for j,x in enumerate(img))];assert len(cq)==1
 def mp(x):return xor(img[j] for j in range(s) if x>>j&1)
 cc=0;need=[0,0,4];slotinfo=[]
 for c,p,j in slots:slotinfo.append((c,p,need[c]));need[c]+=2
 def cl(c,p,x):
  out=0
  for j in range(s):
   if x>>j&1:
    if j==r2idx:assert c==2;out^=p<<1
    else:
     c1,L,o=slotinfo[j];assert c1==c;out^=mod(p,L)<<o
  return out
 u=1<<off[0,4] if nz[0][4] else 0
 v=1<<off[1,5] if nz[1][5] else 0
 w=1<<off[1,6] if nz[1][6] else 0
 r2=1<<r2idx
 rr=[u,v,r2];zz=[u,w]
 Y=[]
 for j,(c,p,_) in enumerate(slots):
  x=img[j]
  yy=[[(p,0,x,x),(p,p,x,0)],[(0,p,x,x),(p,p,0,x)],[(p,0,0,x),(0,p,x,0)]][c]
  Y+=yy
 R=list(map(mp,rr));Z=list(map(mp,zz))
 Y+=[(1,1,R[0],R[1]),(1,0,R[0],R[0]^R[2]),(0,1,R[1]^R[2],R[1]),(2,2,Z[0],Z[1])]
 Yb=basis(prod(*z,k) for z in Y)
 act=[];cv=[[],[],[]]
 for j,(p,q,key,xb,yb) in enumerate(K):
  a,b,t=key&1,key>>1&1,key>>2;x,y,z=wr[3*j:3*j+3]
  # check exact formal endpoint coset conditions, not just projected equality.
  for c,L,word0 in [(0,p,x),(1,q,y)]:
   base=0;ac=(a,b)[c]
   for D,role,ur in ([(4,3,u)] if c==0 else [(5,1,v),(6,2,w)]):
    g=(1 if ac and role&1 else 0)^(2 if t and role&2 else 0)
    if L!=D:
     assert g in (0,L,D,L^D)
     if g in (L,L^D):base^=ur
    else:assert g in (0,L)
   assert not (word0^base)&~(((1<<ds[c][L])-1)<<off[c,L])
  L=p^q;assert not (z^((a^b)*r2))&~(((1<<ds[2][L])-1)<<off[2,L])
  assert mp(x)^mp(y)==mp(z)
  assert (x&chi).bit_count()%2==xb and (y&chi).bit_count()%2==yb
  uv=(cl(0,q,x)^(cl(0,1,u) if b else 0)^(cl(0,2,u) if t else 0),
      cl(1,p,y)^(cl(1,1,v) if a else 0)^(cl(1,2,w) if t else 0),
      t^cl(2,q,z)^(cl(2,1,r2) if b else 0))
  assert tuple(cls[4*j:4*j+3])==uv
  for c in range(3):cv[c].append(uv[c])
  pp=(p,q,mp(x),mp(y));act.append(pp)
  assert cls[4*j+3]==red(prod(*pp,k),Yb)
 assert [rank(a) for a in cv]==need
 Vrank=rank(path(*a,k) for a in Y)
 assert rank(path(*a,k) for a in Y+act)==Vrank
 S=basis(prod(*a,k) for a in Y+act)
 assert len(S)==3*k+Vrank
 for p in (1,2,4):
  for j in range(k):
   t=ten(p,1<<j,k);assert red((t<<(3*k))|(t<<(6*k)),S)==0
 cfgs.add(id)
 for a in maps[id]:keep.add(tuple(a))
 out.append(dict(config=id,k=k,slot_order=slots+[['extra','r2']],map=img,chi=cq[0],active_keys=K,formal_rhs=[wr[j:j+3] for j in range(0,len(wr),3)],Y_projection=Y,active_projection=act,class_vectors=[cls[j:j+4] for j in range(0,len(cls),4)],ranks={'Y':len(Yb),'V':Vrank,'R':len(S),'colour_classes':need},input_signatures=maps[id]))
rest=[]
for i,row in enumerate(rows):
 ss=[]
 for j,s in enumerate(row['width_signatures']):
  ps=[a for n,a in enumerate(s[3]) if (i,j,n) in keep]
  if ps:ss.append([*s[:3],ps])
 if ss:rest.append(dict(row,width_signatures=ss))
with open(P/'rest.jsonl','w') as f:
 for row in rest:f.write(json.dumps(row,separators=(',',':'))+'\n')
with open(P/'rest-models.jsonl','w') as f:
 for x in out:f.write(json.dumps(x,separators=(',',':'))+'\n')
assert len(rest)==3 and len(out)==26 and len(cfgs)==23
print('quotient maps',len(out),'configurations',len(cfgs), 'by width',sorted(Counter(x['k'] for x in out).items()))
for row in rest:print('row',row['kappa0'],row['j'],row['r'],row['D'],len(row['width_signatures']))
print('remaining input model IDs',sorted({a[-1] for row in rest for sig in row['width_signatures'] for a in sig[3]}))
print('All simultaneous quotient witnesses agree, no full Brent factor realization.')
