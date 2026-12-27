from collections import Counter
import json
from pathlib import Path
M={};P={}
for l in open('reps.txt'):
 a=list(map(int,l.split()));M[a[0]]=a[-16:];P[a[0]]=a[1]
res={}
for f in ['eight.txt','fourteen.txt','nine.txt','six-eight.txt','seven.txt','tail.txt']:
 c=Counter()
 for l in open(f):
  a=list(map(int,l.split()));assert len(a)==18;i=a[0];assert i in M
  mask=a[1:17];cap=a[17];assert cap in (0,1)
  assert all(x&~y==0 for x,y in zip(mask,M[i]))
  if i in res:assert f=='tail.txt' and (res[i][1] or not any(res[i][0]))
  res[i]=(mask,cap);c['rows']+=1;c['positive']+=any(mask);c['CAP']+=cap
 print(f,'processed',c['rows'],'positive',c['positive'],'CAP',c['CAP'])
assert set(res)==set(M)
kept=[]
for l in open('orbit-members.txt'):
 r,*ids=map(int,l.split())
 mask,cap=res[r]
 if any(mask) or cap:kept.extend(ids)
print('original rows',sum(len(l.split())-1 for l in open('orbit-members.txt')),'->',len(kept))
hits=[(i,x) for i,(x,c) in res.items() if any(x) or c]
print('remaining representatives',len(hits))
assert not kept
B=[json.loads(l) for l in open('branches-final.jsonl')]
Q=[json.loads(l) for l in open('qregister-final.jsonl')]
print('branches',len(B),'-> 0; graphs',len(Path('graphs-final.jsonl').read_text().splitlines()),'-> 0')
print('qregister',len(Q),'-> 0; models',sum(len(x[6]) for x in Q),'-> 0')
print('mask counts',sorted(Counter(x[0] for x in B).items()),'-> []')
for name in ['branches','graphs','qregister']:
 Path(name+'-after-sym.jsonl').write_text('')
