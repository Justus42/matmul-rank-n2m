import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from masks import *
from intersect import makekeys
def dot(p,s):return (p&s).bit_count()%2
def subspaces(vs):
 # include zero, deduplicate as full sets
 out={frozenset({0})}
 for a in vs:
  out |= {frozenset(set(S)|{x^a for x in S}) for S in out}
 return out
def normal(v):
 s=v&7;t0=(v>>3)&7;t1=v>>6
 return s,(t0,t1,t0^t1)
def masks_for(P,Q,e):
 N=[]
 for v in range(512):
  s,ts=normal(v)
  if dot(P,s) or any(dot(q,t) for q,t in zip(Q,ts)):continue
  if any(t!=(s if j==1 else 0) for t,j in zip(ts,e) if j!=2):continue
  N.append(v)
 keys=makekeys(e)
 for S in sorted(subspaces(N),key=lambda x:tuple(sorted(x))):
  if len(S)==1:continue
  vals=[normal(v) for v in S]
  norms={s for s,_ in vals}|{t for _,ts in vals for t in ts};norms.discard(0)
  if len(norms)==1:continue # common binary normal obstruction
  m=0
  for i,(l,a,ls) in enumerate(keys):
   ac=(a&1,(a>>1)&1,(a&1)^((a>>1)&1));b=a>>2
   if all(not any(dot(p,(s if x else 0)^(t if b else 0)) for p,x,t in zip(l,ac,ts)) for s,ts in vals):m|=1<<i
  # required actual reference Ω
  if not any(m>>i&1 and l==Q and a==4 for i,(l,a,_) in enumerate(keys)):continue
  yield tuple(sorted(S)),m
@lru_cache(None)
def metrics(P,Q,e,ts,m):
 by=defaultdict(list);cross=[[],[],[]]
 for i,(l,a,ls) in enumerate(makekeys(e)):
  if not (m>>i&1):continue
  by[l].append(a)
  for c in range(3):
   ac=(a&1,(a>>1)&1,(a&1)^((a>>1)&1))[c];b=a>>2
   r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
   v=trip(tensor(P,r if ac else 0)^tensor(Q[c],z if b else 0),l[c]);assert v!=None
   n=tensor((l[1],l[0],l[1])[c],v)^tensor(P,r if ((a>>1)&1 if c!=1 else a&1) else 0)^tensor((Q[1],Q[0],Q[1])[c],z if b else 0)
   cross[c].append((n<<1)|b)
 return sum(rank(a) for a in by.values()),tuple(rank(v) for v in cross)
def main():
 rows=defaultdict(list)
 for line in open('masks-1.jsonl'):
  u,P,Q,e,b,w,ts,t,m,cap=json.loads(line);rows[P,tuple(Q),tuple(e)].append((tuple(b),tuple(w),tuple(tuple(x) for x in ts),tuple(t),int(m,16),cap))
 for kind in ('bin','nonbin'):
  with open('uone-'+kind+'.jsonl','w') as f:
   for (P,Q,e),ss in sorted(rows.items()):
    res=set()
    if kind=='bin':
     for b,w,ts,t,m,cap in ss:
      # cheap collision type not separated here; use generous pure-point relation cap
      H=sum(x+1+(j==2)>=11 for x,j in zip(b,e));capmin=7 if b==w or H==0 else 6 if H==1 else 4
      if cap>=capmin:res.add((b,w,ts,t,(),m,cap))
    else:
     for S,mm in masks_for(P,Q,e):
      for b,w,ts,t,m,cap in ss:
       v=m&mm
       if not v:continue
       if not any(v>>i&1 and l==Q and a==4 for i,(l,a,_) in enumerate(makekeys(e))):continue
       cap,rr=metrics(P,Q,e,ts,v)
       if cap<(7 if b==w else 4):continue
       if any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):continue
       res.add((b,w,ts,t,S,v,cap))
    print(kind,P,e,'count',len(res),'widths',len(set((b,w,ts,t) for b,w,ts,t,*_ in res)),flush=True)
    for x in sorted(res):f.write(json.dumps([P,Q,e,*x[:-2],hex(x[-2]),x[-1]],separators=(',',':'))+'\n')
if __name__=='__main__':main()
