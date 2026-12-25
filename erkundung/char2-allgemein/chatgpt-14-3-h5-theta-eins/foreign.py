import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from eq import *
R=[json.loads(l) for l in open('rest-local.jsonl')]
C=collections.Counter();out=set()
for P,Q,e,b,w,ts,t,m,cap,col in R:
 D=e.index(2);kk=keys(e);m=int(m,16)
 ok=False
 # In each actual configuration at least one of the two label supports is restricted to its native point.
 for labnative in (1,2):
  vv=[x for i,x in enumerate(kk) if m>>i&1 and (x[2][D]!=labnative or x[0][D]==(P if labnative==1 else Q[D]))]
  cap,rr=metrics(P,Q,e,ts,vv)
  if not any(l==tuple(Q) and a==4 for l,a,_ in vv):continue
  if cap<7 or any(v<max(0,18+x-3*y) for v,x,y in zip(rr,b,w)):continue
  mask=sum(1<<i for i,x in enumerate(kk) if x in vv)
  out.add(json.dumps([P,Q,e,b,w,ts,t,hex(mask),cap,col],separators=(',',':')))
  ok=True
 C[ok]+=1
print('one native support',C,'unique masks',len(out))
with open('rest-foreign.jsonl','w') as f:
 for x in sorted(out):print(x,file=f)
print('types',sorted(collections.Counter((tuple(json.loads(x)[3]),tuple(json.loads(x)[4]),tuple(json.loads(x)[6])) for x in out).items()))
