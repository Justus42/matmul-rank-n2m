import json,collections
P=list(map(json.loads,open('input/plane-rest.jsonl')))
M=dict(map(json.loads,open('input/in-old.jsonl')))
Q=list(map(json.loads,open('input/qregister.jsonl')))
profiles=collections.defaultdict(list)
drop=[]
for row in Q:
 i,g,t,d,slots,cols,models=row;n=17-len(P[i][1][3])
 if n==9:
  if M[P[i][0]][3]==[6,7,10]:drop.append(i)
  continue
 a=M[P[i][0]];beta=tuple(a[3]);w=tuple(a[4])
 sc=tuple(sum(z//7==c for z in slots)for c in range(3));b=tuple(beta[c]-sc[c]for c in range(3));j=sum(b)-t
 key=(n,j,g,t,b,w,beta);profiles[key].append(row)
with open('smallprofiles.txt','w')as f:
 for i,(k,L) in enumerate(sorted(profiles.items())):print(i,*k[:4],*k[4],*k[5],*k[6],len(L),file=f)
with open('smallprofiles.jsonl','w')as f:
 for i,(k,L) in enumerate(sorted(profiles.items())):print(json.dumps([i,k,L],separators=(',',':')),file=f)
assert len(drop)==9
with open('rest-qregister.jsonl','w')as f:
 for row in Q:
  if row[0]not in drop:print(json.dumps(row,separators=(',',':')),file=f)
ct=collections.Counter();out=0
with open('rest-branches.jsonl','w')as f:
 for row in map(json.loads,open('input/rest-branches.jsonl')):
  idx,r,*_=row;n=17-len(r[3])
  if n==9 and M[idx][3]==[6,7,10]:out+=1;continue
  ct[idx,n]+=1;print(json.dumps(row,separators=(',',':')),file=f)
print('branches excluded',out,'remain',sum(ct.values()),'qregister',len(Q)-len(drop))
for (idx,n),z in sorted(ct.items()):print(idx,n,z)
assert out==36 and sum(ct.values())==220
G=list(map(json.loads,open('input/keptgraphs.jsonl')))
S=list(map(json.loads,open('graphs.jsonl')))
assert {x[0]for x in G}=={x[0]for x in S} and len(G)==69
with open('rest-keptgraphs.jsonl','w')as f:
 for row in G:
  if row[2]==8 and row[3:6]==[6,7,10]:continue
  print(json.dumps(row,separators=(',',':')),file=f)
assert sum(1 for l in open('rest-keptgraphs.jsonl'))==33
print('graphs 69 -> 33')
