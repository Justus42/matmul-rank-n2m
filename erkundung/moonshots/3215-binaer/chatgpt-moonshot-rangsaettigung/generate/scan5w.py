from wedge_test import *
import json
F5={frozenset({0}|{a for a in range(1,64)if (a&b).bit_count()%2==0})for b in range(1,64)}
assert len(F5)==63 and all(len(F)==32 for F in F5)
out={}
for f in ('s0','s2'):
 T=load(f);cnt=Counter()
 for F in sorted(F5,key=lambda x:tuple(sorted(x))):
  terms=[t for t in T if t[0] in F];n=len(terms)
  r=wcalc(terms,F);print(f,tuple(sorted(F)),n,r[:4]if r else None,flush=True)
  cnt['none' if not r else 'rigid' if r[3][0]==r[3][1] else 'ambiguous']+=1
  if r and r[3][0]==r[3][1]:out[f+':'+','.join(map(str,sorted(F)))]=[r[-2],r[-1]]
  with open('cert5w.json','w')as g:json.dump(out,g)
 print(f,'total',cnt,flush=True)
