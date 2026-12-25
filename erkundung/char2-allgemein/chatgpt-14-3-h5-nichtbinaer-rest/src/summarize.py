import json
from pathlib import Path
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
for u,eq in ((1,0),(0,0),(0,1)):
 old={};new={}
 for l in open(BASE/'input'/f'rest-u{u}.jsonl'):
  nm,i,a,R=json.loads(l)
  if u or (a[0]==1)==bool(eq):old[nm,i]=R
 for l in open(BASE/'ref'/f'pilot-u{u}-{eq}.jsonl'):
  nm,i,a,R=json.loads(l);new[nm,i]=(a,R)
 ct=Counter();rows=Counter();pat=Counter();status=Counter()
 for a,R in new.values():
  B,w=(a[3:5]if u else a[1:3])
  ks=set()
  for b,oldmark,v,pilot in R:
   k,S,model=b[:3];h=model[2]if u else model[3];ct[k,h,len(S)]+=1;ks.add(k);status[v,pilot]+=1
  rows[tuple(sorted(ks))]+=1;pat[tuple(B),tuple(w)]+=1
 print('register',u,eq,'input',len(old),'rest',len(new),'excluded',len(old)-len(new),'branches',sum(ct.values()))
 print('k,h,active',sorted(ct.items()))
 print('row-k',sorted(rows.items()))
 print('beta,w',sorted(pat.items()))
 print('status',sorted(status.items()))
 print('excluded rows',sorted(set(old)-set(new)))
