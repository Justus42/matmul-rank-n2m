import json,collections
Q=list(map(json.loads,open('input/rest-qregister.jsonl')))
D=list(map(json.loads,open('input/rest-branches.jsonl')))
G=list(map(json.loads,open('input/rest-keptgraphs.jsonl')))
N=[]
for r in D:
 if 17-len(r[1][3])!=9:N.append(r)
assert len(N)==48
with open('rest-branches.jsonl','w')as f:
 for r in N:print(json.dumps(r,separators=(',',':')),file=f)
with open('rest-keptgraphs.jsonl','w')as f:
 for r in G:
  if r[2]!=8:print(json.dumps(r,separators=(',',':')),file=f)
C=dict(map(lambda s:map(int,s.split()),open('symcounts.txt')))
D0={(g,sl,e,p):C[j]for j,g,sl,e,p in (map(int,l.split())for l in open('symshapes.txt'))}
R=list(map(json.loads,open('symrecords.jsonl')))
bad={(r[2],r[3])for r in R if not D0[r[0],r[4],r[5],r[6]]}
# Additional Siebener t=8 model test is optional and cannot cut capped cases.
try:
 Z={(i,s):r for i,s,r,n in (map(int,l.split())for l in open('sym9.out'))}
 slots=[tuple(map(int,l.split()))for l in open('seven-slots.txt')]
 if len(Z)==18:
  for r in R:
   if r[-1]!=9:continue
   j,k=r[2:4];q=Q[j];slot=(*q[4],q[6][k][0]);assert slot in slots
   idx=slots.index(slot)
   if Z[0,idx]==Z[1,idx]==0:bad.add((j,k))
except FileNotFoundError:pass
nq=0;nm=0;dn=0;dm=0
with open('rest-qregister.jsonl','w')as f:
 for j,r in enumerate(Q):
  if r[1:3]==[9,9]:dn+=1;continue
  L=[v for k,v in enumerate(r[6])if (j,k) not in bad]
  dm+=len(r[6])-len(L)
  if not L:dn+=1;continue
  nq+=1;nm+=len(L);r[6]=L;print(json.dumps(r,separators=(',',':')),file=f)
print('branches 220 ->',len(N),'; graphs 33 ->',sum(1 for l in open('rest-keptgraphs.jsonl')))
print('quotient records',len(Q),'->',nq,'deleted',dn,'removed smaller scalar models',dm,'surviving scalar models',nm)
print('branch counts',sorted(collections.Counter((r[0],17-len(r[1][3]))for r in N).items()))

# Original C++ writes a literal backslash-n delimiter. Normalize the record without changing data.
from pathlib import Path
raw=Path("asym-register.txt").read_text().replace(r"\n","\n")
# Convert literal two-byte delimiter explicitly.
raw=raw.replace(chr(92)+"n",chr(10))
Path("asym-code-rest.txt").write_text(raw)
A=[list(map(int,l.split()))for l in raw.splitlines()]
assert len(A)==12980
assert collections.Counter(r[3]for r in A)=={1:11572,2:1408}
print("asym residual code/slot choices",len(A),sorted(collections.Counter(r[3]for r in A).items()))
if Path("ref/asym-code-rest.txt").exists():assert Path("ref/asym-code-rest.txt").read_text()==raw
