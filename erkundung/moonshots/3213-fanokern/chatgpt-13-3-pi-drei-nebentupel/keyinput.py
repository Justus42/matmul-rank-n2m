import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
from contract import wedge
from normal import components
with open(sys.argv[2],'w') as f:
 for i,l in enumerate(open(sys.argv[1])):
  v=json.loads(l)
  if not v[12]:continue
  B,W,m,masks=v[:4];P,Qs,ds,ns,_,_=m
  opts=tuple((*ns[c],masks[c]) for c in range(3))
  K=p.keys(P,Qs,ds,opts)
  f.write(' '.join(map(str,[i,len(K),*(p0+8*q+64*a+128*c+256*b for p0,q,a,c,b in K)]))+'\n')
