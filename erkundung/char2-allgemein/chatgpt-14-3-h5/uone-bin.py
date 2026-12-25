import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from masks import *
from intersect import makekeys
from uone import metrics
C=defaultdict(set)
for line in open('cheap-uone-masks.txt'):
 P,e0,e1,e2,h,col,*mm=map(int,line.split());C[P,(e0,e1,e2),h,col].add(tuple(mm))
@lru_cache(None)
def cms(P,e,h,col):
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
 return {km(0,a)&km(1,b)&km(2,c) for a,b,c in C[P,e,h,col]}
def main():
 res=set()
 for line in open('masks-1.jsonl'):
  u,P,Q,e,b,w,ts,t,m,cap=json.loads(line);Q,e,b,w,ts,t=tuple(Q),tuple(e),tuple(b),tuple(w),tuple(tuple(x) for x in ts),tuple(t);m=int(m,16)
  if e.count(2)!=1:continue
  c=e.index(1)
  h=sum((x+1+(j==2)>=11)<<i for i,(x,j) in enumerate(zip(b,e)))
  for he,col in ([(h,-2)] if P==Q[c] else [(h&~(1<<c),c)]+([(h,-1)] if h>>c&1 else [])):
   for mm in cms(P,e,he,col):
    v=mm&m
    if col==-1:v&=sum(1<<i for i,(l,a,ls) in enumerate(makekeys(e)) if not ls[c] or l[c] in (P,Q[c]))
    if not any(v>>i&1 and l==Q and a==4 for i,(l,a,_) in enumerate(makekeys(e))):continue
    cap,rr=metrics(P,Q,e,ts,v)
    capmin=7 if b==w or he==0 else 6 if he.bit_count()==1 else 4
    if cap<capmin or any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):continue
    res.add((P,Q,e,b,w,ts,t,v,cap,col))
 print('u1 theta1 bin',len(res),Counter((P,e,col) for P,Q,e,b,w,ts,t,v,cap,col in res))
 with open('uone-theta1.jsonl','w') as f:
  for P,Q,e,b,w,ts,t,v,cap,col in sorted(res):f.write(json.dumps([P,Q,e,b,w,ts,t,hex(v),cap,col],separators=(',',':'))+'\n')
if __name__=='__main__':main()
