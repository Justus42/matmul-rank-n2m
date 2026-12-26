import os,sys,json
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def data(n):return list(map(json.loads,open(root/'work'/n)))
def result(n):return {int(l.split()[0]):l.split()[1]for l in open(root/'work'/n)}
def dump(n,L):
 with open(root/'work'/n,'w')as f:
  for a in L:print(json.dumps(a,separators=(',',':')),file=f)
def counts(L):
 return dict(sorted(Counter((17-len(r[3]),r[2])for _,r,*_ in L).items()))
def stage1():
 F=result('price-fast.out');J=result('joint.out');assert set(J)=={i for i in F if F[i]=='PASS'}
 R=[];R0=[]
 for i,r,j,P,ids in data('price-map.jsonl'):
  assert all(x in F for x in ids)
  f=[x for x in ids if F[x]!='OUT'];kept=[x for x in ids if J.get(x,'OUT')!='OUT']
  if f:R0.append((i,r,j,P,f))
  if kept:R.append((i,r,j,P,kept))
 print('price-fast',Counter(F.values()),len(R0),len({x[0]for x in R0}),counts(R0))
 print('price-joint',Counter(J.values()),len(R),len({x[0]for x in R}),counts(R))
 dump('joint-rest.jsonl',R)
def stage2():
 F=result('refine.out');R={};out=[];rep=[]
 for i,r,j,P,ids in data('refine-map.jsonl'):
  assert all(x in F for x in ids)
  kept=[a for a in ids if F[a]!='OUT'];R[i,tuple(r[3]),r[2]]=kept
  if kept:rep.append((i,r,j,P,kept))
 for i,r,j,P,x in data('rep-map.jsonl'):
  a,b,c=x
  if R[a,tuple(b[3]),b[2]]:out.append((i,r,j,P,x))
 print('fit',Counter(F.values()),'branches',len(out),'masks',len({x[0]for x in out}),'reps',len(rep),counts(out))
 dump('refine-rest.jsonl',out);dump('refine-reps.jsonl',rep)
def stage3():
 F=result('raw.out');R={};out=[];rep=[]
 for i,r,j,P,ids in data('raw-map.jsonl'):
  assert all(x in F for x in ids)
  kept=[a for a in ids if F[a]!='OUT'];R[i,tuple(r[3]),r[2]]=kept
  if kept:rep.append((i,r,j,P,kept))
 for i,r,j,P,x in data('refine-rest.jsonl'):
  a,b,c=x
  if R[a,tuple(b[3]),b[2]]:out.append((i,r,j,P,x,R[a,tuple(b[3]),b[2]]))
 print('raw',Counter(F.values()),'branches',len(out),'masks',len({x[0]for x in out}),'reps',len(rep),counts(out))
 dump('rest-branches.jsonl',out);dump('raw-reps.jsonl',rep)
 ms=dict(map(json.loads,open(root/'input/rest.jsonl')));dump('rest.jsonl',[(i,ms[i])for i in sorted({x[0]for x in out})])
if __name__=='__main__':globals()['stage'+sys.argv[1]]()
