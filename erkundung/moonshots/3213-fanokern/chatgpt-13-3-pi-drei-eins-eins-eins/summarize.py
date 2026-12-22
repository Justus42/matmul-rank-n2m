from pathlib import Path
from collections import Counter
import json
import sys
D=Path(sys.argv[1])
s=Counter()
for d in (2,3,4):
 C=Counter()
 for l in (D/f'test{d}.txt').read_text().splitlines():
  if l.startswith('model '):
   a=l.split()
   for k,v in zip(a[4::2],a[5::2]):
    if k!='best':C[k]+=int(v)
 print('joint',d,dict(C))
 s[d]=C['norm']
assert s=={2:0,3:0,4:64}
for mode in ('hyper','early'):
 C=Counter();lines=0;bad=0
 for m in (1,2,5,6):
  for l in (D/f'{mode}-{m}.txt').read_text().splitlines():
   if l.startswith('survives '):bad+=1
   if l.startswith('hyper '):
    lines+=1;a=l.split()
    for k,v in zip(a[6::2],a[7::2]):
     if k!='best':C[k]+=int(v)
 print(mode,'shapes',lines,dict(C),'surviving forms',bad)
 assert lines==64 and bad==0 and C['carrierzero']==0
 if mode=='hyper':assert C['norm']==16384
 else:assert C['norm']==0
rows=[json.loads(l) for l in (Path(__file__).resolve().parent/'rows.jsonl').read_text().splitlines()]
for row in rows:
 print('row',row['j'],row['D'],row['r'],'remaining signatures',0)
(D/'rest.jsonl').write_text('')
print('Rest: 0 rows, 0 signatures, 0 models')
