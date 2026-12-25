import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from masks import *
from intersect import makekeys,evalkeys
def gammas():
 yield ('one',1,0,(1,2,3),(0,0,0),2,1)
 yield ('two',0,1,(0,0,0),(1,2,3),2,1)
 yield ('equal',1,1,(1,2,3),(1,2,3),2,1)
 yield ('indep',1,2,(1,2,3),(4,8,12),4,2)
 yield ('prop4',1,2,(1,2,3),(4,8,12),4,1)
 for u,v in permutations((1,2,3),2):
  yield (f'{u}/{v}',1,2,(v,v<<1,v^(v<<1)),(u,u<<1,u^(u<<1)),3,1)
def deltas(gdim):
 for d1 in list(range(1<<gdim))+[1<<gdim]:
  for d2 in list(range(1<<gdim))+[(1<<gdim)|v for v in range(1<<gdim)]+[1<<(gdim+1)]:
   if d2==1<<(gdim+1) and d1!=(1<<gdim):continue
   if d1 < (1<<gdim) and d2>>gdim and d2!=1<<gdim:continue
   yield d1,d2
def ndot(p,s):return xor(v for i,v in enumerate(s) if (p>>i)&1)
def tp(v,p,d):return next((r for r in range(1<<d) if tensor(p,r,d)==v),None)
def modes(Q):
 keys=makekeys((2,2,0))
 for name,g1,g2,ga,gb,d,r in gammas():
  for d1,d2 in deltas(rank((g1,g2))):
   s=(0,g1,d1);t=(0,g2,d2) if Q==1 else (g2,0,d2)
   # no common *binary* normal point
   if any(all(not ndot(p,v) for v in (s,t) for p in range(1,8) if not (p&f).bit_count()%2) for f in range(1,8)):continue
   allowed={}
   for i,(l,a,ls) in enumerate(keys):
    aa=(a&1,(a>>1)&1,(a&1)^((a>>1)&1));b=a>>2
    keils=[tuple((v if ac else 0)^(w if b and c!=2 else 0) for v,w in zip(s,t)) for c,ac in enumerate(aa)]
    if any(ndot(p,v) for p,v in zip(l,keils)):continue
    G=[(tensor(1,ga[c],d) if ac else 0)^(tensor(Q,gb[c],d) if b and c!=2 else 0) for c,ac in enumerate(aa)]
    inn=[c for c,p in enumerate(l) if not p&4]
    rr={c:tp(G[c],l[c],d) for c in inn}
    if None in rr.values():continue
    if len(inn)==3:
     if xor(rr.values()):continue
     Z=tensor(l[1],rr[0],d)
    else:
     c=inn[0]
     if c==0:Z=tensor(l[1],rr[0],d)
     elif c==1:Z=xor(G)^tensor(l[0],rr[1],d)
     else:Z=G[1]^tensor(l[1],rr[2],d)
    Z^=(tensor(1,ga[0],d) if aa[1] else 0)^(tensor(Q,gb[0],d) if b else 0)
    if len(inn)==3:assert Z==0
    allowed[i]=Z
   hmin=4+d-r
   if rank(allowed.values())>=3*hmin-14:
    yield name,d1,d2,hmin,sum(1<<i for i in allowed),allowed
def main():
 rows=defaultdict(list)
 for line in open('masks-0.jsonl'):
  u,P,Q,e,b,w,ts,t,m,cap=json.loads(line)
  if e==[2,2,0]:rows[Q[0]].append((tuple(b),tuple(w),tuple(tuple(x) for x in ts),tuple(t),int(m,16)))
 for Q in (1,2):
  md=list(modes(Q))
  print(Q,'pencil types',len(md),sorted(Counter(x[0] for x in md).items()),flush=True)
  res=set()
  for name,d1,d2,hmin,mm,zz in md:
   for b,w,ts,t,m in rows[Q]:
    v=m&mm
    if not v:continue
    cap,rr=evalkeys(Q,(2,2,0),ts,v)
    if cap<(6 if b==w else 3):continue
    if any(v<max(0,17+x-3*y) for v,x,y in zip(rr,b,w)):continue
    hmax=(14+rank(z for i,z in zz.items() if v>>i&1))//3
    if hmax<hmin:continue
    res.add((b,w,ts,t,name,d1,d2,hmin,hmax,v,cap))
  print(Q,'rest',len(res),'h',sorted(Counter((x[7],x[8]) for x in res).items()),'widths',sorted(Counter(x[0] for x in res).items()),flush=True)
  with open('nonbin-'+str(Q)+'.jsonl','w') as f:
   for x in sorted(res):f.write(json.dumps([Q,*x[:-2],hex(x[-2]),x[-1]],separators=(',',':'))+'\n')
if __name__=='__main__':main()
