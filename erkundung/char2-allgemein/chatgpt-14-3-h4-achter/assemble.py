import json,collections
from pathlib import Path
C=collections.Counter()
def table(p):
 return {int(a):int(b)for a,b in map(str.split,open(p))}
RANK=table('rankonly.out');DIRECT=table('direct.out')
A=[list(map(int,l.split()))for l in open('asym-code-rest.txt')]
assert len(A)==12980
AR={i:DIRECT[i]for i in DIRECT if i in RANK}
with open('asym-rest-new.txt','w')as f:
 for i,r in sorted(AR.items()):print(i,r,*A[i],file=f)
print('asym rows',len(A),'rank-only',len(RANK),'direct',len(DIRECT),'both',len(AR),dict(sorted(collections.Counter(AR.values()).items())))
# exact same code/gamma key, with intersected shape masks.
def sym(p):
 out={}
 for l in open(p):
  a=list(map(int,l.split()));key=tuple(a[:-17]);assert key not in out
  out[key]=(a[-17:-1],a[-1])
 return out
ST=sym('static.out');DE=sym('symB.out');SE=sym('seven3.out');SA=sym('sevenAll.out')
assert len(SE)==2 and len(SA)==1
# Full second row was traversed without first-witness pruning, all orbits fail raw.
assert list(SA.values())[0][1]==0
assert 'models 16 upper-positive 0' in Path('sevenrawall.out').read_text()
SCount=collections.Counter();profiles=collections.Counter();types=collections.Counter();G=collections.Counter()
sh={a[0]:a for a in map(lambda l:list(map(int,l.split())),open('symshapes.txt'))}
with open('sym-rest-new.txt','w')as f:
 for k,(m,rs) in ST.items():
  prof=k[0];ds=-1
  if 11<=prof<=14:
   if k not in DE:continue
   v,ds=DE[k];m=[x&y for x,y in zip(m,v)]
  if prof==9:
   if k in SA:continue
   v,ds=SE[k];m=[x&y for x,y in zip(m,v)]
  if not any(m):continue
  print(*k,*m,rs,ds,file=f)
  profiles[prof]+=1;types[(prof,ds)]+=1
  for i,w in enumerate(m):
   while w:
    low=w&-w;w^=low;k0=64*i+low.bit_length()-1;SCount[k0]+=1;G[sh[k0][1]]+=1
print('sym code-gamma',len(ST),len(DE),'intersection',sum(profiles.values()),'shapes',len(SCount),'incidences',sum(SCount.values()))
print('profiles',sorted(profiles.items()),'status',sorted(types.items()))
old=table('symcounts.txt')
print('lost shapes',[(i,old[i])for i in old if old[i] and not SCount[i]])
# Link original quotient records to exact graph/slot/eta associations. Old record-index
# in symrecords refers to previous-qregister, not to the already filtered input.
Q0=[json.loads(l)for l in open('previous-qregister.jsonl')]
Q=[json.loads(l)for l in open('rest-qregister.jsonl')]
R=[json.loads(l)for l in open('symrecords.jsonl')]
def key(q,mod):return json.dumps([*q[:6],mod],separators=(',',':'))
support=collections.defaultdict(list)
shapeid={(g,sl,e,p):i for i,g,sl,e,p in sh.values()}
for g,i,j,k,sl,e,p in R:
 q=Q0[j];assert q[0]==i
 support[key(q,q[6][k])].append((g,shapeid[g,sl,e,p]))
slots=[tuple(map(int,l.split()))for l in open('asym-slots.txt')]
AS=collections.Counter((A[i][0],A[i][1])for i in AR)
ga={g for g,k in AS};graphs=ga|set(G)
qout=[];removed=0;bad=0;missing=0
for q in Q:
 M=[]
 for mod in q[6]:
  if q[0]==9:
   k=slots.index((*q[4],mod[0]));keep=any(AS[g,k]for g in (793,794,809,810))
  else:
   supp=support.get(key(q,mod))
   if not supp:
    missing+=1;keep=True
   else:keep=any(SCount[i]for g,i in supp)
  if keep:M.append(mod)
  else:removed+=1
 if M:qout.append([*q[:6],M])
 else:bad+=1
print('qregister',len(Q),'->',len(qout),'rows removed',bad,'eta models removed',removed,'unmapped kept',missing)
assert missing==0
F=[json.loads(l)for l in open('fixed-map.jsonl')]
B=[json.loads(l)for l in open('rest-branches.jsonl')]
# each branch uses the representative r[4], matching first three fields in F
Bout=[]
for b in B:
 hits=[f for f in F if f[:3]==b[4]]
 assert len(hits)==1
 if graphs.intersection(hits[0][-1]):Bout.append(b)
gg=[json.loads(l)for l in open('rest-keptgraphs.jsonl')]
gg=[r for r in gg if r[0]in graphs]
for name,V in [('rest-branches-new.jsonl',Bout),('rest-keptgraphs-new.jsonl',gg),('rest-qregister-new.jsonl',qout)]:
 with open(name,'w')as f:
  for a in V:print(json.dumps(a,separators=(',',':')),file=f)
print('branches',len(B),'->',len(Bout),'graphs',sorted(graphs))
print('mask counts',sorted(collections.Counter((r[0],17-len(r[1][3]))for r in Bout).items()))
print('asym graph/slot',sorted(AS.items()))
