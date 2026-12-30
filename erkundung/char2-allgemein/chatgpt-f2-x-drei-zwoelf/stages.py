import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import defaultdict
mode=sys.argv[1]
def steps(fs):
 T={}
 for fn in fs:
  for l in open(fn):
   a=l.split();T['_'.join(a[1:4])+'.txt']=a[4]=='k=0'and a[5]=='pass=1'
 for l in open('normalclauses.txt'):
  a=l.split()
  if a[0]!='totals'and a[6]=='False':T[a[0]]=False
 D=defaultdict(list)
 for f,ok in T.items():
  if ok:D[int(f.split('_')[0])].append(f)
 return D
if mode=='deeper':
 D=steps(['tree50.txt'])
 for i,v in sorted(D.items(),key=lambda x:(len(x[1]),x[0])):
  if len(v)<=3:
   for f in v:print(f)
elif mode=='deeper2':
 for l in open('deeper.txt'):
  a=l.split()
  if a[5]=='pass=1':print('_'.join(a[1:4])+'.txt')
elif mode=='sym':
 D=steps(['tree50.txt','deeper.txt','deeper2.txt'])
 for i,v in sorted(D.items(),key=lambda x:(len(x[1]),x[0])):
  for f in v:print(f)
elif mode=='match':
 for f in ['204_1_0.txt','212_2_0.txt','224_0_0.txt','234_0_0.txt']:print(f)
 for f in (x.strip()for x in open('symjobs.txt')if x.startswith('229_')):
  if 'pass=1' in open('symscan/'+f).read():print(f)
else:raise ValueError(mode)
