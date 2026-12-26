import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import rank
from collections import Counter
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
# Raw relation upper (all nonpivot dimensions retained); full-rank patterns only.
def relupper(m):
 out=[]
 for l in open(root/'work'/f'pat{m}.txt'):
  pat=[tuple(map(int,t))for t in l.split()]
  assert len(pat)==m
  GG=[0]*21
  for i,t in enumerate(pat):
   for c,p in enumerate(t):GG[c*7+p-1]^=(1,2,3)[c]<<(2*i)
  out.append(2*m-rank(GG))
 return max(out),len(out)
v9,n9=relupper(9);v10,n10=relupper(10)
assert (v9,n9,v10,n10)==(9,6,11,36)
print('formal raw full',v9,n9,v10,n10)
S={}
for l in open(root/'work/scalar.out'):
 a=list(map(int,l.split()));S[a[0]]=tuple(a[2:2+a[1]]),frozenset(zip(a[3+a[1]::2],a[4+a[1]::2]))
single={}
for l in open(root/'work/single.out'):
 a=l.split();single[int(a[0])]=tuple(tuple(map(int,x.split(':')))for x in a[1:])
assert set(S)==set(single)
for i,(s,d) in S.items():
 assert len(s)<=1 and tuple(x[0]for x in single[i])==s
 assert all(x[2:]==(1,1)for x in single[i])
 assert all(x!=y or x in s for x,y in d)
# allowed multisets of nonzero equal relation column (all distinct support is clique); duplicates <=2.
@lru_cache(None)
def cliques(s,d):
 out=set()
 def rec(A,C):
  out.add(tuple(A))
  if s and s[0] in A and (s[0],s[0])in d:out.add(tuple(sorted(A+[s[0]])))
  for v in C:
   rec(A+[v],tuple(w for w in C if w>v and (v,w) in d))
 rec([],tuple(range(21)))
 return tuple(sorted(out))
# For δ=0, 1 exact pattern of zero (at most one) and nonzero column.
# δ>=2 leave relaxed; record only safe upper bound on number of slots.
@lru_cache(None)
def pats(i,B,cap,dim,lo,hi):
 s,d=S[i];Z=[()]+[(x,)for x in s]
 C=cliques(s,d)
 if dim==0:PP=Z
 elif dim==1:
  PP=[tuple(sorted(z+q))for z in Z for q in C if q and (not z or q.count(z[0])<=1)]
 else:return None
 ret=[]
 for ss in set(PP):
  if not lo<=len(ss)<=hi:continue
  sc=tuple(sum(x//7==c for x in ss)for c in range(3));bc=tuple(a-b for a,b in zip(B,sc))
  if not all(0<=x<=cap for x in bc):continue
  ret.append(ss)
 return tuple(sorted(ret))
ms=dict(map(json.loads,open(root/'input/rest.jsonl')));count=Counter();out=[]
for idx,r,i in map(json.loads,open(root/'work/orbits.jsonl')):
 a=ms[idx];B=tuple(a[3]);k=r[2];kap=17-len(r[3]);poss=[]
 for g in ([kap]if kap<9 else [kap-1] if kap==10 else [8,9]):
  # cap of endpoint basis: if relation then each color has relation
  cap=g
  jmax=14
  if kap!=g:jmax=v9 if kap==9 else max(v10,v9+2)
  for t in range(g,10):
   d=9-t
   # j = 14 + d - number missing slots; b<=23. Lemma S and product length each quotient
   feasible=[]
   for j in range(1,jmax+1):
    b=j+t;slots=23-b;qq=14-j
    if slots<d or slots<sum(max(0,x-cap)for x in B):continue
    f=2*j-1 if j<=11 else 2*j
    if b>f:continue
    if qq:
     lower=6 if qq==1 else 11 if qq==2 else 5*qq
     if 2*slots+len(r[3])+6<lower:continue
    feasible.append(slots)
   if not feasible:continue
   if d<=1:
    P=pats(i,B,cap,d,min(feasible),max(feasible))
    P=tuple(p for p in P if len(p) in feasible)
    if not P:continue
    poss.append((g,t,d,P))
   else:
    ss,dd=S[i];cm=max((len(q)for q in cliques(ss,dd)),default=0)
    # each nonzero column class a clique; at most one zero
    lim=(2**d-1)*cm+len(ss)
    if min(feasible)>lim:continue
    poss.append((g,t,d,('relaxed',min(feasible),min(lim,max(feasible)))))
 if poss:out.append((idx,r,i,poss));count[(kap,k,'keep')]+=1
 else:count[(kap,k,'out')]+=1
print('slot result',sorted(count.items()),'remain masks',len({x[0]for x in out}),'branches',len(out))
with open(root/'work/slot-rest.jsonl','w')as f:
 for x in out:print(json.dumps(x,separators=(',',':')),file=f)
