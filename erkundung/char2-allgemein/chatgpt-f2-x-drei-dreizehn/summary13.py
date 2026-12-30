import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
import re
def parse(fn):
 out={}
 for line in open(fn):
  if not line.startswith('TREE '):continue
  a=line.split();name='_'.join(a[1:4])+'.txt';assert name not in out
  d=dict(x.split('=')for x in a[4:]);out[name]=d
  if d['pass']=='0':assert d['cap']=='0'
 return out
# Verify inherited list from the pinned XII handoff, not a reconstruction of profiles.
old={}
for line in open('repo-summary12.txt'):
 if line.startswith('FORM '):
  a=line.split();k=int(a[1]);n=int(a[-2]);v=a[-1].split(',')if n else []
  assert len(v)==n;old[k]=v
wanted=[f for v in old.values()for f in v]
assert wanted==open('remaining.txt').read().split() and len(wanted)==142
root=parse('root.txt');singles=parse('single.txt');basic=parse('basic.txt')
assert set(root)==set(wanted) and len(singles)==3 and all(d['pass']=='0'for d in singles.values())
assert len(basic)==58 and all(d['pass']=='0'for d in basic.values())
# Algebraic replay of the small fixed output normals from the 58 root
# envelopes; independently reconstruct the entire target and generators.
rows=0;hr=Counter();cached=None
for line in open('basic.txt'):
 if line.startswith('POT '):cached=line.split()
 if not line.startswith('TREE '):continue
 a=line.split();name='_'.join(a[1:4])+'.txt';assert cached
 x=cached;cached=None
 assert x[2]=='ALLCOEFF' and x[4]=='MASKS' and x[26]=='NORMALS'
 possible=list(map(int,x[5:26]));norms=list(map(int,x[27:]))
 z=read('data/'+name);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block=z
 T=basis(tensor(p,tensor(P,v,5),15)for p in (1,2,4)for P in range(1,8)for v in range(32)if MP[P-1]>>v&1)
 Q=basis([tensor(P+1,tensor(P+1,v,5),15)for P in range(7)for c in range(3)for v in range(1,32)if possible[3*P+c]>>v&1]+[tensor(q,tensor(p,v,5),15)for p,q,v in I if all(possible[3*(t-1)+c]>>v&1 for c,t in enumerate((p,q,p^q)))])
 S=basis((*Q,*(bits(w>>j&1 for w in e)for e in EC for j in range(n+1))))
 assert len(T)==42 and len(Q)==int(x[1]) and len(S)==int(x[3])==40
 assert all(not rem(v,T)for v in S)
 assert all(not dot(w,v)for w in norms for v in S)
 assert len(basis(norms))==5 and len(inter(basis(norms),null(T,45),45))==3
 # Mutant: admit every M_P without local support. Its envelope reaches 42.
 Q0=basis([tensor(P,tensor(P,v,5),15)for P in range(1,8)for v in range(32)if MP[P-1]>>v&1]+[tensor(q,tensor(p,v,5),15)for p,q,v in I])
 S0=basis((*Q0,*(bits(w>>j&1 for w in e)for e in EC for j in range(n+1))))
 assert len(S0)==42
 hr[len(Q),len(S)]+=1;rows+=1
assert rows==58
print('normal replay',rows,sorted(hr.items()),'mutant all MP permits target rank',rows)
closed={f for f,d in root.items()if d['pass']=='0'}|{f for f,d in singles.items()if d['pass']=='0'}
assert len(closed)==68 and set(basic)<=closed
for k,v in old.items():
 if not v:continue
 r=[f for f in v if f not in closed]
 print('FORM',k,'input',len(v),'rest',len(r),','.join(r) if r else '-')
print('TOTAL',len(wanted),'closed rows',len(closed),'rest rows',len(wanted)-len(closed),'rest forms',sum(any(f not in closed for f in v)for v in old.values()))
