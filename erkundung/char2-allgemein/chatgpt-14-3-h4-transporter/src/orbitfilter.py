import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from quot import ker
from collections import Counter
root=Path(__file__).resolve().parents[1]
def readcases(p,fixed=False):
 with open(p)as f:
  while True:
   h=f.readline()
   if not h:break
   a=list(map(int,h.split()));Z=[h]
   if fixed:Z.append(f.readline())
   Z.extend((f.readline(),f.readline()))
   n=f.readline();Z.append(n);rows=[f.readline()for _ in range(int(n))];Z.extend(rows)
   Z.extend(f.readline()for _ in range(a[2]));n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
   yield a,rows,''.join(Z)
def sig(rows):
 C=[1,2];labels=[]
 for r in rows:
  l=list(map(int,r.split()));labels.append(l[0])
  for p,x,t in zip(l[1::3],l[2::3],l[3::3]):
   labels.extend((p,t));C.extend((x>>(5*j))&31 for j in range(3))
 return (tuple(labels),tuple(ker(C)))
raw={a[0]:sig(r)for a,r,z in readcases(root/'input/raw.in')}
reps=list(map(json.loads,open(root/'input/raw-reps.jsonl')))
fixed=list(map(json.loads,open(root/'work/fixed-map.jsonl')))
assert len(reps)==len(fixed)
allow={id:{raw[g]for g in r[-1]}for r,s in zip(reps,fixed)for id in s[-1] if r[0]==s[0] and r[1]==s[1]}
stat=Counter();out=[]
for a,r,z in readcases(root/'work/fixed.in',True):
 ok=sig(r)in allow[a[0]];stat[ok]+=1
 if ok:out.append((a,z))
print('orbit fixed',dict(stat))
for split in range(2):
 with open(root/f'work/fixed-orbit{split}.in','w')as f:
  for a,z in out:
   if a[0]%2==split:f.write(z)
with open(root/'work/keptgraphs.jsonl','w')as f:
 for a,z in out:print(json.dumps(a),file=f)
