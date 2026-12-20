from windows import *
from pathlib import Path
import re
def table():
 T=[]
 witness=dict(json.load(open('witnesses.json')))
 for name,p,l,d,F,s,G,Y in windows():
  log=Path(name+'.txt.log')
  lines=log.read_text().splitlines() if log.exists() else []
  if not lines:
   lines=[l for l in Path('exact.out').read_text().splitlines() if l.startswith(name+'.txt ')]
  m=re.search(r'nodes (\d+) leaves (\d+) complete (\d+)',lines[-1]) if lines else None
  nodes,n,complete=map(int,m.groups()) if m else (0,0,0)
  rr=Path(name+'.real')
  R=json.loads(rr.read_text()) if rr.exists() else []
  kf=Path(name+'.verified')
  kills={i:w for i,w,pair in json.loads(kf.read_text())} if kf.exists() else {}
  K=collections.Counter()
  for i,q in enumerate(R):
   k=q[0]
   if k=='linear-only' and kills.get(i):k='cut'
   K[k]+=1
  fully=bool(complete and len(R)==n and not K['linear-only'])
  NW=[z for z in range(1,64) if all((z&x).bit_count()%2==0 for x in F)]
  assert len(NW)==1
  w=witness[name]
  wstatus=(w[0]!='quotient' or bool(w[1]))
  row=[name,p,l,d,NW[0],s,nodes,n,complete,len(R),dict(K),fully,wstatus]
  T.append(row)
 return T
if __name__=="__main__":
 r=table()
 for x in r:print(*x)
 json.dump(r,open('summary.json','w'),indent=2)
