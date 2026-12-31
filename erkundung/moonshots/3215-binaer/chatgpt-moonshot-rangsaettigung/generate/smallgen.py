from wedge_test import *
import json
S=subspaces();out={}
for f in ('s0','s2'):
 T=load(f);cnt=Counter()
 for d in [3,4]:
  for F in sorted(S[d],key=lambda x:tuple(sorted(x))):
   if fullwindow(T,F,16) is not None:continue
   U=[t for t in T if t[0] in F];R=wedge_rows(U,F,False);r=wcalc(U,F,rows=R)
   if not r or r[3][0]!=r[3][1]:r=wcalc(U,F)
   if not r or r[3][0]!=r[3][1]:print('REST',f,d,tuple(sorted(F)),r[:4]if r else None,flush=True)
   else:out[f+':'+','.join(map(str,sorted(F)))]=[r[-2],r[-1]]
   cnt['none' if not r else 'rigid' if r[3][0]==r[3][1] else 'ambiguous']+=1
  print(f,d,cnt,flush=True)
 with open('certsmall.json','w')as g:json.dump(out,g)
