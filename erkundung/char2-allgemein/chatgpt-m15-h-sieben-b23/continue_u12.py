from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from colors import *
if __name__=='__main__':
 R=[json.loads(line) for line in Path('core-color-rest.jsonl').read_text().splitlines()]
 models,_=loadgroups()
 out=[];ctr=Counter()
 for a in R:
  if a['u']==3 or a['status']!='CAP':
   out.append(a);continue
  m=tuple(a['m']);mode,P,Q,u=(a[x] for x in ('mode','P','Q','u'))
  status,n,cut,wit=test(m,mode,P,Q,u,models,limit=1000)
  ctr[m,mode,status]+=1
  if status!='empty':out.append(dict(m=m,mode=mode,P=P,Q=Q,u=u,status=status,tests=n,cut=cut,witness=wit))
  print('u12',m,mode,P,Q,status,n,cut,flush=True)
 print('counts',sorted((str(k),v) for k,v in ctr.items()),flush=True)
 Path('core-color-rest-u12.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in out))
