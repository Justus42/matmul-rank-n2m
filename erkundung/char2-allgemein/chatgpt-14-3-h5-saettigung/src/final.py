import sys,json
from pathlib import Path
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
def read(p):return [json.loads(l)for l in open(BASE/p)]
D4={(name,i,k,tuple(S)):not passed for name,i,k,S,bc,passed in read('ref/outer.jsonl')}
D5={(name,i,k,tuple(S)):n==0 for name,i,k,S,n in read('ref/five.jsonl')}
assert len(D4)==len(D5)==24 and set(D4)==set(D5) and all(D4.values()) and all(D5.values())
seen=set();total=Counter()
for u,eq in ((1,0),(0,1),(0,0)):
 p=f'u{u}-{eq}.jsonl';initial=read('input/pilot-'+p);pre=read('ref/rest-'+p);out=[];ct=Counter();H=Counter()
 for name,i,a,R in pre:
  for b,*old in R:
   k,S,model=b[:3]
   if len(S)==6+u:
    key=(name,i,k,tuple(S));assert key in D4 and D4[key] and D5[key];seen.add(key)
 for name,i,a,R in initial:
  rr=[]
  for row in R:
   b=row[0];k,S,model=b[:3];kap=17+u-len(S)
   ct['input-branch']+=1
   if kap==11:ct['sat-out']+=1
   else:rr.append(row);H[(k,kap)]+=1
  if rr:out.append((name,i,a,rr))
  else:ct['mask-out']+=1
  ct['input-mask']+=1
 assert [(n,i,[x[0]for x in r])for n,i,a,r in out]==[(n,i,[x[0]for x in r if len(x[0][1])!=6+u])for n,i,a,r in pre if any(len(x[0][1])!=6+u for x in r)]
 ct['rest-mask']=len(out);ct['rest-branch']=sum(len(x[3])for x in out);total.update(ct)
 print(u,eq,dict(ct),'remaining (k,kappa)',sorted(H.items()))
 with open(BASE/'ref'/('final-'+p),'w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
assert seen==set(D4)
print('total',dict(total))
