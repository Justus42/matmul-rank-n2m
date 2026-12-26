from pathlib import Path
import json
from collections import Counter
def parse(l):
 a=list(map(int,l.split()));i,r,g,s,h,old,*a=a;nu=a[:8];a=a[8:];C=[]
 for c in range(3):
  n=a[0];C.append(set(a[1:n+1]));a=a[n+1:]
 assert not a;return g,s,h,nu,C
lines=Path('asym-rest-new.txt').read_text().splitlines();R={int(l.split()[0]):parse(l)for l in lines};A=Path('asym-code-rest.txt').read_text().splitlines()
for l in lines:
 a=l.split();assert list(map(int,a[2:]))==list(map(int,A[int(a[0])].split()))
def apply(v,b):
 z=0
 for j,u in enumerate(b):
  if v>>j&1:z^=u
 return z
# All codes are actual subspaces of ker(alpha). Rank L is three.
for g,s,h,nu,C in R.values():
 assert all({x^y for x in c for y in c}==c for c in C)
 assert all(apply(w,nu)==0 for c in C for w in c)
 assert len(C[0])==4 and len(C[1])==2 and C[2]=={0} and C[0]&C[1]=={0}
 assert len({x|(y<<8)for x in C[0]for y in C[1]})==8
print('transport input checks',len(R),'rank L=3; all words annihilate alpha')
D={};members={}
for l in Path('orbit-cert.txt').read_text().splitlines():
 i,r,*a=map(int,l.split());pi=a[:8];b=a[8:];assert sorted(pi)==list(range(8));assert len(set(apply(x,b)for x in range(16)))==16
 g,s,h,nu,C=R[i];G,S,H,NU,K=R[r];assert (g,s)==(G,S);assert apply(h,b)==H
 assert all(apply(nu[j],b)==NU[pi[j]]for j in range(8))
 assert all({apply(v,[1<<j for j in pi])for v in C[c]}==K[c]for c in range(3))
 assert i not in D;D[i]=r;members.setdefault(r,set()).add(i)
assert set(D)==set(R)
for l in Path('orbit-members.txt').read_text().splitlines():
 i,*a=map(int,l.split());assert set(a)==members[i]
print('row equivalence certificates',len(D),'representatives',len(members))
# Independently verify every orientation symmetry retained in DFS.
for l in Path('rep-autos.txt').read_text().splitlines():
 i,n,*a=map(int,l.split());g,s,h,nu,C=R[i];assert len(a)==8*n
 for t in range(n):
  pi=a[8*t:8*t+8];assert sorted(pi)==list(range(8))
  b=[nu[pi[j]]for j in range(4)];assert len(set(apply(x,b)for x in range(16)))==16
  assert apply(h,b)==h and all(apply(nu[j],b)==nu[pi[j]]for j in range(8))
  assert all({apply(x,[1<<j for j in pi])for x in C[c]}==C[c]for c in range(3))
# All 830 actual representative numbers appear exactly once.
v=[tuple(map(int,l.split()))for l in Path('result.txt').read_text().splitlines()]
assert len(v)==len(members) and {a[0]for a in v}==set(members)
assert all(a[1]==0 for a in v) and all(a[3]==0 for a in v)
print('exhausted rows',len(v),'visits',sum(a[2]for a in v),'leaves',sum(a[3]for a in v),'CAP',sum(a[1]==1 for a in v))
print('graph exclusions',sorted(Counter(r[0]for r in R.values()).items()))
Path('asym-rest-final.txt').write_text('')
F=[json.loads(l)for l in Path('fixed-map.jsonl').read_text().splitlines()]
B=[json.loads(l)for l in Path('rest-branches-new.jsonl').read_text().splitlines()]
G=[json.loads(l)for l in Path('rest-keptgraphs-new.jsonl').read_text().splitlines()]
Q=[json.loads(l)for l in Path('rest-qregister-new.jsonl').read_text().splitlines()]
excluded={793,794,809,810}; alive={r[0]for r in G}-excluded
Bout=[];removed=[]
for r in B:
 hits=[f for f in F if f[:3]==r[4]];assert len(hits)==1
 if alive.intersection(hits[0][-1]):Bout.append(r)
 else:removed.append(r[0])
assert sorted(removed)==[215,241,265,286]
Qout=[r for r in Q if r[0]!=9]
for file,V in [('branches-final.jsonl',Bout),('graphs-final.jsonl',[r for r in G if r[0]in alive]),('qregister-final.jsonl',Qout)]:
 with open(file,'w')as f:
  for a in V:print(json.dumps(a,separators=(',',':')),file=f)
print('masks removed',sorted(removed),'branches',len(B),'->',len(Bout),'graphs',sorted(alive),'quotients',len(Q),'->',len(Qout))
