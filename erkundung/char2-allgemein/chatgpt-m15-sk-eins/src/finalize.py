"""Continue only groups without an already found necessary sign-space witness."""
import json,sys
from pathlib import Path
from collections import Counter
rows=[json.loads(l) for l in Path('compressed.jsonl').read_text().splitlines()]
if sys.argv[1]=='prepare':
 with open('continue-input.txt','w') as F:
  for i,x in enumerate(rows):
   if all(m['record'][0]!=1 for m in x['members']):print(i,x['mode'],x['r'],x['u'],*x['rep'],file=F)
else:
 D={int(l.split()[0]):l.split() for l in Path('continue.txt').read_text().splitlines()};assert set(D)=={i for i,x in enumerate(rows) if all(m['record'][0]!=1 for m in x['members'])}
 C=Counter();out=Path('final-compressed.jsonl').open('w')
 for i,x in enumerate(rows):
  if i not in D:s=1
  else:s=int(D[i][4]);x['continuation']=[int(a) for a in D[i][4:]]
  C[x['mode'],x['r'],x['u'],s]+=1
  if s:out.write(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n')
 for m in ('L','Q'):
  for r in range(11):
   for u in (1,2,3):
    v=[C[m,r,u,s] for s in range(4)]
    if sum(v):print(m,r,u,*v)
 print('total',*[sum(v for k,v in C.items() if k[-1]==s) for s in range(4)])
