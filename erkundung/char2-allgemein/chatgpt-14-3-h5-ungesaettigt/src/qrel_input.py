import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow,keys
from rest import orbitkey
BASE=Path(__file__).resolve().parents[1]
M={k:set()for k in (0,1)}
for m,pat,d,nu,k,X,b,w,j,dc in map(json.loads,open(BASE/'ref'/'relation10.jsonl')):
 for s in itertools.permutations(b):M[k].add((j,s))
R=[];seen={}
for eq in (1,0):
 for l in open(BASE/'input'/f'final-u0-{eq}.jsonl'):
  nm,i,a,bs=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
  for row in bs:
   b=row[0];k,S,model=b[:3]
   if len(S)!=7:continue
   key=orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(S))
   if key not in seen:
    ids=[]
    for j,bc in sorted(M[k]):
     if any(x>y for x,y in zip(bc,B)):continue
     ext=tuple(y-x for x,y in zip(bc,B));sur=next((c for c in range(3)if B[c]>w[c]),-1);id=len(R);ids.append(id)
     print(id,P,Q[0],14-j,69-3*j-sum(bc),sur,*ext,len(S),*(v for s in S for v in (*keys(e)[s][0][:2],keys(e)[s][1])))
     R.append((id,eq,k,nm,i,a,S,bc))
    seen[key]=ids
with open(BASE/'ref/qrel-register.jsonl','w')as f:
 for a in R:print(json.dumps(a,separators=(',',':')),file=f)
