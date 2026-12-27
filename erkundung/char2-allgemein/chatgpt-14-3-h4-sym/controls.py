from itertools import product,combinations
from collections import Counter
import json,sys
def rank(v):
 b={}
 for x in v:
  while x:
   j=x.bit_length()-1
   if j in b:x^=b[j]
   else:b[j]=x;break
 return len(b)
def span(v):
 s={0}
 for x in v:s|={x^y for y in s}
 return s
def trans(x,mp):
 return __import__('functools').reduce(int.__xor__,(m for i,m in enumerate(mp) if x>>i&1),0)
P={a[0]:a for a in map(lambda l:list(map(int,l.split())),open('smallprofiles.txt'))}
rows=[]
for l in open('sym-rest-new.txt'):
 a=list(map(int,l.split()));p,g=a[:2];n=P[p][1];nu=a[2:2+n];a=a[2+n:];C=[]
 for i in range(3):s=a[0];C.append(a[1:s+1]);a=a[s+1:]
 rows.append((p,g,nu,C,a[:16]))
def check(i,r,pi,F):
 p,g,nu,C,M=rows[i];q,h,nv,D,N=rows[r]
 assert p==q and sorted(pi)==list(range(len(nu))) and rank(F)==4
 assert trans(g,F)==h and all(trans(x,F)==nv[j] for x,j in zip(nu,pi))
 assert [sorted(trans(x,[1<<j for j in pi]) for x in c) for c in C]==D
for l in open('orbit-cert.txt'):
 i,r,*a=map(int,l.split());n=len(rows[i][2]);check(i,r,a[:n],a[n:])
ncert=0
for l in open('rep-autos.txt'):
 r,k,*a=map(int,l.split());nu=rows[r][2];n=len(nu);assert len(a)==k*n
 for i in range(k):
  pi=a[i*n:(i+1)*n];check(r,r,pi,[nu[pi[j]] for j in range(4)]);ncert+=1
print('row equivalences',len(rows),'stabilizers',ncert)
# Independent direct quotient vs annihilator. An actual one-dimensional
# erased kernel need not be annihilated by both raw transporter components.
def tc(t,d):
 return t^d if d and t>>(d.bit_length()-1)&1 else t
ct=0
for n in (3,4):
 for d in range(1,1<<n):
  for a,b in product(range(1<<n),repeat=2):
   def T(x):return ((a&x).bit_count()%2)|(((b&x).bit_count()%2)<<1)
   z=T(d)
   for x in range(1<<n):assert tc(T(x),z)==tc(T(x^d),z)
   ct+=1
print('quotient factorization direct',ct)
if '--false' in sys.argv:
 d,a,b=3,1,2
 assert ((a&d).bit_count()%2)|(((b&d).bit_count()%2)<<1)==0,'false full-transporter factorization detected'
# Check affine delta families independent via explicit expansion.
nmod=0;hist=Counter()
Q=[json.loads(l) for l in open('previous-qregister.jsonl')];F=[json.loads(l) for l in open('qregister-final.jsonl')]
valid={json.dumps([*q[:6],m]) for q in F for m in q[6]}
shapes={tuple(a[1:]):a[0] for a in (list(map(int,l.split())) for l in open('symshapes.txt'))}
from collections import defaultdict
groups=defaultdict(set)
for gid,i,j,k,sl,eta,p in map(json.loads,open('symrecords.jsonl')):
 q=Q[j];m=q[6][k]
 if json.dumps([*q[:6],m]) not in valid:continue
 if len(m)==2:w,e=m;v=t=0
 else:w,v,e,t=m
 slots=tuple(sorted((x,(w>>l)&1,(v>>l)&1) for l,x in enumerate(q[4])))
 groups[shapes[gid,sl,eta,p],slots,e].add(t)
for l in open('models.txt'):
 s,k,*a=map(int,l.split());slots=tuple(tuple(a[3*i:3*i+3]) for i in range(k));e,t,r,*b=a[3*k:];assert r==len(b)
 S={t^x for x in span(b)};assert S==groups.pop((s,slots,e))
 if k==4:hist[len(S)]+=1
 nmod+=len(S)
assert not groups
print('normalized models',nmod,'affine delta families',sorted(hist.items()))
