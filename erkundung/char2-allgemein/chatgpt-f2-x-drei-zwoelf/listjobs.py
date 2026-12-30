from pathlib import Path
import re,collections,ast
R={int(l.split()[0]):l for l in open('summary.txt') if ' REST ' in l}
rr={}; w=None
for f in ['gaugeall.txt','moresearch.txt','lastsearch.txt','finalsearch.txt']:
 for l in open(f):
  if l.startswith('WIT'):w=l
  elif l.startswith('CASE'):
   a=l.split();key=tuple(map(int,a[1:4]));rr[key]=(l,w);w=None
H=collections.Counter();rowset=collections.defaultdict(list)
assert len(rr)==343
for k,(l,w) in sorted(rr.items()):
 if k[0] not in R or ('pass=1' not in l and 'cap=1' not in l):continue
 name='%d_%d_%d.txt'%k
 assert Path('data/'+name).exists()
 u=int(re.search(r'assignment=(\d+)',w)[1]) if w else 0
 kk=int(re.search(r'k=(\d+)',l)[1]);H[kk,u!=0]+=1
 rowset[k[0]].append(tuple(k[1:]))
 print(name,u)
assert H=={(1,True):64,(0,True):189,(0,False):51}
assert len(rowset)==41
for i,L in rowset.items():
 spec=R[i].split(' REST ')[1]
 # The summary prints the tuple of normal form followed by the tuple of row IDs.
 tail=spec[spec.index(') ((')+2:] if ') ((' in spec else None
 assert tail is not None
 assert sorted(L)==sorted(ast.literal_eval(tail))
