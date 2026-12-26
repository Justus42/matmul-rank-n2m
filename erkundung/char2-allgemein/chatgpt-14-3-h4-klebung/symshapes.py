import json,collections
Q=list(map(json.loads,open('input/rest-qregister.jsonl')))
D=list(map(json.loads,open('input/plane-rest.jsonl')))
M=dict(map(json.loads,open('input/in-old.jsonl')))
F=list(map(json.loads,open('input/fixed-map.jsonl')))
ids=(890,898,904,907,908,909)
out=[];records=[]
profiles=sorted(set(tuple(map(int,l.split()))[0:14]for l in open('input/smallprofiles.txt')))
for gid in ids:
 hits=[a for a in F if gid in a[-1]];assert len(hits)==1
 m,r,*_=hits[0];ii=[i for i,y in enumerate(D)if y[0]==m and y[1]==r];assert len(ii)==1
 i=ii[0];A=M[m];beta=A[3];w=A[4];kap=17-len(r[3])
 S=set()
 for j,q in enumerate(Q):
  if q[0]!=i:continue
  _,g,t,d,sl,cols,mods=q
  b=tuple(beta[c]-sum(v//7==c for v in sl)for c in range(3));j0=sum(b)-t
  pp=[x[0]for x in profiles if x[1:5]==(kap,j0,g,t) and x[5:8]==b and x[8:11]==tuple(w) and x[11:14]==tuple(beta)]
  assert len(pp)==1
  for k,mod in enumerate(mods):
   slot=sum(1<<v for v in set(sl));em=sum(1<<(v//7) for v in {v for z,v in enumerate(sl)if mod[0]>>z&1})
   assert all(v%7==3 for z,v in enumerate(sl)if mod[0]>>z&1)
   S.add((slot,em,pp[0]))
   records.append([gid,i,j,k,slot,em,pp[0]])
 for s in sorted(S):out.append([gid,*s])
with open('symshapes.txt','w')as f:
 for j,a in enumerate(out):print(j,*a,file=f)
with open('symrecords.jsonl','w')as f:
 for a in records:print(json.dumps(a,separators=(',',':')),file=f)
print('shapes',len(out),'records/models',len(records))
