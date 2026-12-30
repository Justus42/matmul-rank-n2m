import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import Counter,defaultdict
from pathlib import Path
forms={int(l.split()[0]):l.strip() for l in open('summary.txt')if ' REST ' in l}
T={};last={}
for f,u in (l.split()for l in open('jobs.txt')):
 i=int(f.split('_')[0]);T[f]=(i,1 if int(forms[i].split()[1]) else 0,'CAP'if u=='0'else 'PASS');last[f]='REST'
def remove(f,how):
 if last[f]=='REST':last[f]=how
for l in open('normal12.txt'):
 if l.endswith('\n') and ' slot ' in l:remove(l.split()[0],'N12')
for fn in ['tree50.txt','deeper.txt','deeper2.txt','sym150.txt','match2000.txt']:
 if not Path(fn).exists():continue
 for l in open(fn):
  if not l.startswith('TREE'):continue
  a=l.split();f='_'.join(a[1:4])+'.txt';ok=a[5]=='pass=1';cap=int(a[8].split('=')[1])
  if not ok:
   assert cap==0
   remove(f,fn.split('.')[0])
# Affine implications independent from the slot search.
for l in open('normalclauses.txt'):
 a=l.split()
 if a[0]!='totals'and a[6]=='False':remove(a[0],'affine')
# optional right-directness clause scan
for l in open('moreclauses.txt'):
 a=l.split()
 if a[0]!='totals'and a[a.index('result')+1]=='False':remove(a[0],'direct')
D=defaultdict(list);counts=Counter()
for f,(i,k,src) in sorted(T.items(),key=lambda x:tuple(map(int,x[0][:-4].split('_')))):
 D[i].append((f,last[f]));counts[k,src,last[f]=='REST']+=1
 print('ROW',f,k,src,last[f])
for i,v in sorted(D.items()):
 left=[f for f,s in v if s=='REST']
 print('FORM',i,forms[i].split(' REST ')[1].split(') ((')[0]+')','rest',len(left),','.join(left) if left else '-')
print('counts',sorted(counts.items()))
print('closed',[(i,len(v))for i,v in sorted(D.items())if not any(s=='REST'for f,s in v)])
print('rest forms',sum(any(s=='REST'for f,s in v)for v in D.values()),'rest rows',sum(s=='REST'for s in last.values()))
