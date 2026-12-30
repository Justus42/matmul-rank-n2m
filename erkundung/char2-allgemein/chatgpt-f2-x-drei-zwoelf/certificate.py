import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pathlib import Path
import collections
base=Path(sys.argv[1])
# Every closed budget row must be covered by an actual negative certificate.
# For exact reproduction use original recorded executable, cap, depth.
specs=[('tree50','treesolve',50,3),('deeper','treesolve',350,10),('deeper2','treesolve',2000,21),('sym150','symsolve',150,10),('match2000','matchsolve',2000,21)]
jobs={f:int(u)for f,u in (l.split()for l in open('jobs.txt'))}
closed0=set()
for l in open('normal12.txt'):
 if ' slot ' in l:closed0.add(l.split()[0])
for l in open('normalclauses.txt'):
 a=l.split()
 if a[0]!='totals'and a[6]=='False':closed0.add(a[0])
E={}
for stage,exe,cap,depth in specs:
 for l in open(base/'ref'/f'{stage}.txt'):
  a=l.split();f='_'.join(a[1:4])+'.txt'
  if a[5]!='pass=0':continue
  assert int(a[8].split('=')[1])==0
  if f in closed0 or f in E:continue
  E[f]=(stage,exe,cap,depth,l.rstrip())
expected={l.split()[1]for l in open(base/'ref'/'summary12.txt') if l.startswith('ROW ')and not l.endswith(' REST\n')}
assert expected==closed0|set(E)
assert set(jobs)>=expected and len(jobs)==304
with open('certjobs.txt','w')as F,open('certref.txt','w')as R:
 for f,(stage,exe,cap,depth,l) in sorted(E.items(),key=lambda x:tuple(map(int,x[0][:-4].split('_')))):
  print(f,exe,cap,depth,file=F);print(l,file=R)
print('direct certificates',len(closed0),'slot-tree certificates',len(E),'closed rows',len(expected),'open rows',len(jobs)-len(expected))
