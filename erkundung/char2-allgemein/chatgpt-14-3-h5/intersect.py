import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from masks import *
from pathlib import Path
C=defaultdict(set)
for line in Path('cheap-masks.txt').read_text().splitlines():
 P,Q,e,h,col,*mm=map(int,line.split());C[P,Q,e,h,col].add(tuple(mm))
@lru_cache(None)
def makekeys(e):
 return [( (p,q,p^q),a,tuple(lab(a,c,e) for c in range(3))) for p,q in permutations(range(1,8),2) for a in range(1,8) if sum(bool(lab(a,c,e)) for c in range(3))!=1]
@lru_cache(None)
def cms(Q,e,h,col):
 keys=makekeys(e);slots=[[0]*21 for _ in range(3)]
 for i,(l,a,ls) in enumerate(keys):
  for c in range(3):
   if ls[c]:slots[c][3*(l[c]-1)+ls[c]-1]|=1<<i
 full=(1<<len(keys))-1
 @lru_cache(None)
 def km(c,m):
  v=0
  for i in range(21):
   if not m>>i&1:v|=slots[c][i]
  return full^v
 return {km(0,a)&km(1,b)&km(2,c) for a,b,c in C[1,Q,e[0],h,col]}
@lru_cache(None)
def evalkeys(Q,e,ts,m):
 by=defaultdict(list);cross=[[],[],[]]
 for i,(l,a,ls) in enumerate(makekeys(e)):
  if not (m>>i&1):continue
  by[l].append(a)
  for c in range(3):
   ac=(a&1,(a>>1)&1,(a&1)^((a>>1)&1))[c];b=a>>2
   r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
   v=trip(tensor(1,r if ac else 0)^tensor(Q if c!=2 else 0,z if b else 0),l[c]);assert v!=None
   n=tensor((l[1],l[0],l[1])[c],v)^tensor(1,r if ((a>>1)&1 if c!=1 else a&1) else 0)^tensor(Q,z if b else 0)
   cross[c].append((n<<1)|(b if c==2 else 0))
 return sum(rank(a) for a in by.values()),tuple(rank(v) for v in cross)
def main():
 res=set();allc=set()
 for line in Path('masks-0.jsonl').read_text().splitlines():
  u,P,Q,e,b,w,ts,t,m,cap=json.loads(line);Q=Q[0];e,b,w,ts,t=tuple(e),tuple(b),tuple(w),tuple(tuple(x) for x in ts),tuple(t);m=int(m,16)
  h=sum((x+1+(v==2)>=11)<<c for c,(x,v) in enumerate(zip(b,e)))
  # c0 collinear costs 2 kernel dimensions, its projected hull is <=10
  cases=[(h,False)] if e[0]==2 else [(h&~1,True)]+([(h,False)] if h&1 else [])
  for he,col in cases:
   for hh in {0,he}:
    if e[0]==1 and not col and not (hh&1):continue
    for mm in cms(Q,e,hh,int(col)):
     v=mm&m
     if e[0]==1 and not col:
      v &= sum(1<<i for i,(l,a,ls) in enumerate(makekeys(e)) if not ls[0] or l[0] in (1,Q))
     if not v:continue
     cap,rr=evalkeys(Q,e,ts,v)
     # pure-point tensor relation bound via possible full directions
     capmin=6 if b==w or hh==0 else 5 if hh.bit_count()==1 else 3
     if cap<capmin:continue
     if any(v<max(0,17+x-3*y) for v,x,y in zip(rr,b,w)):continue
     key=(Q,e,b,w,ts,t,v,cap,int(col))
     if hh==he:res.add(key)
     if hh==0:allc.add(key)
 for name,ss in [('bin',res),('allcheap',allc)]:
  print(name,len(ss),Counter((x[0],x[1]) for x in ss))
  print('by width',Counter((Q,e,b) for Q,e,b,w,ts,t,v,cap,col in ss))
  with open(name+'.jsonl','w') as f:
   for Q,e,b,w,ts,t,v,cap,col in sorted(ss):f.write(json.dumps([Q,e,b,w,ts,t,hex(v),cap,col],separators=(',',':'))+'\n')
if __name__=='__main__':main()
