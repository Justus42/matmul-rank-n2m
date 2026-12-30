import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from inputs import byform
import re,collections
a={}
for f in ['gaugeall.txt','moresearch.txt','lastsearch.txt','finalsearch.txt']:
 for l in open(f):
  m=re.match(r'CASE (\d+) (\d+) (\d+) k=(\d+) .*?pass=(\d+) cap=(\d+)',l)
  if m:
   i,j,h,k,p,c=map(int,m.groups());a[i,j,h]=k,p,c
d=collections.defaultdict(list)
for (i,j,h),(k,p,c) in a.items():d[i].append((p,c,j,h))
assert len(a)==343 and len(d)==75
H=collections.Counter();R=collections.Counter()
for i,z,rows in byform():
 v=d[i]
 state='REST' if any(p for p,c,j,h in v) else 'CAP' if any(c for p,c,j,h in v) else 'FALL'
 H[z[1],state if v else 'CLOSURE']+=1
 if v:
  for p,c,j,h in v:R[z[1],'PASS' if p else 'CAP' if c else 'FALL']+=1
 print(i,z[1],state if v else 'CLOSURE',z,tuple((j,h) for p,c,j,h in v if p or c))
print('FORMS',sorted(H.items()))
print('ROWS',sorted(R.items()))
assert H[0,'FALL']==34 and H[0,'REST']==33 and H[1,'REST']==8 and not H[0,'CAP'] and not H[1,'CAP']
