from itertools import permutations
from collections import defaultdict,Counter
from pathlib import Path
import json
def trans(x,mp):
 z=0
 while x:
  b=x&-x;z^=mp[b.bit_length()-1];x^=b
 return z
def autos(nu):
 n=len(nu);out=[]
 assert nu[:4]==(1,2,4,8)
 for pi in permutations(range(n)):
  mp=[nu[pi[i]] for i in range(4)]
  tab=[trans(x,mp) for x in range(16)]
  if len(set(tab))==16 and all(tab[x]==nu[pi[i]] for i,x in enumerate(nu)):out.append((pi,tab))
 return out
def keytr(k,pi,t):
 p,g,nu,C=k;mp=[1<<j for j in pi]
 return p,t[g],nu,tuple(tuple(sorted(trans(x,mp) for x in c)) for c in C)
profiles={a[0]:a for a in (list(map(int,l.split())) for l in open('smallprofiles.txt'))}
rows=[]
for l in open('sym-rest-new.txt'):
 a=list(map(int,l.split()));p,g=a[:2];n=profiles[p][1];nu=tuple(a[2:2+n]);a=a[2+n:];C=[]
 for i in range(3):s=a[0];C.append(tuple(a[1:s+1]));a=a[s+1:]
 assert len(a)==18
 rows.append(((p,g,nu,tuple(C)),a[:16]))
bykey={k:i for i,(k,M) in enumerate(rows)};assert len(bykey)==len(rows)
cache={nu:autos(nu) for nu in sorted({k[2] for k,M in rows})}
groups=defaultdict(list);masks={};cert=[]
for i,(k,M) in enumerate(rows):
 orbit=[(bykey.get(keytr(k,pi,t),len(rows)),pi,t) for pi,t in cache[k[2]]];r,pi,t=min(orbit)
 assert r<len(rows) and keytr(k,pi,t)==rows[r][0]
 groups[r].append(i);cert.append((i,r,*pi,t[1],t[2],t[4],t[8]))
 if r not in masks:masks[r]=[0]*16
 masks[r]=[x|y for x,y in zip(masks[r],M)]
stcount=0
with open('reps.txt','w') as f,open('rep-autos.txt','w') as st,open('orbit-members.txt','w') as mem:
 for r,ids in sorted(groups.items()):
  p,g,nu,C=rows[r][0];print(r,p,g,*nu,*(x for c in C for x in (len(c),*c)),*masks[r],file=f)
  au=[pi for pi,t in cache[nu] if keytr(rows[r][0],pi,t)==rows[r][0]]
  stcount+=len(au);print(r,len(au),*(x for pi in au for x in pi),file=st);print(r,*ids,file=mem)
with open('orbit-cert.txt','w') as f:
 for c in cert:print(*c,file=f)
print('Rows',len(rows),'orbits',len(groups),'stabilizers',stcount)
print('by profile',sorted(Counter(rows[r][0][0] for r in groups).items()))
Q=[json.loads(l) for l in open('previous-qregister.jsonl')]
R=[json.loads(l) for l in open('qregister-final.jsonl')]
valid={json.dumps([*q[:6],m]) for q in R for m in q[6]}
shapes={tuple(a[1:]):a[0] for a in (list(map(int,l.split())) for l in open('symshapes.txt'))}
mods=defaultdict(set)
for gid,i,j,k,sl,eta,p in map(json.loads,open('symrecords.jsonl')):
 q=Q[j];m=q[6][k]
 if json.dumps([*q[:6],m]) not in valid:continue
 assert p in profiles
 s=shapes[gid,sl,eta,p]
 if len(m)==2:w,e=m;v=t=0
 else:w,v,e,t=m
 slots=tuple(sorted((x,(w>>l)&1,(v>>l)&1) for l,x in enumerate(q[4])))
 mods[s].add((slots,e,t))
assert len(mods)==908
# Each family of allowed delta codes sharing graph and slot bits is affine.
families={}
def basis(xs):
 b={}
 for x in xs:
  while x:
   j=x.bit_length()-1
   if j in b:x^=b[j]
   else:b[j]=x;break
 return list(b.values())
with open('models.txt','w') as f:
 for s,ms in sorted(mods.items()):
  d=defaultdict(set)
  for sl,e,t in ms:d[sl,e].add(t)
  for (sl,e),T in sorted(d.items()):
   t=min(T);b=basis(x^t for x in T); assert len(T)==1<<len(b)
   print(s,len(sl),*(x for trip in sl for x in trip),e,t,len(b),*b,file=f)
print('shapes',len(mods),'models',sum(map(len,mods.values())),'original models',len(valid))
